## 2. 编译模块 (`build/`)

### 2.1 支持的工具链与生成器

| 工具链 | 生成器 | 策略 |
|--------|--------|------|
| ARM GCC | Makefile | CubeMX 默认生成，直接调用 `make` |
| ARM GCC | CMake | 解析 CubeMX 工程 → 生成 `CMakeLists.txt` → `cmake --build` |
| CubeIDE | 原生 | 解析 `.cproject` → 调 `headlessbuild` 或底层 GCC |
| Keil | 原生 | 调 `UV4.exe -b project.uvprojx -j0` |
| IAR | 原生 | 调 `IarBuild.exe project.ewp -build "*"` |

**V0.1 优先实现**：ARM GCC + Makefile（CubeMX 默认输出）+ ARM GCC + CMake（从 CubeMX 工程转换生成）。

### 2.2 统一接口

```python
@dataclass
class BuildError:
    file: str; line: int; column: int
    severity: str       # "error" / "warning"
    message: str; raw: str

@dataclass
class BuildResult:
    success: bool
    errors: list[BuildError]
    warnings: list[BuildError]
    elapsed: float
    binary_path: Path   # .elf / .hex / .bin
    size: dict          # {"text": ..., "data": ..., "bss": ...}
```

`stm32 build --toolchain arm-gcc --generator cmake --project .`

### 2.3 ARM GCC + CMake 实现

1. 从 `ProjectModel` 获取芯片参数（`-mcpu`, `-mfloat-abi`, `-mthumb`, `-mfpu`）
2. 自动定位 ARM GCC（环境变量 `STM32_GCC_PATH` → PATH → Windows 注册表）
3. 从 `.ioc` 解析出的文件列表 + 源文件列表生成 `CMakeLists.txt`
4. 调用 `cmake -G "MinGW Makefiles" -B build -DCMAKE_TOOLCHAIN_FILE=...`
5. 调用 `cmake --build build`
6. `arm-none-eabi-size` 获取固件体积
7. 解析 stderr 构造 `BuildError` 列表

### 2.4 CMakeLists.txt 生成策略

从 CubeMX 工程自动生成 CMake 构建系统：

- 收集所有 `.c` / `.s` 源文件
- 从 CubeMX 配置提取 include 路径和预定义宏
- 生成 `add_executable` + `target_include_directories` + `target_compile_definitions` 
- 自动生成链接脚本引用和启动文件
- 支持 `CMAKE_BUILD_TYPE` (Debug/Release/MinSizeRel)

### 2.5 编译错误关联

编译错误 → 提取文件名行号 → 对比 `FileInfo` → 判断是否在 USER CODE 块内 → 标注风险级别。

---
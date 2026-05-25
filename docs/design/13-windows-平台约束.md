## 13. Windows 平台约束

### 路径处理

- 内部一律 `pathlib.Path`，不手写路径字符串
- 调子进程时 `str(path.resolve())`
- `.ioc` 内路径统一正斜杠，解析时内部转 Posix 表示
- Makefile 用正斜杠（MinGW make 接受）
- CMake 用正斜杠（CMake 自动处理）

### 编码

- 源码 UTF-8
- 日志存储 UTF-8
- 编译 stderr 用 `errors="replace"` 解码
- 串口读取：bytes → UTF-8 → GB2312 → HEX fallback

### ARM GCC 检测顺序

1. 环境变量 `STM32_GCC_PATH`
2. 系统 PATH 中 `arm-none-eabi-gcc`
3. Windows 注册表 `HKLM\SOFTWARE\...\GNU Arm Embedded Toolchain`
4. 都没有 → 报错，给出安装指引

### Python 版本

最低 Python 3.10，`pyproject.toml` 声明 `requires-python = ">=3.10"`。

---
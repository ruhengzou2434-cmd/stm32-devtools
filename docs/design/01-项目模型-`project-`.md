## 1. 项目模型 (`project/`)

### 1.1 数据结构

```python
@dataclass
class ChipInfo:
    series: str          # "STM32F4"
    part_number: str     # "STM32F407VGT6"
    core: str            # "Cortex-M4"
    flash_kb: int        # 1024
    ram_kb: int          # 192
    package: str         # "LQFP100"
    features: set[str]   # {"FPU", "DSP", "ART_Accelerator"}

@dataclass
class PeripheralConfig:
    name: str              # "USART1"
    instance: str          # "USART1"
    mode: str              # "Asynchronous"
    pins: dict[str, str]   # {"TX": "PA9", "RX": "PA10"}
    params: dict           # {"BaudRate": 115200, "WordLength": "8"}
    dma_tx: Optional[str]  # "DMA2_Stream7"
    dma_rx: Optional[str]  # "DMA2_Stream2"
    nvic_priority: int
    clock_source: str      # "PCLK2"

@dataclass
class MiddlewareConfig:
    name: str            # "FreeRTOS", "LVGL", "FATFS"
    version: str         # "10.6.1"
    enabled: bool
    params: dict

@dataclass
class ClockTree:
    hse_freq_hz: int
    hsi_enabled: bool
    pll_source: str      # "HSE" 或 "HSI"
    pll_m: int; pll_n: int; pll_p: int; pll_q: int
    sysclk_hz: int; hclk_hz: int
    apb1_hz: int; apb2_hz: int
    apb1_timer_hz: int; apb2_timer_hz: int

@dataclass
class FileInfo:
    path: str                     # 相对于项目根目录
    category: str                 # "generated" / "user_protected" / "user_free"
    blocks: list[tuple[int, int]] # USER CODE 块 (仅 user_protected)

@dataclass
class ProjectModel:
    root: Path
    chip: ChipInfo
    peripherals: list[PeripheralConfig]
    middlewares: list[MiddlewareConfig]
    clock_tree: ClockTree
    files: list[FileInfo]
    toolchain: str        # "arm-gcc" / "cubeide" / "keil" / "iar"
    generator: str        # "makefile" / "cmake"
    programmer: str       # "stlink" / "jlink" / "dfu"
    source_dirs: list[Path]
    include_dirs: list[Path]
    defines: dict[str, str]
    linker_script: Path
    created_at: datetime
```

### 1.2 `.ioc` 解析器

`.ioc` 文件是 JSON 格式。解析流程：

1. 读取 `.ioc`，提取 `Mcu.Name`（芯片型号）
2. 解析 `ProjectManager.*` 获取工具链/项目名
3. 遍历 `Moc.hSourceFile-*` 和 `Moc.cSourceFile-*` 构建文件树
4. 解析 `MxDb.VES[]` 获取外设配置列表
5. 解析时钟配置 `Moc.Clock*` 字段重建时钟树
6. 解析 `MxDb.Middleware[]` 获取中间件版本和参数
7. 输出 `ProjectModel`

CubeMX 不同版本 `.ioc` JSON 结构有差异，按主版本号分支解析。

### 1.3 配置快照

每次 CubeMX 操作或配置修改后自动 `git commit`，提交信息含 CubeMX 版本号和外设变更摘要。

- `stm32 snapshot list`
- `stm32 snapshot diff <id>`

---
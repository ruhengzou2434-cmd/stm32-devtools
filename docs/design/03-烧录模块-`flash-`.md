## 3. 烧录模块 (`flash/`)

### 3.1 统一接口

```python
@dataclass
class FlashResult:
    success: bool
    programmer: str
    elapsed: float
    verified: bool
    option_bytes: dict
    warnings: list[str]
```

`stm32 flash --programmer stlink --verify`

### 3.2 编程器支持

| 编程器 | 后端 | 命令 |
|--------|------|------|
| ST-Link/V2/V3 | OpenOCD 或 pyOCD | 配置脚本 |
| J-Link | JLinkExe CLI | 命令脚本 |
| DAP-Link | pyOCD | Python API |
| 串口 ISP | stm32flash | boot 引脚 |

### 3.3 关键能力

- **自动 RDP 处理**：检测 RDP Level 1 → 调 `STM32_Programmer_CLI -rdu` 解锁
- **烧录校验**：`--verify` 读回 Flash 逐字节比对
- **Option Bytes 诊断**：烧录后 dump，检测 WDG/BOR/RDP/BOOT 合理性

### 3.4 烧录配置

项目级 `.stm32-flash.yaml`：
```yaml
programmer: stlink
interface: swd
speed: 4000
verify: true
reset_after: true
```

---
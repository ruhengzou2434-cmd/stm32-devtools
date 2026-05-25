## 4. 串口模块 (`serial/`)

### 4.1 功能

- `stm32 serial capture --port COM3 --baud 115200 --output session.log`
- 实时显示 + 文件写入
- ANSI 转义码过滤
- 二进制模式（HEX dump）
- 日志轮转

### 4.2 日志解析器

```python
@dataclass
class LogEntry:
    timestamp: datetime
    level: str         # "INFO"/"WARN"/"ERROR"/"DEBUG"/"RAW"
    source: str        # 模块名
    message: str
    raw: str
```

内置规则：
- FreeRTOS `printf` 格式（任务名 + 时间戳）
- HAL 错误码（`HAL_ERROR`/`HAL_TIMEOUT`/`HAL_BUSY`）
- 断言失败（`assert_param`）
- HardFault 特征、看门狗复位标记

### 4.3 串口配置

```yaml
serial:
  port: auto
  baud: 115200
  data_bits: 8
  stop_bits: 1
  parity: none
  flow_control: none
```

---
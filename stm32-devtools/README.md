# stm32-devtools

STM32 嵌入式开发 CLI 工具包。

## 安装

```powershell
pip install -e .
```

## 命令总览

| 命令 | 说明 |
|------|------|
| `stm32 project init` | 从 .ioc 初始化项目模型 |
| `stm32 project status` | 显示项目概要 |
| `stm32 project files` | 列出文件树 |
| `stm32 ioc parse` | 解析 .ioc 内容 |
| `stm32 ioc diff` | 对比 .ioc 版本差异 |
| `stm32 build` | 编译 (ARM GCC/CubeIDE/Keil/IAR) |
| `stm32 flash` | 烧录 (ST-Link/J-Link/DAP-Link) |
| `stm32 serial capture` | 串口抓取 |
| `stm32 serial parse` | 日志解析 |
| `stm32 diagnose fault` | 硬件故障诊断 |
| `stm32 diagnose stack` | 栈溢出检测 |
| `stm32 monitor rtos` | RTOS 运行时监控 |
| `stm32 monitor reset-cause` | 复位原因 |
| `stm32 resources check` | 资源冲突检测 |
| `stm32 compat check` | 中间件兼容性验证 |
| `stm32 config show/set` | 配置管理 |

## 当前版本

**v0.1.0-dev** — 包骨架阶段，各命令为占位实现。

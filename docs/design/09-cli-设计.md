## 9. CLI 设计

```
stm32
├── project
│   ├── init <path>              从 .ioc 初始化项目模型
│   ├── status                   显示项目概要
│   ├── files                    列出文件树（标注类型）
│   └── snapshot [list|diff]    配置快照管理
├── ioc
│   ├── parse                    解析 .ioc → 打印摘要
│   └── diff <old> <new>         对比两次 .ioc 差异
├── build
│   ├── [--toolchain] [--generator] [--project] [--verbose] [--clean]
│   └── size                     仅打印固件体积
├── flash
│   ├── [--programmer] [--verify] [--speed]
│   └── options                  读 Option Bytes
├── serial
│   ├── capture [--port] [--baud] [--output]
│   └── parse <logfile>          解析已有日志
├── diagnose
│   ├── fault                    触发故障诊断
│   └── stack                    检查任务栈
├── monitor
│   ├── rtos                     实时 RTOS 状态
│   └── reset-cause              读复位原因
├── resources
│   └── check                    资源冲突检测
├── compat
│   ├── check <chip> <mw1,mw2>   验证中间件兼容性
│   └── list <chip>              列出已验证中间件
└── config
    ├── show                     显示当前配置
    └── set <key> <value>        修改配置
```

---
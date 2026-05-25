## 5. 故障诊断引擎 (`diagnose/`)

### 5.1 故障分类

| 故障类型 | Cortex-M 寄存器 | 诊断策略 |
|---------|----------------|---------|
| HardFault | CFSR, HFSR, BFAR, MMFAR | 总入口，覆盖以下所有 |
| MemManage | MMFAR | 非对齐访问、MPU 违规 |
| BusFault | BFAR | 总线错误，外设时钟未开 |
| UsageFault | CFSR[UFSR] | 除零、未定义指令 |
| StackOverflow | PSP/MSP 越界 | 与栈水位线对比 |
| WatchdogReset | RCC CSR | 读复位标志 |

### 5.2 诊断流程

```
HardFault 触发
  → 读 SCB: CFSR, HFSR, MMFAR, BFAR
  → 读当前 SP（判断 MSP/PSP）
  → 从栈帧提取 PC, LR, xPSR
  → 查 .elf: PC → 函数名 + 源文件行号
  → 查 .map: PC 是否在合法代码段
  → 分类: 栈溢出 / 总线错误 / 非对齐 / 除零
  → 输出诊断报告
```

### 5.3 诊断报告示例

```
=== HardFault 诊断 ===
故障类型: 总线错误 (BusFault)
故障地址: 0x40023800 (RCC->AHB1ENR)
PC:        0x08001234 → lcd_init()  [src/drivers/lcd.c:42]
调用链:
  lcd_init()  ←  GPIOD 的 RCC 时钟未使能
  main()      [src/main.c:89]

建议:
  1. 在 lcd_init() 调用前加入:
     __HAL_RCC_GPIOD_CLK_ENABLE();
  2. 或检查 CubeMX 中 GPIOD 是否启用
```

### 5.4 SWD 依赖

通过 SWD（OpenOCD/pyOCD）读芯片寄存器。编程器保持连接，芯片进入低功耗模式时先 RST 唤醒再读。

---
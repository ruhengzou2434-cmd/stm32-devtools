## 10. Codex Skill 设计 (`embedded-workflow/`)

### 10.1 `SKILL.md` 核心内容

- 项目接入工作流：识别 `.ioc` → `stm32 project init`
- 需求 → 技术栈工作流：分析 → 查兼容性矩阵 → 推荐 → 用户确认
- 开发任务工作流：理解任务 → 资源冲突检测 → 生成代码 → 编译 → 诊断
- 故障排查工作流：串口日志 → 故障分类 → 诊断引擎 → 修复 → 验证
- 编码规范：HAL 惯例、中断安全、FreeRTOS 任务设计、LVGL 内存管理
- 常见陷阱清单：CubeMX 覆盖、DMA 冲突、时钟错误、栈溢出

### 10.2 `references/`

| 优先级 | 文件 | 内容 |
|--------|------|------|
| 🔴 | `stm32-series-diff.md` | F0/F1/F4/G0/H7 系列关键差异 |
| 🔴 | `hal-best-practices.md` | HAL 库使用规范与错误处理模式 |
| 🔴 | `rtos-guide.md` | FreeRTOS/Zephyr/uCOS 选型与配置 |
| 🔴 | `lvgl-migration.md` | LVGL v8→v9 迁移与内存配置 |
| 🔴 | `bootloader.md` | 分区策略、向量表偏移、校验、回滚 |
| 🔴 | `pid-tuning.md` | PID 整定方法、Ziegler-Nichols、数字实现 |
| 🔴 | `dma-guide.md` | DMA 双缓冲/循环/BDMA/FIFO、Stream×Channel 绑定表、Cache 一致性 |
| 🔴 | `interrupt-management.md` | NVIC 优先级分组、ISR 规范、FROM_ISR 范式、临界区粒度 |
| 🔴 | `memory-management.md` | CCM/DTCM/ITCM 用法、MPU 配置、堆策略选型、栈大小估算 |
| 🔴 | `debugging-trace.md` | SWO/ITM/DWT 周期计数、Segger RTT、GPIO toggle 调试 |
| 🔴 | `power-management.md` | Sleep/Stop/Standby 对比、Tickless Idle、外设状态迁移 |
| 🔴 | `testing-patterns.md` | HAL 依赖注入、Unity+CMock 集成、片上自动化测试 |
| 🟡 | `communication-protocols.md` | UART DMA+IDLE 变长帧、I2C 死锁恢复、SPI NSS 管理、CAN bit timing |
| 🟡 | `security.md` | RDP 级别、PCROP、固件签名验签、唯一 ID 认证 |
| 🟡 | `build-optimization.md` | LTO、GC sections、优化等级对 volatile 行为的影响 |

---
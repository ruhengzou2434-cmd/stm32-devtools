# DEVLOG — stm32-devtools

> 2026-05-26 | 61条目 | V0.1 3/37完成 V0.2~V0.5 待开发 | [详细设计](docs/design/)

## V0.1 编译-烧录-串口闭环
目标: .ioc→固件→芯片→串口全链路自动化。

### 脚手架+CLI
| ID | 步骤 | 状态 | 依赖 |
|----|------|:----:|------|
| V0.1-01 | Python 包骨架 (pyproject.toml/目录/CLI入口) | ✅ | — |
| V0.1-02 | CLI 框架 (click) + stm32 --help | ✅ | 01 |
| V0.1-03 | stm32 config (show/set) | ✅ | 02 |

### project/ 项目模型
| ID | 步骤 | 状态 | 依赖 |
|----|------|:----:|------|
| V0.1-04 | ProjectModel/ChipInfo/ClockTree 数据结构 | ⬜ | 01 |
| V0.1-05 | IocParser: 芯片型号+文件树 | ⬜ | 04 |
| V0.1-06 | IocParser: 外设配置 (MxDb.VES[]) | ⬜ | 05 |
| V0.1-07 | IocParser: 时钟树 (Moc.Clock*) | ⬜ | 05 |
| V0.1-08 | IocParser: 中间件 (MxDb.Middleware[]) | ⬜ | 05 |
| V0.1-09 | stm32 project init | ⬜ | 05-08 |
| V0.1-10 | stm32 project status + files | ⬜ | 09 |
| V0.1-11 | FileInfo 三分类 (generated/protected/free) | ⬜ | 04 |
| V0.1-12 | project/ L1 测试 (fixtures) | ⬜ | 05-11 |
| V0.1-13 | CubeMX 版本兼容 (6.x vs 5.x) | ⬜ | 05-08 |
| V0.1-14 | Project Profile (.stm32-profile.yaml 读写,模块间状态共享) | ⬜ | 04 |

### build/ 编译 (ARM GCC + Makefile + CMake)
| ID | 步骤 | 状态 | 依赖 |
|----|------|:----:|------|
| V0.1-15 | ARM GCC 检测器 (ENV→PATH→注册表) | ⬜ | — |
| V0.1-16 | BuildResult/BuildError 数据结构 | ⬜ | 01 |
| V0.1-17 | ArmGCCBuilder: Model→命令+子进程 | ⬜ | 04,15 |
| V0.1-18 | GCC stderr 解析→BuildError | ⬜ | 16 |
| V0.1-19 | stm32 build --generator makefile | ⬜ | 17,18 |
| V0.1-20 | Makefile Windows 路径兼容 | ⬜ | 19 |
| V0.1-21 | CMakeLists.txt 生成器 | ⬜ | 11 |
| V0.1-22 | stm32 build --generator cmake | ⬜ | 21 |
| V0.1-23 | stm32 build size | ⬜ | 19 |
| V0.1-24 | build/ L1+L2 测试 | ⬜ | 19 |

### flash/ 烧录 (ST-Link)
| ID | 步骤 | 状态 | 依赖 |
|----|------|:----:|------|
| V0.1-25 | FlashResult 数据结构 | ⬜ | 01 |
| V0.1-26 | OpenOCD 封装 (连接+烧录+校验) | ⬜ | — |
| V0.1-27 | pyOCD 封装 (连接+烧录+校验) | ⬜ | — |
| V0.1-28 | .stm32-flash.yaml 解析器 | ⬜ | — |
| V0.1-29 | stm32 flash --programmer stlink | ⬜ | 26-28 |
| V0.1-30 | RDP Level1 自动解锁 | ⬜ | 26 |
| V0.1-31 | stm32 flash options | ⬜ | 26 |
| V0.1-32 | flash/ L1 测试 | ⬜ | 26-29 |

### serial/ 串口
| ID | 步骤 | 状态 | 依赖 |
|----|------|:----:|------|
| V0.1-33 | 端口自动检测 (ST-Link VCP) | ⬜ | — |
| V0.1-34 | stm32 serial capture | ⬜ | 33 |
| V0.1-35 | ANSI 过滤 | ⬜ | 34 |
| V0.1-36 | serial 配置解析 | ⬜ | — |
| V0.1-37 | serial/ L1 测试 | ⬜ | 34-35 |

## V0.2 故障诊断 + 兼容性矩阵
### diagnose/ 故障诊断引擎
| ID | 步骤 | 状态 | 依赖 |
|----|------|:----:|------|
| V0.2-01 | ELF 符号表 (pyelftools→PC→函数) | ⬜ | — |
| V0.2-02 | Map 文件解析 (地址段+符号) | ⬜ | — |
| V0.2-03 | SCB 寄存器读取 (SWD,CFSR/HFSR/MMFAR/BFAR) | ⬜ | V0.1-26 |
| V0.2-04 | 栈帧提取 (SP→PC/LR/xPSR) | ⬜ | 03 |
| V0.2-05 | 故障分类 (HardFault/MemManage/BusFault/UsageFault) | ⬜ | 03-04 |
| V0.2-06 | 诊断报告生成器 | ⬜ | 01-05 |
| V0.2-07 | stm32 diagnose fault | ⬜ | 06 |
| V0.2-08 | 栈溢出检测 | ⬜ | 03 |
| V0.2-09 | stm32 diagnose stack | ⬜ | 08 |
| V0.2-10 | diagnose/ L1 测试 | ⬜ | 05-06 |
| V0.2-11 | stm32 verify (骨架检查+USER CODE配对+编译校验) | ⬜ | V0.1-09 |

### compat/ 兼容性矩阵
| ID | 步骤 | 状态 | 依赖 |
|----|------|:----:|------|
| V0.2-12 | matrix.json schema 设计 | ⬜ | — |
| V0.2-13 | 初始数据 F407+F103+H743 | ⬜ | 12 |
| V0.2-14 | validator (✅⚠️❌❓) | ⬜ | 12 |
| V0.2-15 | stm32 compat check | ⬜ | 14 |
| V0.2-16 | stm32 compat list | ⬜ | 14 |
| V0.2-17 | compat/ L1 测试 | ⬜ | 14-16 |

## V0.3 多工具链 + 资源检测 + 运行时监控
| ID | 步骤 | 状态 | 依赖 |
|----|------|:----:|------|
| V0.3-01 | CubeIDEBuilder (.cproject→GCC) | ⬜ | V0.1-16 |
| V0.3-02 | KeilBuilder (UV4.exe) | ⬜ | V0.1-16 |
| V0.3-03 | IarBuilder (IarBuild.exe) | ⬜ | V0.1-16 |
| V0.3-04 | stm32 build 支持 cubeide/keil/iar | ⬜ | 01-03 |
| V0.3-05 | JLink 封装 | ⬜ | V0.1-25 |
| V0.3-06 | DAP-Link 封装 | ⬜ | V0.1-25 |
| V0.3-07 | stm32 flash 支持 jlink/daplink | ⬜ | 05-06 |
| V0.3-08 | 引脚冲突检测 | ⬜ | V0.1-06 |
| V0.3-09 | DMA 冲突检测 | ⬜ | V0.1-06 |
| V0.3-10 | 中断优先级冲突检测 | ⬜ | V0.1-06 |
| V0.3-11 | 资源映射表维护 | ⬜ | 08-10 |
| V0.3-12 | stm32 resources check | ⬜ | 11 |
| V0.3-13 | resources/ L1 测试 | ⬜ | 08-12 |
| V0.3-14 | SWD 读目标内存 (pyOCD) | ⬜ | V0.1-27 |
| V0.3-15 | FreeRTOS 任务遍历 | ⬜ | 14 |
| V0.3-16 | FreeRTOS 栈水位线 | ⬜ | 15 |
| V0.3-17 | FreeRTOS 堆统计 | ⬜ | 15 |
| V0.3-18 | stm32 monitor rtos | ⬜ | 15-17 |
| V0.3-19 | stm32 monitor reset-cause | ⬜ | 14 |
| V0.3-20 | monitor/ L1 测试 | ⬜ | 15-19 |

## V0.4 成熟诊断监控体系
| ID | 步骤 | 状态 | 依赖 |
|----|------|:----:|------|
| V0.4-01 | MemManage 详细诊断 | ⬜ | V0.2-05 |
| V0.4-02 | UsageFault 详细诊断 | ⬜ | V0.2-05 |
| V0.4-03 | 看门狗复位诊断 | ⬜ | V0.2-03 |
| V0.4-04 | 诊断建议自动生成 | ⬜ | V0.2-06 |
| V0.4-05 | Zephyr thread 遍历 | ⬜ | V0.3-14 |
| V0.4-06 | Zephyr 栈水位线 | ⬜ | 05 |
| V0.4-07 | stm32 monitor rtos --os zephyr | ⬜ | 05-06 |
| V0.4-08 | HAL 错误码翻译 | ⬜ | V0.1-34 |
| V0.4-09 | FreeRTOS 日志解析 | ⬜ | V0.1-34 |
| V0.4-10 | stm32 serial parse | ⬜ | 08-09 |
| V0.4-11 | 串口异常→自动触发 diagnose 联动 | ⬜ | 10,V0.2-07 |
| V0.4-12 | stm32 ioc diff | ⬜ | V0.1-05 |
| V0.4-13 | 配置快照 stm32 project snapshot | ⬜ | V0.1-09 |

## V0.5 Skill + References + 验证
| ID | 步骤 | 状态 |
|----|------|:----:|
| V0.5-01 | SKILL.md: 项目接入+需求+技术栈推荐 | ⬜ |
| V0.5-02 | SKILL.md: 代码规范 (HAL/ISR/RTOS/LVGL) | ⬜ |
| V0.5-03 | SKILL.md: 故障排查工作流+失败模式+交接链 | ⬜ |
| V0.5-04 | SKILL.md: 常见陷阱清单 | ⬜ |
| V0.5-05 | references: stm32-series-diff.md | ⬜ |
| V0.5-06 | references: hal-best-practices.md | ⬜ |
| V0.5-07 | references: rtos-guide.md | ⬜ |
| V0.5-08 | references: lvgl-migration.md | ⬜ |
| V0.5-09 | references: bootloader.md | ⬜ |
| V0.5-10 | references: pid-tuning.md | ⬜ |
| V0.5-11 | references: dma-guide.md | ⬜ |
| V0.5-12 | references: interrupt-management.md | ⬜ |
| V0.5-13 | references: memory-management.md | ⬜ |
| V0.5-14 | references: debugging-trace.md | ⬜ |
| V0.5-15 | references: power-management.md | ⬜ |
| V0.5-16 | references: testing-patterns.md | ⬜ |
| V0.5-17 | references: communication-protocols.md | ⬜ |
| V0.5-18 | references: security.md | ⬜ |
| V0.5-19 | references: build-optimization.md | ⬜ |
| V0.5-20 | references: cubemx-boundaries.md | ⬜ |
| V0.5-21 | references: core-rules.md (从踩坑提炼的20条铁律) | ⬜ |
| V0.5-22 | 端到端验证: .ioc→串口完整项目 | ⬜ |

## 受阻记录
*(暂无)*

## 变更日志
| 日期 | 变更 |
|------|------|
| 2026-05-26 | 初始化 61 条目 V0.1~V0.5 |
| 2026-05-26 | 从 1FryPi 借鉴: 任务路由表/VERIFY命令/Profile/cubemx-boundaries/core-rules |

## 6. 运行时监控 (`monitor/`)

### 6.1 FreeRTOS 监控

`stm32 monitor rtos` 实时显示任务状态、栈使用率、CPU 占用、堆剩余。

实现方式：通过 SWD 读 FreeRTOS 内部数据结构（`pxCurrentTCB` → 任务列表）。不要求固件修改。

### 6.2 Zephyr / uCOS

- Zephyr：读 `_kernel` 结构 + thread list
- uCOS：读 `OSTCBCurPtr` / `OSTCBList`

每个 RTOS 对应独立 reader 插件。

### 6.3 通用监控

- **栈水位线**：所有任务栈的 high watermark
- **复位原因**：`RCC->CSR` → LPWRRSTF/WWDGRSTF/IWDGRSTF/SFTRSTF/PORRSTF/PINRSTF

---
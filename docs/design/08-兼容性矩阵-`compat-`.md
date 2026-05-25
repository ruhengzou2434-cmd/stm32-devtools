## 8. 兼容性矩阵 (`compat/`)

### 8.1 `matrix.json` 结构

```json
{
  "STM32F407VGT6": {
    "FreeRTOS": {"min": "10.0.0", "max": "11.1.0", "tested": "10.6.1"},
    "LVGL": {"min": "8.0.0", "max": "9.2.0", "tested": "8.4.0",
             "notes": "v9 需 DMA2D，建议外挂触摸"},
    "FATFS": {"min": "R0.12c", "tested": "R0.14b"},
    "lwIP": {"min": "2.1.0", "tested": "2.2.0",
             "notes": "需 ETH + 外部 PHY"}
  }
}
```

### 8.2 验证逻辑

用户提需求 → Agent 提取中间件组合 → `validator.py` 查表 → 输出：

- ✅ 已验证组合
- ⚠️ 理论兼容但未实测
- ❌ 已知不兼容（禁止推荐）
- ❓ 不在矩阵中（标注未知风险）

---
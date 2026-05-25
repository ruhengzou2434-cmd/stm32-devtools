## 15. 开发日志制度 (`DEVLOG.md`)

### 15.1 日志结构

```markdown
# 开发日志

## [模块名] — [步骤名]
- 状态: ⬜ 待开发 / 🔄 进行中 / ✅ 已完成 / ⚠️ 受阻 / ❌ 取消
- 开始: YYYY-MM-DD
- 完成: YYYY-MM-DD (完成后填写)
- 负责人: (如适用)
- 描述: 具体要做什么
- 产出: 文件列表
- 阻塞项: (受阻时填写)
- 备注: (遇到的问题、技术决策、注意事项)
```

### 15.2 操作命令

- `stm32 devlog list` — 列出所有条目，支持 `--status` 和 `--module` 过滤
- `stm32 devlog add <模块> <步骤> — 新增条目（状态默认 ⬜）
- `stm32 devlog update <id> --status <新状态>` — 更新状态
- `stm32 devlog update <id> --note "<备注>"` — 追加备注
- `stm32 devlog show <id>` — 查看单条详情
- `stm32 devlog block <id> --reason "<原因>"` — 标记受阻

### 15.3 纪律

- **开发前必须先查 DEVLOG**，确认当前应做的条目
- **状态变更必须即时记录**，不允许事后补
- **受阻立即标记**，附阻塞原因
- 每完成一个条目，在对应模块代码中注明 DEVLOG 条目 ID
- DEVLOG 本身纳入 git 版本控制
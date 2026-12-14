# 对白与剧本表达 Skill｜模块索引

| 用户请求 | 模式 | 工作流 | 主要交付 |
|---|---|---|---|
| `PLAN` | 为场景/剧本建立对白策略 | `workflows/dialogue_plan.md` | 对白功能表 + 声音区分表 |
| `WRITE` | 创作或补写对白与剧本表达 | `workflows/dialogue_write.md` | 可用对白稿/剧本页 |
| `DIAGNOSE` | 对白僵硬、解释过多、人物同声 | `workflows/dialogue_diagnosis.md` | 问题证据 + 修改优先级 |
| `REWRITE` | 按指定方向改写对白/动作表达 | `workflows/dialogue_rewrite.md` | 保留项 + 完整改写 + 差异说明 |
| `FORMAT` | 整理场景标题、动作行、对白与转场格式 | `workflows/screenplay_format.md` | 格式化剧本稿 + 格式检查 |

## 最小加载规则
1. 先读 `SKILL.md` 与本索引。
2. 只加载当前模式的主工作流。
3. 只有在跨域依赖明确时才调用一个辅助 Skill。
4. 场景级工作交给场景 Skill；项目状态和跨模块冲突交给总控。
5. 未提供的信息标记 `open`，不擅自补齐。

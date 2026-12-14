# 对白与剧本表达 Skill v1.0.0

将人物意图转化为有角色声音、潜台词、攻防节奏和可拍动作的对白与剧本表达；诊断解释性台词、人物同声和格式问题。

## 安装
将整个 `dialogue-screenplay-expression/` 目录放入 Skills 目录，确保入口文件名为 `SKILL.md`。可单独使用，也可由 `screenplay-development-orchestrator` 调用。

## 快速调用
| `PLAN` | 为场景/剧本建立对白策略 | `workflows/dialogue_plan.md` | 对白功能表 + 声音区分表 |
| `WRITE` | 创作或补写对白与剧本表达 | `workflows/dialogue_write.md` | 可用对白稿/剧本页 |
| `DIAGNOSE` | 对白僵硬、解释过多、人物同声 | `workflows/dialogue_diagnosis.md` | 问题证据 + 修改优先级 |
| `REWRITE` | 按指定方向改写对白/动作表达 | `workflows/dialogue_rewrite.md` | 保留项 + 完整改写 + 差异说明 |
| `FORMAT` | 整理场景标题、动作行、对白与转场格式 | `workflows/screenplay_format.md` | 格式化剧本稿 + 格式检查 |

## 入口
- `SKILL.md`：主入口
- `MODULE_INDEX.md`：任务路由
- `workflows/`：执行步骤
- `templates/`：输入与交付模板
- `tests/`：验收

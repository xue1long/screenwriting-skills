# 故事结构设计 Skill v2.0.0

将创意、梗概或已有大纲开发为具有因果推进、冲突升级、关键转折和有效结局的故事结构。内置 SSI 故事结构智能引擎，根据类型承诺和戏剧机制选择结构策略。

## 对外工作模式
| 模式 | 作用 | 工作流 |
|---|---|---|
| DESIGN | 从创意构建结构 | `workflows/structure_design.md` |
| DIAGNOSE | 证据化诊断现有结构 | `workflows/structure_diagnosis.md` |
| REVISE | 按目标修订结构 | `workflows/structure_revision.md` |
| COMPRESS | 按时长压缩结构 | `workflows/structure_compression.md` |

## SSI 引擎
`ssi/` 包含五维类型识别器、结构决策引擎、混合类型规则、六类策略卡、通用/类型验证器和固定回归样本。SSI 是本 Skill 的内部能力，不是额外 Skill，不改变总控路由。

## 安装
将整个 `story-structure-design/` 目录放入 Skills 目录，确保入口文件名为 `SKILL.md`。

## 测试
在项目根目录运行：`python skills/story-structure-design/ssi/tests/ssi_regression.py`

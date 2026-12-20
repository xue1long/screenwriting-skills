# 能力注册表

| 能力名 | 类型（子Skill/内置工作流/外部待接入） | 版本 | 入口路径 | 输入契约 | 输出契约 | 状态 | 备注 |
|---|---|---|---|---|---|---|---|
| 多电影案例知识库 | 子Skill/知识库 | 1.8.0 | `../../../SKILL.md`、`../../../MODULE_INDEX.md` | 创作症状/机制问题 | 案例机制/证据边界/迁移建议 | installed | 六部案例均 review |
| FDS-001 电影蒸馏标准 | 标准/工作流 | 1.0.0 | `../../../standards/FILM_DISTILLATION_STANDARD.md` | 新电影/拆解目标 | 案例卡/技巧卡/证据台账 | installed | 新电影入库强制标准 |
| 故事结构设计 | 子Skill | 2.0.0 | `../../story-structure-design/SKILL.md` | 结构任务/项目上下文 | 结构诊断/蓝图/节拍/序列 | installed | 唯一深度入口；内置 SSI v1.0.0 |
| 人物与关系设计 | 子Skill | 1.1.0 | `../../character-relationship-design/SKILL.md` | 人物/关系任务 | 人物档案/弧光/关系网 | installed | 唯一深度入口 |
| 对白与剧本表达 | 子Skill | 1.1.0 | `../../dialogue-screenplay-expression/SKILL.md` | 对白/格式任务 | 对白策略/改写/格式稿 | installed | 唯一深度入口 |
| 场景生成与诊断 | 子Skill | 1.0.0 | `../../scene-generation-diagnosis/SKILL.md` | 场景上下文/任务模式 | 蓝图/正文/诊断/改写/序列 | installed | 场景任务优先路由 |
| 故事内核 | 内置工作流 | 1.0.0 | `../workflows/develop_story_core.md` | 创意/项目简报 | premise/logline/主题问题 | built-in | 非独立 Skill |
| 剧本项目总控 | 内置工作流 | 1.2.0 | `../SKILL.md` | 项目任务/状态 | 阶段判断/路由/整合/验收 | built-in | 当前 Skill |
| 结构/人物/对白旧工作流 | 内置工作流 | 1.0.0 | `../workflows/develop_structure.md`、`../workflows/develop_characters.md`、`../workflows/dialogue_and_format.md` | 快速分类/补齐输入 | triage 摘要 | triage-only | 禁止独立交付完整专业工件 |
| 全剧本诊断与修订 | 内置工作流 | 1.0.0 | `../workflows/full_script_review.md`、`../workflows/revision_management.md` | 全稿/修订范围 | 问题地图/修订计划/回归 | built-in | 总控内置工作流 |

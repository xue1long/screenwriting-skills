# 剧本开发总控 Skill v1.2.0

项目级编排器：从项目接收、故事内核、人物、结构、序列、场景、对白到全稿诊断和修订。

## 使用

- 独立安装：将本目录整体放入支持的 Skills 目录，入口为 `SKILL.md`。
- 集成使用：保留在案例知识库的 `skills/screenplay-development-orchestrator/` 路径，由根入口在项目级任务时路由到此。
- 只需要单场戏时，直接使用 `../scene-generation-diagnosis/SKILL.md`，不必启动完整项目流程。

## 主要文件

- `SKILL.md`：总控入口、能力注册、状态治理与边界。
- `MODULE_INDEX.md`：用户任务到工作流的路由。
- `workflows/`：项目主流程、故事内核、结构、人物、对白、全稿诊断、整合与修订。
- `templates/`：项目简报、项目状态、故事圣经、阶段交付和能力注册。
- `tests/`：阶段 Gate 与总控自检。

## 设计约束

总控管理项目流程、接口、状态、整合和验收。结构、人物、场景、对白的专业深度任务必须路由至本包已安装的对应子 Skill；总控旧同名工作流仅用于 triage-only，不得产出完整专业工件。

## 专业子 Skill 路由
- 故事结构设计：`../story-structure-design/SKILL.md`
- 人物与关系设计：`../character-relationship-design/SKILL.md`
- 对白与剧本表达：`../dialogue-screenplay-expression/SKILL.md`
- 场景生成与诊断：`../scene-generation-diagnosis/SKILL.md`

总控不再独立承担上述专业任务的深度执行；保留内置工作流用于快速初判和兼容旧项目。当前版本：v1.2.0。

# 剧本开发总控 Skill｜模块索引

## 一、先按用户任务路由

| 用户请求/症状 | 首选流程 | 协作能力 | 主要交付 |
|---|---|---|---|
| 只有一个创意，不知道怎么开始 | `workflows/project_intake_and_routing.md` → `workflows/develop_story_core.md` | 案例库按需 | 项目简报、premise、logline |
| 有梗概，想发展成电影/短剧 | `workflows/project_pipeline.md` | 故事内核、结构、人物、对白、场景子 Skill | 分阶段开发包 |
| 故事核心不够吸引人 | `workflows/develop_story_core.md` | 案例库可选 | premise/logline/主题问题；不输出正式结构蓝图 |
| 中段拖沓/故事散 | `../story-structure-design/SKILL.md` | 案例库结构模块、T02/T10/T14 | 结构骨架、序列任务表 |
| 人物扁平/关系没有戏 | `../character-relationship-design/SKILL.md` | 案例库人物/冲突模块 | 人物档案、关系网、弧光 |
| 不知道下一步做什么 | `workflows/project_intake_and_routing.md` | 根据当前阶段路由 | 唯一下一步任务 |
| 需要设计一场戏/一组戏 | 场景子 Skill 对应工作流 | 案例库按需 | 场景蓝图/正文/序列地图 |
| 对白不自然/信息全靠解释 | `../dialogue-screenplay-expression/SKILL.md` | 场景子 Skill 模块04 | 对白策略与改写 |
| 已有完整剧本，想找问题 | `workflows/full_script_review.md` | 场景子 Skill用于抽样单场 | 全稿问题地图、修订优先级 |
| 多个模块给出互相冲突的方案 | `workflows/integration_and_conflict_resolution.md` | 相关模块复核 | 冲突决议与统一稿 |
| 修改后担心破坏前文 | `workflows/revision_management.md` | 场景子 Skill/案例库 | 变更日志、回归检查 |
| 想把电影方法用于原创剧本 | 上级案例库 `../../workflows/cross_case_transfer.md` | 总控管理原创约束 | 迁移方案 |

## 二、当前能力清单

### 已安装子 Skill
- 故事结构设计：`../story-structure-design/SKILL.md`。
- 人物与关系设计：`../character-relationship-design/SKILL.md`。
- 对白与剧本表达：`../dialogue-screenplay-expression/SKILL.md`。
- 多电影案例库：`../../SKILL.md`；索引 `../../MODULE_INDEX.md`。
- 场景生成与诊断：`../scene-generation-diagnosis/SKILL.md`；索引 `../scene-generation-diagnosis/MODULE_INDEX.md`。

### 总控内置工作流（不是独立子 Skill）

**唯一入口约束：结构、人物、对白领域的深度工作必须交给上方对应子 Skill。下列同名旧流程仅作 triage-only（快速分流、补齐输入、定位症状），不得生成完整专业交付物。**
- 故事内核：`workflows/develop_story_core.md`
- 故事结构：`workflows/develop_structure.md`（triage-only；专业任务唯一调用结构 Skill）
- 人物系统：`workflows/develop_characters.md`（triage-only；专业任务唯一调用人物 Skill）
- 对白与格式：`workflows/dialogue_and_format.md`（triage-only；专业任务唯一调用对白 Skill）
- 全稿诊断：`workflows/full_script_review.md`
- 修订治理：`workflows/revision_management.md`

## 三、最小加载规则

1. 先读本索引和总控 `SKILL.md`。
2. 只加载一个主工作流；需要时最多加两个辅助模块。
3. 场景任务交给场景子 Skill，不在总控里重复执行场景引擎。
4. 电影案例只在有明确创作问题时调用；默认一主一辅，最多三部。
5. 全稿诊断不能只抽样一场戏后推断整部剧本；必须按结构层级抽样并标注覆盖范围。
6. 项目很小（如一分钟短视频）时，允许压缩阶段；不可为了流程而增加无用文档。

## 四、阶段地图

| 阶段 | 核心问题 | 关键工件 | Gate |
|---|---|---|---|
| 0 项目定义 | 写什么、给谁看、做多长 | Project Brief | G0 |
| 1 故事内核 | 为什么这个故事值得讲 | Premise / Logline / Theme Question | G1 |
| 2 世界与类型 | 故事承诺和规则是什么 | Genre Promise / World Rules | G1 |
| 3 人物系统 | 谁想要什么，为什么冲突 | Character Bible / Relationship Map | G3 |
| 4 故事结构 | 事件如何因果推进 | Beat Sheet / Structure Map | G2 |
| 5 序列/分集 | 每段剧情完成什么任务 | Sequence Map / Episode Map | G4 |
| 6 场景开发 | 如何转化成可拍摄戏剧 | Scene Cards / Draft Scenes | G5 |
| 7 对白与格式 | 如何准确呈现 | Dialogue Pass / Script Draft | G6 |
| 8 全稿诊断 | 全片/全剧是否成立 | Review Report | G6 |
| 9 修订定稿 | 修改是否有效且无回归问题 | Revision Log / Final Draft | G7 |

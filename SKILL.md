---
name: ai-screenwriting-development-system
version: 1.8.0
description: AI 编剧开发知识系统总入口。项目级创作、续作、全稿诊断与多能力协调由剧本开发总控 Skill 编排；电影案例库与场景生成诊断 Skill 提供专业能力。
---

# AI 编剧知识库与开发系统

## 项目级总控路由（v1.8.0）

本系统采用“项目总控 + 专业子 Skill + 多电影案例知识库”的分层架构。以下入口清单是本包的**唯一权威路由表**：

| 能力 | 唯一深度执行入口 | 职责边界 |
|---|---|---|
| 项目接收、阶段规划、项目状态、跨模块整合、全稿审查与修订治理 | `skills/screenplay-development-orchestrator/SKILL.md` | 总控负责编排、接口、状态和验收；不代替专业 Skill 产出结构/人物/对白/场景深度工件 |
| 故事结构设计、诊断、修订、压缩及类型策略选择 | `skills/story-structure-design/SKILL.md` | SSI 类型识别、主/辅结构策略、因果、冲突升级、节拍与类型验证 |
| 人物与关系设计、诊断、弧光、群像 | `skills/character-relationship-design/SKILL.md` | 人物欲望/需求/缺陷、行为策略、关系动力与变化 |
| 对白规划、写作、诊断、改写、格式 | `skills/dialogue-screenplay-expression/SKILL.md` | 角色声音、潜台词、对白攻防、剧本表达与格式 |
| 单场生成、诊断、改写、连续场景设计 | `skills/scene-generation-diagnosis/SKILL.md` | 场景目标、阻碍、策略、升级、选择、转折与状态变化 |
| 电影机制研究、案例比较、原创迁移、新电影蒸馏 | 本文件与 `MODULE_INDEX.md` | 提供案例证据和可迁移机制；案例状态及证据边界以库内标注为准 |

### 路由硬规则
1. 完整项目或跨阶段任务先进入总控；总控按上表将专业任务分派给对应 Skill。
2. 结构、人物、对白和场景的深度任务必须由对应专业 Skill 执行；总控内同名旧工作流仅允许 `triage-only`（需求澄清、症状初判、整理输入），不得生成竞争性的完整专业工件。
3. 故事内核（premise、logline、主题问题）可由总控内置 `develop_story_core.md` 处理；一旦进入结构蓝图、人物系统、场景或对白深度制作，必须切换到对应专业入口。
4. 独立单项任务可直接进入对应专业 Skill，不强制启动完整项目流程。
5. 若入口清单、能力注册表或模块索引发生冲突，以本节路由表为待修复基准；运行前必须报告冲突，不得自行选择旧路由。

总控入口：`skills/screenplay-development-orchestrator/SKILL.md`。专业子 Skill 的索引、工作流和验收标准均以各自目录为准。

---

# 多电影案例知识库

## 1. Skill 定位

本 Skill 是一个**多电影案例型编剧知识库**，不是丧尸电影百科，也不是剧情复述器。它从不同影片中提取可迁移的叙事机制，帮助模型诊断用户原创故事，提出有理由、可执行且保留原创性的修改方案。

案例库的基础原则：

> 外部灾难提供压力，空间和规则组织行动，人物选择驱动冲突，代价和关系变化赋予故事情感与主题。

当前核心案例：
- 《釜山行》：移动封闭空间、群像生存、人物弧光、希望与破灭循环。
- 《首尔站》：社会边缘视角、制度性排斥、灾难中的公共治理。
- 《#活着》：单空间生存、资源消耗、孤独与远程连接。
- 《死亡录像》：受限视点、信息差、垂直空间关卡。
- 《活死人黎明》(2004)：避难所治理、群体规则和资源分配。
- 《僵尸世界大战》：全球灾难、调查任务链、多地点结构。

## 2. 何时调用

- “故事中段很拖/重复”：优先加载 `modules/02_story_structure.md`，再从 `cases/` 选择《#活着》或《僵尸世界大战》，并调用 T02、T10、T11 或 T14。
- “主角没有成长/反派扁平”：加载 `modules/03_character_design.md`，回看《釜山行》或《活死人黎明》，调用 T03、T04。
- “群像没有内部冲突/团队不真实”：加载 `modules/04_conflict_design.md`，将《活死人黎明》(2004)仅用于商场基地、入口和突围；复杂治理需另找支持更强的案例，T13 只能谨慎调用。
- “只有外部灾害，没有社会主题”：加载《首尔站》，调用 T15。
- “单地点故事空/资源压力弱”：加载《#活着》，调用 T11。
- “悬疑不紧张/解释太多/视角混乱”：加载《死亡录像》，调用 T12。
- “世界观很大但像拼盘”：加载《僵尸世界大战》，调用 T14。
- “场景缺少电影感”：加载 `modules/06_cinematic_space.md`，并选择空间最相近的案例。
- “把方法用到我的原创剧本”：执行 `workflows/cross_case_transfer.md`，不要默认只调用《釜山行》。
- “组合几部电影的方法开发故事”：执行 `workflows/multi_case_design.md`。

不要每次加载全部案例。先读 `MODULE_INDEX.md`，再选 1 个主案例和至多 2 个辅助案例。

## 2A. 新电影案例的强制蒸馏标准

当用户要求拆解一部尚未入库的电影、把电影提炼成技巧卡，或扩充案例库时，必须先读取 `standards/FILM_DISTILLATION_STANDARD.md`，并执行 `workflows/film_distillation.md`。新案例必须使用 `templates/film_case_template.md`；每张技巧卡必须使用 `templates/technique_card_template.md`；关键主张按 `templates/evidence_ledger_template.md` 登记。发布前运行 `tests/distillation_quality_checklist.md`。

必须区分 `[F]` 影片事实、`[I]` 分析解释、`[H]` 假设推断和 `[P]` 迁移原则。不得虚构场景、时间码、版本信息或主创意图。默认新案例至少完成 L1 宏观分析；如未完成 L2/L3/L4，不得声称完成逐场或镜头级拆解。


## 2B. 六部案例修复状态（v1.3.0）

六部电影已按 FDS-001 统一重写，建立独立 Claim Ledger；所有案例目前为 `review`，不是 `approved`。桌面修订平均分 77.5/100。详细报告：`audits/FDS001_六部电影修复报告_2026-12-13.md`；评分卡：`audits/FDS001_SCORECARD.json`。

| 案例 | 分数 | 状态 | 调用边界 |
|---|---:|---|---|
| 《釜山行》 | 82 | `review` | 结构/人物较成熟；序列时间码尚未在指定观看版本复核。 |
| 《首尔站》 | 74 | `review` | 可研究边缘视角和封锁；注意海善/基雄/锡圭关系的剥削与控制语境。 |
| 《#活着》 | 79 | `review` | 可研究定性资源曲线；禁止编造未出现的资源库存数量。 |
| 《死亡录像》 | 79 | `review` | 可研究受限视点；ICAA 75 分钟与 RT 78 分钟并列，声画时间关系待复核。 |
| 《活死人黎明》(2004) | 75 | `review` | 重点用作商场避难空间/协作/突围案例；T13 仅 partial/weak，不继承 1978 原版的讽刺。 |
| 《僵尸世界大战》 | 76 | `review` | 可学习任务段落，也要识别地点连接不均；结尾是病原体伪装策略，不是治愈。 |

每个案例现有 10—11 条序列级 Claim，但未声称完成逐镜头复看。精确时间码、L3 场景卡和 L4 镜头证据必须在指定版本核对后填写。未达到 85 分前，不得列为默认权威案例。

## 3. 工作流程

### A. 识别创作任务

区分电影案例分析、原创故事诊断、故事开发、单场戏修改、类型研究和技巧解释。

### B. 描述具体症状

不要停留在“没意思”“不紧张”“人物不立体”。将问题转成可观察症状：目标不清、阻碍重复、资源规则不稳定、角色没有主动选择、信息差不公平、场景结束没有状态变化等。

### C. 选择案例

根据 `MODULE_INDEX.md` 选择主案例和辅助案例。每次解释选择理由，不因题材相似就机械套用。

### D. 提取机制

按以下顺序：
1. 原片中可观察到的事件、人物行动或空间规则。
2. 对其戏剧功能的分析解释。
3. 该机制成立的条件。
4. 用户故事中可以对应的角色、资源、空间或规则。
5. 需要保留、替换和避免复制的内容。

### E. 输出原创方案

提供清楚的改动步骤，并说明可能副作用。必要时填写 `templates/cross_case_comparison_template.md`、`templates/survival_resource_ledger_template.md` 或其他模板。

## 4. 必须遵守的分析规则

1. **区分观察与推断。** 用“影片呈现”描述可观察事实，用“可以理解为”描述结构解释，用“迁移建议”描述创作规则。
2. **不伪造官方资料。** 三幕划分、节拍和人物弧光分析属于对成片的解释，不是官方创作声明。
3. **尊重版本差异。** 《活死人黎明》2004 年重拍版与 1978 年原版必须明确区分。
4. **不把技巧当公式。** T01—T15 是可选工具，不是每个故事都必须满足的规则。
5. **保留原创性。** 迁移戏剧功能，不复制电影角色、台词、标志性场景和具体情节链。
6. **保持因果。** 危机升级、地点切换和角色变化必须由先前事件、人物决定或已建立的规则推动。
7. **让人物通过选择变化。** 不以角色口头宣言替代行动证据。
8. **评价要有来源。** 对影片优缺点的评价要说明是何种评论观点；不要把影评观点伪装成客观事实。
9. **避免空泛评价。** “更紧张”“更感人”“更有冲突”必须进一步说明如何实现。

## 5. 知识入口

- `standards/FILM_DISTILLATION_STANDARD.md`：统一电影拆解蒸馏标准 FDS-001。
- `workflows/film_distillation.md`：新电影案例的标准蒸馏流程。
- `templates/film_case_template.md`：统一电影案例模板。
- `templates/technique_card_template.md`：统一技巧卡模板。
- `templates/evidence_ledger_template.md`：证据登记模板。
- `tests/distillation_quality_checklist.md`：电影蒸馏验收表。
- `MODULE_INDEX.md`：问题—案例—模块路由。
- `modules/`：通用分析维度（故事、人物、冲突、情绪、空间）。
- `cases/00_case_selection_and_comparison.md`：案例选择逻辑和跨电影对比。
- `cases/01_seoul_station.md`：制度性排斥与边缘视角。
- `cases/02_alive.md`：单空间生存资源曲线。
- `cases/03_rec.md`：受限视点与信息控制。
- `cases/04_dawn_of_the_dead.md`：避难所微型社会。
- `cases/05_world_war_z.md`：宏观灾难任务链。
- `cases/06_train_to_busan.md`：移动封闭空间、人物弧光和群像生存。
- `modules/`：通用分析维度；`cases/`：扩展电影案例和跨案例索引。
- `techniques/`：T01—T15 独立技巧卡。
- `workflows/`：诊断、原创迁移、场景设计、跨案例迁移和多案例组合。
- `templates/`：节拍表、人物弧光、场景卡、案例比较和资源台账。
- `research/SOURCE_REGISTER.md`：来源登记与事实边界。
- `tests/output_quality_checklist.md`：输出质量标准。
- `scene_audits/README.md`：六部电影 L3 场景审计索引。
- `templates/scene_audit_template.md`：统一场景级审计卡。

## 6. 默认质量门槛

输出前检查：
- 是否针对用户真正的问题，而非泛泛复述电影？
- 案例选择是否有明确理由？
- 是否区分电影事实、影评判断和模型分析？
- 是否说明机制成立的条件和边界？
- 是否将方法落实到用户的角色、目标、空间、资源或场景？
- 是否保留原创设定并避免照搬？
- 是否识别至少一个可能的副作用？

若未通过，先修正，再给用户建议。

## 7. 版本记录

### v1.2.1
- 完成六部电影的初次 FDS-001 桌面审计，形成修复前评分、问题清单和整改优先级；状态记录已由 v1.3.0 修订结果取代。
- 新增机器可读评分卡与整改待办。

### v1.2.0
- 新增 FDS-001 统一电影拆解蒸馏标准。
- 新增案例、技巧卡和证据登记模板。
- 新增电影蒸馏工作流及专项质量验收清单。
- 新增新电影入库的强制标准与发布门槛。

### v1.3.0
- 六部电影完成 FDS-001 桌面标准化修复；新建《釜山行》独立案例。
- 六部案例统一 YAML、L1/L2 分析声明、10—11 条 Claim Ledger、迁移方法、局限和重新评分。
- 修正《首尔站》关系描述、《#活着》片长口径、《死亡录像》75/78 分钟来源差异、《活死人黎明》2004/1978 版本边界及《僵尸世界大战》结尾策略。
- 校准 T02/T10、T05/T06、T11/T13、T12/T06、T15/T13 边界；T01—T15 增加证据支持强度要求。
- 所有案例暂为 `review`，等待指定发行版本的时间码/场景复核。


## 2C. 场景级深度审计（v1.4.0）

六部核心电影已新增 `scene_audits/` 关键戏剧场景单元审计文件。调用时先读取 `scene_audits/README.md`，再按具体电影读取对应文件。每张场景卡记录 [F] 事件、场景目标、冲突、障碍、转折、状态变化、[I] 功能、[P] 迁移方法、失效风险和来源置信度。

**重要边界：** 这些文件属于 `L3-selective / desk-audited`：基于公开事件顺序和已有 Claim Ledger 形成关键场景单元，不等于逐帧看片、完整剪辑场次清单或时间码审定。不得生成虚构时间码。要求完整场次/精确时间码时，必须取得指定发行版并按 `templates/scene_audit_template.md` 逐场核验。L4 镜头/视听结论另行标记，不得从剧情梗概推断摄影机运动、镜头大小或声音先后。

### v1.5.0
- 新增独立 `skills/scene-generation-diagnosis/` 子 Skill，支持场景生成、证据化诊断、目标化改写和连续场景设计。
- 新增场景引擎、目标/阻碍/选择、电影化表达、对白潜台词、因果连续性、张力节奏等模块。
- 新增场景蓝图、诊断报告、序列地图、改写记录模板及质量门禁。
- 与六部电影案例库、T01—T15 技巧卡和 FDS-001 建立受限证据检索关系。

### v1.4.0
- 六部电影新增 L3-selective 关键戏剧场景单元深度审计，共覆盖各片 11—15 个场景单元。
- 增加场景目标、冲突、障碍、转折、状态变化、情绪、迁移方法、失效风险和证据置信度字段。
- FDS-001 新增第 7 节 L3 场景审计规则，明确时间码诚信、因果审核、L3/L4 分离和发布门槛。
- 所有场景时间码保持未核验，不把二手时间线冒充逐帧观看记录；六部案例继续保持 review。


场景 Claim 台账：`scene_audits/SCENE_CLAIM_LEDGER.csv`。F（事实）、I（解释）、P（迁移）分别编号；所有条目当前保持 review，不能视为逐帧核验完成。

## 2D. 场景生成与诊断子 Skill（v1.0.0）

当用户要求写一场戏、诊断场景、改写场景或设计连续场景链时，优先调用独立子 Skill：`skills/scene-generation-diagnosis/SKILL.md`。先读取其 `MODULE_INDEX.md`，按问题最小加载模块，不要把它与电影案例分析混为同一任务。

- 生成场景：`skills/scene-generation-diagnosis/workflows/generate_scene.md`
- 诊断场景：`skills/scene-generation-diagnosis/workflows/diagnose_scene.md`
- 改写场景：`skills/scene-generation-diagnosis/workflows/rewrite_scene.md`
- 连续场景设计：`skills/scene-generation-diagnosis/workflows/design_sequence.md`
- 质量门禁：`skills/scene-generation-diagnosis/tests/scene_quality_gate.md`

子 Skill 可检索本案例库的 T01—T15 和六部电影 L3-selective 审计，但必须保留案例 `review` 状态、Claim ID 与未核验时间码边界。生成原创场景时迁移戏剧机制，不复制电影的具体场景、台词和标志性情节。



## 2E. 项目级剧本开发总控 Skill（v1.2.0）

当用户希望从创意开发完整剧本、继续已有项目、协调多个能力、做全稿诊断或管理多轮修订时，读取 `skills/screenplay-development-orchestrator/SKILL.md`。总控负责项目阶段、状态、专业路由、跨模块整合和质量门禁。

- 总控索引：`skills/screenplay-development-orchestrator/MODULE_INDEX.md`
- 完整开发流程：`skills/screenplay-development-orchestrator/workflows/project_pipeline.md`
- 项目接收与路由：`skills/screenplay-development-orchestrator/workflows/project_intake_and_routing.md`
- 全稿诊断与修订：`skills/screenplay-development-orchestrator/workflows/full_script_review.md`、`skills/screenplay-development-orchestrator/workflows/revision_management.md`
- 专业子 Skill：故事结构、人物关系、场景生成诊断、对白表达，分别以各自 `SKILL.md` 为唯一深度执行入口。

**能力边界：** 总控可内置执行故事内核、项目管理、全稿整合与修订治理；结构、人物、场景、对白的专业深度工作必须路由到已安装的对应子 Skill。总控旧同名工作流仅为 `triage-only`，不得替代专业子 Skill。

### v1.8.0
- 修复根入口旧能力声明与专业 Skill 注册表冲突。
- 将根入口、模块索引、总控入口和 README 的路由边界统一为同一套规则。
- 增加可执行的《收到》联合回归测试脚本与固定样本工件。

### v1.7.1
- 三个专业 Skill 的 13 个工作流按模式分化；总控旧工作流降级为 `triage-only`。
- 增加场景 Skill 路径完整性规则和工作流差异化测试。

### v1.6.0
- 新增项目级剧本开发总控 Skill，协调项目接收、故事内核、结构、人物、序列、场景、对白、全稿诊断、整合和修订。
- 新增项目状态/故事圣经/能力注册/阶段门禁规范；明确专业子 Skill 与内置工作流的边界。


## v1.8.0 故事结构智能引擎
故事结构设计 Skill 内置 SSI v1.0.0。SSI 负责五维故事类型识别、结构策略决策、混合类型管理和类型专属验证；不新增专业 Skill、不改变总控路由。详细说明见 `skills/story-structure-design/ssi/README.md`。

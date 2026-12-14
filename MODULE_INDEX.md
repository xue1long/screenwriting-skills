# 模块索引与案例路由（v1.8.0）

本索引用于决定“当前问题应该加载什么”，避免每次把整个知识库塞进上下文。


## 统一蒸馏标准（新案例必须遵循）

- `standards/FILM_DISTILLATION_STANDARD.md`：FDS-001 完整标准。
- `workflows/film_distillation.md`：新电影拆解、证据记录、技巧提炼和发布流程。
- `templates/film_case_template.md`：统一案例文件结构。
- `templates/technique_card_template.md`：统一技巧卡字段。
- `templates/evidence_ledger_template.md`：事实/解释/推断/迁移原则的证据登记。
- `tests/distillation_quality_checklist.md`：发布前验收。

新电影入库前先读标准；默认至少完成 L1 宏观分析。未经逐场证据支持，不得宣称完成逐场或镜头级拆解。

## FDS-001 修复后状态（2026-12-13）

六部案例已完成桌面标准化修订，全部有 10—11 条 Claim Ledger。**平均 77.5 分；无案例达到 85 分正式发布线；六部均为 `review`，不是 `approved`。**

| 案例 | 分数 | 状态 | 调用边界 |
|---|---:|---|---|
| 《釜山行》 | 82 | `review` | 结构/人物成熟；未完成指定发行版时间码复核。 |
| 《首尔站》 | 74 | `review` | 使用边缘视角/封锁分析；准确处理海善、基雄、锡圭的剥削关系。 |
| 《#活着》 | 79 | `review` | 使用定性资源曲线；不得编造库存数量；KOFIC 97 分钟。 |
| 《死亡录像》 | 79 | `review` | 受限视点强项；ICAA 75 与 RT 78 分钟并列，声画时序待复核。 |
| 《活死人黎明》（2004） | 75 | `review` | 商场基地/入口/协作/突围；T13 仅 partial/weak，勿归入 1978 原版讽刺。 |
| 《僵尸世界大战》 | 76 | `review` | 任务链可作局部模型和反例；结尾为病原体伪装策略，不是治愈。 |

修复报告：`audits/FDS001_六部电影修复报告_2026-12-13.md`；评分：`audits/FDS001_SCORECARD.json`；待办：`audits/REMEDIATION_BACKLOG.md`。序列锚点不等于时间码；需对具体发行版复核后再申请 `approved`。

## 一、按创作问题路由

| 用户任务 / 症状 | 首选案例 | 通用模块 | 技巧卡 | 建议输出 |
|---|---|---|---|---|
| 故事不知道真正讲什么 | 釜山行、首尔站 | `01_case_core` | T01、T15 | 表层故事、人物故事、主题问题 |
| 中段拖沓、危机重复 | 釜山行、#活着、僵尸世界大战 | `02_story_structure` | T02、T10、T11、T14 | 阶段目标、危机性质、资源/任务链 |
| 单地点故事太静态 | #活着、死亡录像 | `02_story_structure`、`06_cinematic_space` | T06、T11、T12 | 空间规则、资源曲线、信息变化 |
| 人物没有成长 | 釜山行 | `03_character_design` | T01、T04 | 初始策略、选择阶梯、终极选择 |
| 反派/对照人物扁平 | 釜山行、活死人黎明 | `03_character_design` | T03、T13 | 镜像关系、利益逻辑、群体立场 |
| 群像内部没有戏 | 活死人黎明、首尔站 | `03_character_design`、`04_conflict_design` | T05、T13、T15 | 资源分配、规则、权力关系 |
| 场景只有外部危险 | 釜山行、死亡录像 | `04_conflict_design` | T05、T06、T12 | 目标—阻碍—选择—代价—变化 |
| 惊悚缺少信息差 | 死亡录像 | `05_emotional_design`、`06_cinematic_space` | T12 | 视点表、声音线索、揭示顺序 |
| 资源压力不可信 | #活着 | `04_conflict_design` | T11 | 资源台账、消耗与补给规则 |
| 避难所/基地冲突薄弱 | 活死人黎明（2004，仅作空间/群体共处参考） | `04_conflict_design` | T13（审计后谨慎调用） | 治理矩阵、入口与资源控制；注意 2004 版内部派系冲突较弱 |
| 灾难只有奇观，没有社会观察 | 首尔站 | `01_case_core`、`04_conflict_design` | T15 | 边缘人物、制度措施和具体后果 |
| 多地点故事像拼盘 | 僵尸世界大战（正反两面案例） | `02_story_structure` | T14（需同时读取审计警示） | 任务链、地点段落交付物与片段化风险 |
| 牺牲/结尾不感人 | 釜山行 | `03_character_design`、`05_emotional_design` | T04、T07、T09 | 情感投入与选择兑现 |
| 把案例方法用于原创故事 | 先诊断，再匹配案例 | 相关模块 | 依问题选择 | 执行 `workflows/cross_case_transfer.md` |
| 组合多部电影的机制 | 选择一主一辅案例 | 相关模块 | 每部最多取 1—2 项 | 执行 `workflows/multi_case_design.md` |

## 二、案例模块简表

| 文件 | 核心机制 | 主要输入 | 主要输出 |
|---|---|---|---|
| `modules/01_case_core.md` + 外部逆向拆解报告 | 釜山行：类型发动机与人物主题 | 故事梗概 | 核心问题、主角弧光；详见 `cases/06_train_to_busan.md` |
| `cases/00_case_selection_and_comparison.md` | 六部案例比较与路由 | 创作症状 | 主/辅案例选择 |
| `cases/01_seoul_station.md` | 制度性排斥、边缘视角 | 社会议题/群体故事 | 制度冲突与人物行动 |
| `cases/02_alive.md` | 单空间生存、资源消耗 | 单地点故事 | 资源曲线和心理压力 |
| `cases/03_rec.md` | 受限视点、信息控制 | 悬疑/恐怖场景 | 视点规则和揭示顺序 |
| `cases/04_dawn_of_the_dead.md` | 商场避难空间、外部围困、群体共处；治理冲突为局部/待验证 | 群像/基地故事 | 空间、入口与群体关系；不把 2004 版作为强治理范例 |
| `cases/05_world_war_z.md` | 全球危机、跨地点调查；同时包含片段化段落风险 | 多地点故事 | 任务拆分与地点因果；需对照审计报告 |
| `cases/06_train_to_busan.md` | 移动封闭空间、人物弧光、群像生存 | 连续旅程/灾难群像 | 车厢关卡、选择阶梯、情绪兑现 |

## 三、技巧卡索引

| ID | 名称 | 解决的问题 |
|---|---|---|
| T01 | 主题问题化 | 主题抽象、人物选择不聚焦 |
| T02 | 希望与破灭循环 | 中段疲软、危机没有波动 |
| T03 | 镜像人物设计 | 主角与反面角色缺少主题对照 |
| T04 | 小选择铺垫大选择 | 人物转变突兀 |
| T05 | 多层冲突叠加 | 场景只有外部事件 |
| T06 | 场景冲突化 | 场景只是背景 |
| T07 | 情感价值积累 | 牺牲和失去缺乏分量 |
| T08 | 情绪交替 | 情绪单一、观众疲劳 |
| T09 | 首尾呼应 | 结尾没有回收 |
| T10 | 危机性质升级 | 危机重复、只增加数量 |
| T11 | 单空间生存资源曲线 | 单地点故事静态、资源压力不可信 |
| T12 | 受限视点与信息控制 | 悬疑缺少信息差、视角不稳定 |
| T13 | 避难所微型社会 | 群像内部缺少规则和权力冲突 |
| T14 | 宏观灾难的任务链 | 多地点故事像拼盘 |
| T15 | 制度性威胁与边缘视角 | 社会议题空泛、缺少具体权力后果 |

## 四、最小加载原则

- 单一问题：1 个主模块 + 至多 2 张技巧卡。
- 案例迁移：1 个主案例 + 1 个辅助案例，必要时加载跨案例工作流。
- 综合诊断：2—4 个模块，不必默认加载全部案例。
- 完整案例研究：加载所选电影的案例模块，再按维度加载通用模块。
- 多案例组合：明确一主一辅；除非用户要求，否则不要同时调用三部以上电影。

## 五、案例标准化修复后的使用规则

- 当前六部均为 `review`，不得描述为 FDS-001 正式通过。
- Claim ID 用于将结构解释回连到具体序列锚点；没有时间码时不应生成时间码。
- 使用 T13 时明确区分临时治理与制度排斥；使用 T14 时同时检查任务链弱连接。
- 详细修复记录见 `audits/FDS001_六部电影修复报告_2026-12-13.md`。


## 场景级审计入口（v1.4.0）

用户要求逐场戏拆解、场景功能诊断或场景迁移时，先加载 `scene_audits/README.md`，再选取对应案例文件。所有文件均为 L3-selective 关键场景单元桌面审计；未核验的时间码不得补猜。需要精确时码时，必须针对用户指定版本完成实际看片。
- `《首尔站》`：`scene_audits/01_seoul_station_scene_audit.md`
- `《#活着》`：`scene_audits/02_alive_scene_audit.md`
- `《死亡录像》`：`scene_audits/03_rec_scene_audit.md`
- `《活死人黎明》（2004）`：`scene_audits/04_dawn_of_the_dead_scene_audit.md`
- `《僵尸世界大战》`：`scene_audits/05_world_war_z_scene_audit.md`
- `《釜山行》`：`scene_audits/06_train_to_busan_scene_audit.md`


场景 Claim 台账：`scene_audits/SCENE_CLAIM_LEDGER.csv`。F（事实）、I（解释）、P（迁移）分别编号；所有条目当前保持 review，不能视为逐帧核验完成。


## 场景生成与诊断 Skill（v1.5.0）

独立子 Skill 入口：`skills/scene-generation-diagnosis/SKILL.md`。

| 任务 | 入口 |
|---|---|
| 生成单场 | `skills/scene-generation-diagnosis/workflows/generate_scene.md` |
| 诊断单场 | `skills/scene-generation-diagnosis/workflows/diagnose_scene.md` |
| 改写单场 | `skills/scene-generation-diagnosis/workflows/rewrite_scene.md` |
| 设计连续场景 | `skills/scene-generation-diagnosis/workflows/design_sequence.md` |

遵循子 Skill 的最小加载原则；案例调用仍须遵守本索引中的 `review` 状态、Claim ID 和时间码诚信要求。


## 剧本开发总控 Skill（v1.2.0）

当用户要求从创意开发完整剧本、续作项目、协调多个能力、全稿诊断或管理修订时，优先读取 `skills/screenplay-development-orchestrator/SKILL.md`。

- 总控模块索引：`skills/screenplay-development-orchestrator/MODULE_INDEX.md`
- 完整项目流程：`skills/screenplay-development-orchestrator/workflows/project_pipeline.md`
- 项目接收与路由：`skills/screenplay-development-orchestrator/workflows/project_intake_and_routing.md`
- 全稿诊断：`skills/screenplay-development-orchestrator/workflows/full_script_review.md`
- 项目状态模板：`skills/screenplay-development-orchestrator/templates/project_state_template.md`
- 阶段质量门禁：`skills/screenplay-development-orchestrator/tests/project_quality_gates.md`

总控负责项目管理、故事内核、全稿整合与修订治理；结构、人物、对白和场景深度任务必须调用各自已安装的专业子 Skill。总控旧同名工作流仅用于 `triage-only`，不得替代专业入口。电影案例检索仍调用本知识库根入口。

## 专业子 Skill 唯一深度入口（系统 v1.7.2）
- 故事结构设计：`skills/story-structure-design/SKILL.md`
- 人物与关系设计：`skills/character-relationship-design/SKILL.md`
- 对白与剧本表达：`skills/dialogue-screenplay-expression/SKILL.md`
- 场景生成与诊断：`skills/scene-generation-diagnosis/SKILL.md`
- 项目总控：`skills/screenplay-development-orchestrator/SKILL.md`


## 故事结构智能引擎 SSI（v1.0.0）
故事结构设计任务由 `skills/story-structure-design/SKILL.md` 唯一深度执行；类型识别和结构策略选择按需加载 `skills/story-structure-design/ssi/README.md` 及其策略卡。总控不重复执行类型判断。

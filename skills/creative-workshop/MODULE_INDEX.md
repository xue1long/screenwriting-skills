# 创意工坊模块索引

## 一、按用户任务路由

| 用户请求/症状 | 模式 | 主工作流 | 主要交付 |
|---|---|---|---|
| 只有一个模糊想法，想先看几个方向 | `IDEATE` | `workflows/idea_generation_and_screening.md` | 候选清单、风险、假设、来源记录 |
| 已有几个创意，不知道选哪个 | `SCREEN` | `workflows/idea_generation_and_screening.md` | 逐项筛选理由、证据边界、排序建议 |
| 需要比较候选并准备进入下一步 | `COMPARE` | `workflows/idea_generation_and_screening.md` | 比较视图、取舍依据、用户选择检查点 |
| 已经选定创意，要开发正式故事内核 | — | 交接 `../screenplay-development-orchestrator/workflows/develop_story_core.md` | 不在本 Skill 执行 |
| 已有故事，要做因果结构/节拍 | — | 路由 `../story-structure-design/SKILL.md` | 不在本 Skill 执行 |
| 需要人物深描、场景或对白 | — | 路由对应专业 Skill | 不在本 Skill 执行 |
| 要一轮短剧批量候选、定向候选或生成后审计 | `IDEATE` / `SCREEN` | `workflows/idea_generation_and_screening.md` + `templates/short-drama-prompt-pack.md` | 短剧候选清单、生成后审计记录、用户选择检查点 |
| 要长篇小说的创意种子与欲望层追问 | `IDEATE` / `SCREEN` | `workflows/idea_generation_and_screening.md` + `templates/novel-idea-card.md` | Obsidian 可用创意卡（暂定种子与构思提示） |
| 要把元素/机制/限制条件混合成一批候选 | `IDEATE` | `workflows/idea_generation_and_screening.md` + `templates/hybrid-idea-batch-prompt.md` | 六条（或用户指定数量）混合创意候选 |

## 二、可选模板与提示词包（按需，不默认启用）

以下模板均为可选；用户明确要求的数量、表格列或输出格式优先于模板默认值。未要求时仍按常规默认 3—5 个候选执行。

| 模板 | 用途 | 默认与覆盖 | 边界 |
|---|---|---|---|
| `templates/short-drama-prompt-pack.md` | 短剧批量模式、定向模式与生成后审计 | 批量默认 10 条；定向默认 8 条；用户显式数量/格式优先 | 只到候选/审计；不产出故事内核四字段或结构/人物/场景/对白深度工件 |
| `templates/novel-idea-card.md` | Obsidian 可用长篇小说创意卡与欲望层提示词 | 可选；用户可自行改字段或输出格式 | 一句话摘要为暂定创意种子，不是正式 premise/logline；三个压力检查点为构思提示，不是正式节拍；不写小说大纲或正文 |
| `templates/hybrid-idea-batch-prompt.md` | 混合创意批量提示词 | 默认 6 条；用户显式数量/格式优先 | 混合需写清元素间真实作用；只到候选层 |
| `templates/idea_shortlist.md` | 通用候选清单与筛选记录 | 常规 3—5 个候选 | 不含故事内核四字段成品或结构工件 |

## 三、可选知识资产（按需检索）

### 通用模块

| 资产 | 工坊用途 | 使用边界 |
|---|---|---|
| `../../modules/04_conflict_design.md` | 检查候选能否产生可行动的外部、利益、关系或价值冲突 | 框架启发，不是评分公式 |
| `../../modules/03_character_design.md` | 检查是否存在隐含的主角欲望、信念/策略、压力与选择；可提示镜像人物方向 | 不做完整人物档案或弧光设计 |
| `../../modules/05_emotional_design.md` | 检查预期情绪是否有信息、关系与代价支撑 | 只做可信度筛选，不预测观众或做情绪曲线 |
| `../../modules/06_cinematic_space.md` | 检查空间、物件、通道、资源与信息限制能否成为可拍摄机制 | 不做场景生成、调度或序列设计 |
| `../../modules/02_story_structure.md` | 至多检查是否存在可信的前进动力线索 | 重叠结构域；不产出因果链、幕或节拍 |

### 案例索引与机制

| 资产 | 可借鉴的机制方向 | 限制 |
|---|---|---|
| `../../cases/00_case_selection_and_comparison.md` | 六部案例比较与调用治理索引 | 全部 `review`；片名不是具体主张的证据 |
| `../../cases/01_seoul_station.md` | 边缘视角、制度性排斥、准入/封锁冲突 | 不把公共机构简化为单一反派 |
| `../../cases/02_alive.md` | 单地点资源、通信与心理压力 | 不编造资源库存；并非严格单一房间 |
| `../../cases/03_rec.md` | 受限视点、延迟信息、封闭建筑 | 片长版本存在并列；未逐镜头核验 |
| `../../cases/04_dawn_of_the_dead.md` | 固定基地、入口规则、突围路线 | 不过度声称复杂治理或讽刺 |
| `../../cases/06_train_to_busan.md` | 移动封闭空间、群像选择、空间关卡 | 场景时间码未核验 |
| `../../cases/05_world_war_z.md` | 多地点任务概念；也可筛查地点拼盘风险 | 任务连接强度不均，不作统一强范例 |

### 默认可检索技巧卡

| 资产 | 用途 | 限制 |
|---|---|---|
| `../../techniques/T05_多层冲突叠加.md` | 检查多层压力是否真实碰撞 | 不要求每场或每个候选具备全部层次 |
| `../../techniques/T06_场景冲突化.md` | 提示空间规则、准入、资源与障碍机制 | 只到概念层，不做场景蓝图 |
| `../../techniques/T03_镜像人物设计.md` | 可选地提示主角/对照人物张力 | 非必需，不做完整人物设计 |
| `../../techniques/T07_情感价值积累.md` | 检查牺牲或失去是否有前置价值支撑 | 不保证情绪，不做节拍映射 |
| `../../techniques/T08_情绪交替.md` | 比较预期情绪纹理，标出可能单一持续语域的概念 | 只做概念级筛查，不做逐拍情绪映射 |
| `../../techniques/T10_危机性质升级.md` | 检查危机是否可能改变性质而非只增加强度 | 仅概念层；细节升级属于下游 |
| `../../techniques/T11_单空间生存资源曲线.md` | 提示受困地点中资源变化如何改变行动 | 可选模式；不编造数量；区别于 T13 |
| `../../techniques/T12_受限视点与信息控制.md` | 提示基于可知/不可知信息的视点概念 | 不混淆为 T06 的物理空间；不做逐镜头揭示 |
| `../../techniques/T14_宏观灾难的任务链.md` | 提示多地点概念并筛查地点连接风险 | 结构邻近；不产出任务链或序列 |

其他技巧卡不默认加载。案例与技巧卡的具体主张必须带 Claim ID、支持强度与位置；缺失时只作概念启发，不得声称已验证。

## 四、最小加载规则

1. 先读 `SKILL.md` 与本索引；只加载一个主工作流。
2. 每次默认只选 1—3 个与当前候选问题直接相关的模块或技巧卡；案例最多 1 主 + 1 辅，除非用户要求横向比较。
3. 不把全部案例、全部技巧卡或全部模块一次性塞入上下文。
4. 任何时候都把 `review` 状态、证据强度与未核验边界随引用一起保留。
5. 用户已选定创意时不在本 Skill 内继续生成，直接交接故事内核工作流。

## 五、边界提醒

- 本 Skill 的唯一职责是候选创意生成、筛选与交接前准备；可选模板只是加速与记录工具，不扩大所有权。
- premise、logline、核心戏剧问题、主题问题由 `develop_story_core` 唯一负责，不在本 Skill 输出。
- 因果结构、故事发动机、转折与节拍由 `../story-structure-design/SKILL.md` 负责。
- 人物、场景、对白深度工作分别路由对应专业 Skill。
- 长篇小说创意卡的一句话摘要只是暂定创意种子，不是正式 premise/logline；三个压力检查点是构思提示，不是正式节拍；不扩展为小说大纲、章节规划或散文正文。

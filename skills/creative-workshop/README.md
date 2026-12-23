# 创意工坊 Skill v1.1.0

围绕模糊创意生成多个可比较的候选方向，按需检索电影案例、通用模块与技巧卡做证据感知的筛选，并停在用户明确选择检查点。v1.1.0 增加可选提示词包与创意卡模板；模板不自动启用，用户显式数量/格式优先于默认值。

## 解决什么问题

- 只有一个模糊想法，需要先看到几种真正不同的方向。
- 已有若干创意，需要比较冲突潜力、人物行动空间、情绪支撑、空间/信息或制作风险。
- 需要把所选方向交给下游故事内核开发，但不想让 AI 替用户拍板。

## 使用

- 独立安装：将本目录整体放入支持的 Skills 目录，入口为 `SKILL.md`。
- 集成使用：保留在案例库的 `skills/creative-workshop` 路径，由根入口或项目总控在需要候选创意生成/筛选时路由到此。
- 已经确定创意并要正式故事内核开发时，直接使用 `../screenplay-development-orchestrator/workflows/develop_story_core.md`，不必经过本 Skill。
- 已有故事需要因果结构/节拍时，直接使用 `../story-structure-design/SKILL.md`。

## 主要文件

- `SKILL.md`：入口、所有权边界、筛选原则与交接规则。
- `MODULE_INDEX.md`：任务路由、可选知识资产与最小加载。
- `workflows/idea_generation_and_screening.md`：简报、生成、筛选、来源处理与选择交接。
- `templates/idea_shortlist.md`：候选清单与筛选记录。
- `templates/short-drama-prompt-pack.md`：可选短剧提示词包——批量模式默认 10 条、定向模式默认 8 条、生成后审计。
- `templates/novel-idea-card.md`：可选 Obsidian 可用长篇小说创意卡与欲望层提示词；一句话摘要标为暂定创意种子而非正式 premise/logline，三个压力检查点标为构思提示而非正式节拍。
- `templates/hybrid-idea-batch-prompt.md`：可选六条混合创意批量提示词（默认 6 条，可被用户数量/格式覆盖）。
- `tests/quality_gate.md`、`tests/validation_checklist.md`：质量门禁与自检清单。

## 可选模板的默认值与覆盖

- 所有模板均为可选，不是必经流程；未要求时仍使用常规 3—5 个候选的默认流程。
- 用户明确给出的候选数量、表格列或输出格式优先于任何模板默认值。
- 短剧提示词包的生成后审计只审计既有清单，不新增候选、不替代用户选择。

## 设计约束

本 Skill 不拥有也不产出 premise、logline、核心戏剧问题、主题问题；这些字段由 `develop_story_core` 唯一负责。因果结构、故事发动机、转折与节拍属于故事结构设计 Skill；完整人物、场景与对白工作也不在本 Skill 范围。案例库资产当前均为 `review`，只能作为有条件的机制启发；缺少 Claim ID、支持强度与位置的案例/技巧卡主张只能作为概念草案展示。长篇小说创意卡只到创意种子与构思追问，不扩展为小说大纲、章节规划或散文正文。

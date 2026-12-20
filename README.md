# Screenwriting Skills

**AI-powered modular screenwriting skill system**（面向 AI Agent 的模块化编剧技能体系）。项目将故事结构、人物关系、场景生成与诊断、对白表达、电影案例分析及跨技能项目流程组织为可按需读取的 Markdown Skills。

> 当前源基线为 v1.8.0。该仓库提供 Skill 源文件与离线工件验证；尚未验证特定 Agent 的安装、发现或运行时调用流程。

## 能力

- 总控 Skill：接收项目、规划开发阶段、管理状态并路由专业工作。
- 故事结构设计：构建和诊断因果、冲突升级、转折、结局与类型策略。
- 人物与关系设计：设计欲望、需求、人物弧光、关系动力和群像。
- 场景生成与诊断：按目标、阻碍、策略、升级、选择和状态变化设计场景。
- 对白与剧本表达：规划角色声音、潜台词、对白攻防、动作与格式。
- 案例库：提供六部电影案例、15 张技巧卡、电影蒸馏标准及证据边界。
- SSI v1.0.0：在故事结构 Skill 内提供五维类型识别、主辅策略选择和六类策略卡。

## 架构与入口

根 [SKILL.md](SKILL.md) 是电影案例库与项目路由入口；[MODULE_INDEX.md](MODULE_INDEX.md) 是模块索引。五个独立子 Skill 的入口如下：

| Skill | 入口 |
|---|---|
| 项目总控 | [`skills/screenplay-development-orchestrator/SKILL.md`](skills/screenplay-development-orchestrator/SKILL.md) |
| 故事结构设计 | [`skills/story-structure-design/SKILL.md`](skills/story-structure-design/SKILL.md) |
| 人物与关系设计 | [`skills/character-relationship-design/SKILL.md`](skills/character-relationship-design/SKILL.md) |
| 场景生成与诊断 | [`skills/scene-generation-diagnosis/SKILL.md`](skills/scene-generation-diagnosis/SKILL.md) |
| 对白与剧本表达 | [`skills/dialogue-screenplay-expression/SKILL.md`](skills/dialogue-screenplay-expression/SKILL.md) |

子 Skill 的 `SKILL.md` 使用包含 `name`、`version`、`description` 的 YAML frontmatter。各入口及其 `MODULE_INDEX.md` 给出进一步模块和工作流路径。兼容 Agent 应从其文档规定的 Skill 目录/发现流程加载这些入口；本仓库尚未声明对 Codex、Claude Code 或其他具体产品完成安装验证。

## 目录

```text
.
├── SKILL.md, MODULE_INDEX.md       # 案例库入口和总索引
├── skills/                          # 5 个独立 Skill 与 SSI
├── cases/, scene_audits/, audits/   # 案例、场景审计和验证报告
├── modules/, techniques/            # 案例分析模块和技巧卡
├── workflows/, standards/           # 工作流和电影蒸馏标准
├── templates/                       # 创作、诊断和证据模板
└── tests/                            # 离线回归脚本、清单与固定样本
```

## 安装与使用

这是 Markdown Skill 源包，不含独立安装器或运行时路由程序。将需要的 Skill 目录放入目标 Agent 支持的 Skill 搜索位置，并按该 Agent 当前文档配置发现；也可以在 Agent 会话中直接提供对应 `SKILL.md` 和其引用的模块。仓库目录本身尚未被验证为任一 Agent 的自动加载路径。

使用时先读项目总控或相应专业入口，再按需读取其模块索引、工作流、模板和案例。例如，要求“诊断短片的故事结构并给出压缩方案”时，加载 `skills/story-structure-design/SKILL.md`，按该入口引用 `MODULE_INDEX.md` 与工作流执行；跨阶段项目再由总控编排。

## 验证

需要 Python 3（标准库即可）。在仓库根目录运行：

```powershell
python tests/run_v1_8_0_all_regressions.py
```

该命令运行 v1.8.0 包级离线回归、SSI 回归和仓库一致性检查，并写入 `audits/V1.8.0_ALL_REGRESSION_RESULTS.json` 及各套件结果。这些检查验证本地包工件、文档一致性和预设样本，不等同于 Agent 运行时或真实模型调用测试。

## 正式知识与研究资产

`skills/`、`modules/`、`techniques/`、`workflows/`、`standards/` 和 `templates/` 是当前 v1.8.0 集成源中的正式项目资产。电影案例、场景审计与来源登记保留各自的分析/证据属性，不应被当作影片原始剧本或逐字事实的替代品。

B7-01D-16 至 B7-01D-23-R1 是独立研究与证据恢复项目；其历史 ZIP、内部 coder 提交、sealed key、仲裁材料和 staging 工作区不属于此发布树。HOR-MECH-01 至 HOR-MECH-04 仍为 `draft`，且 `promotion_blocked = true`；没有集成或升级它们。原始 18 张类型策略卡集合并未在 v1.8.0 正式源中找到。B7-01D-23-R1 的证据恢复未宣称完成。

## 开发状态

正式系统 v1.8.0 包含 5 个子 Skill、六部电影案例、15 张技巧卡及 SSI 的 6 张类型策略卡。历史变更按 `CHANGELOG.md` 与 v1.3.0–v1.8.0 版本文件记录；v1.2.1/v1.2.0 根入口原记录已迁入 `CHANGELOG.md`。本次仓库整理不构成 Skill 版本升级。当前兼容性和测试说明见 [skill_compatibility_report.md](skill_compatibility_report.md) 与 [test_results.md](test_results.md)。

## 路线图

- 确认公开发布范围与发布流程（许可证已采用 MIT，见 `LICENSE`）。
- 对外部 Agent 的发现和加载流程做可复现验证后，再声明具体兼容性。
- 按正式证据门槛完成研究恢复；达到标准前维持策略卡草稿状态。
- 持续维护引用、回归样本和模块索引。

## License

本项目采用 MIT License，全文见 [LICENSE](LICENSE)。再分发或复用须保留许可证中的版权与许可声明。

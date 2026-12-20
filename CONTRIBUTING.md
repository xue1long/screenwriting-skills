# Contributing

感谢你为 Screenwriting Skills 提交改进。提交前请先阅读对应 Skill 入口、`MODULE_INDEX.md` 和相关工作流，保持现有模块边界与状态标注。

## 新增或修改 Skill

1. 在 `skills/<skill-name>/` 建立独立目录，入口文件命名为 `SKILL.md`。
2. frontmatter 至少包含唯一的 `name`、版本和可发现的 `description`。
3. 在入口中说明职责、边界、何时调用、工作流程和质量检查，并通过相对路径引用模块。
4. 添加准确的 `MODULE_INDEX.md`、必要模板和可区分任务类型的检查案例。
5. 同步更新根 `SKILL.md` / `MODULE_INDEX.md` 的路由（如适用）及 README。

## 新增知识模块或案例

- 将稳定、可复用的原则放入适当正式目录；研究中的假设、未核实结论和历史草稿留在明确标记的研究区域。
- 电影案例遵循 `standards/FILM_DISTILLATION_STANDARD.md`，使用 `templates/film_case_template.md`、`templates/technique_card_template.md` 和 `templates/evidence_ledger_template.md`。
- 清楚标记影片事实、分析解释、假设推断和迁移原则；记录来源、定位信息、版本和核验状态。
- 不提交未经授权的剧本全文、内部盲测答案、密钥或私人研究材料。

## 策略卡状态

新增策略卡须提供唯一 ID、状态、来源和证据引用。`draft` 卡保持草稿状态，除非正式晋级门槛已完成并有可审阅记录。HOR-MECH-01 至 HOR-MECH-04 当前为 `draft` 且 `promotion_blocked = true`；贡献不得擅自改变该状态。不得补造原始 18 张类型策略卡。

## 路径约定

- `skills/<skill>/` 内的反引号路径一律以当前 Markdown 文件所在目录为基准解析。
- 仓库根目录及其他顶层目录（`cases/`、`modules/`、`workflows/`、`techniques/`、`standards/`、`templates/`、`tests/`、`audits/`、`scene_audits/`、`research/`）中的反引号路径以仓库根目录为基准，也允许相对当前文件目录解析（例如 `cases/` 内指向上级 `scene_audits/` 目录的引用）。
- Markdown 链接按标准相对当前文件解析。
- 新增或修改引用后运行 `python tests/repo_consistency.py`，不得留断链。

## 测试与引用

- 修改 SSI 或包级验证逻辑时运行 `python tests/run_v1_8_0_all_regressions.py`（含 `tests/repo_consistency.py` 仓库一致性检查）。
- 更新 Markdown、JSON 或模板引用时检查所有相对路径；JSON 文件须保持有效语法。
- 测试应覆盖行为差异或明确不变量，不要为了通过而删除失败用例。
- 测试结果应说明脚本、结果和限制；离线静态/样本测试不能表述成真实 Agent 运行时测试。

## 提交变更

提交应聚焦、可复核，说明变更动机、受影响模块、验证结果及未解决问题。不要包含 `.staging/`、恢复包、个人路径、密钥、coder 冻结提交或不相关 ZIP。项目采用 MIT License，详见 `LICENSE`；公开贡献和再分发须保留许可证声明。

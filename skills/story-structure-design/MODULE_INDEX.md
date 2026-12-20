# 故事结构设计 Skill｜模块索引 v2.0.0

| 用户请求 | 模式 | 工作流 | 主要交付 |
|---|---|---|---|
| 从创意/梗概开发故事 | DESIGN | `workflows/structure_design.md` | 类型画像、结构决策记录、结构方案、Beat Sheet、因果链 |
| 分析现有大纲/剧本结构问题 | DIAGNOSE | `workflows/structure_diagnosis.md` | 类型化问题地图、证据、根因、优先级 |
| 按指定目标修改结构 | REVISE | `workflows/structure_revision.md` | 修改合同、类型承诺保护、完整修订结构、差异审计 |
| 适配短片/短视频/集数 | COMPRESS | `workflows/structure_compression.md` | 类型专属必留节点、时长节拍表、压缩风险 |

## SSI 智能引擎路由

1. 先读取 `ssi/README.md`。
2. 所有模式先加载 `ssi/engine/story_classifier.md` 与 `ssi/engine/structure_selector.md`。
3. 混合类型或主次不清时加载 `ssi/engine/hybrid_type_rules.md`。
4. 按主类型加载一张策略卡；辅助类型最多再加载两张。
5. 所有任务加载 `ssi/validators/universal_structure_gate.md`；再加载 `ssi/validators/genre_promise_gate.md`。
6. 策略卡：`ssi/strategies/comedy.md`、`ssi/strategies/mystery.md`、`ssi/strategies/horror.md`、`ssi/strategies/revenge.md`、`ssi/strategies/survival_adventure.md`、`ssi/strategies/romance_emotional.md`。

## 最小加载规则
- 不把题材当类型；职场/仙侠/末日是题材，喜剧/悬疑/恐怖等是观众体验承诺。
- 默认 1 个主类型 + 最多 2 个辅助类型。
- 用户指定结构和已确认项目设定优先于引擎推断。
- 识别不确定时给候选与证据，不强行定类。
- 场景级工作交给场景 Skill；人物深描交给人物 Skill；项目状态和跨模块冲突交给总控。

## 输出模板
- `templates/ssi_decision_record.md`：故事画像、主/辅策略选择和类型承诺验证记录。

## 测试
- 工作流差异化：`tests/workflow_differentiation_test.md`
- SSI 离线回归：`ssi/tests/ssi_regression.py`
- 固定案例：`ssi/fixtures/`

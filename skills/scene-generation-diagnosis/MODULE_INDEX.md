# 场景生成与诊断模块索引

## 按用户问题路由

| 用户问题 | 首选模块/工作流 | 必要输出 |
|---|---|---|
| “帮我写一场戏” | `workflows/generate_scene.md` + `modules/01_scene_engine.md` | 蓝图+正文 |
| “这场戏为什么不好看” | `workflows/diagnose_scene.md` | 证据化问题清单 |
| “把这段改得更紧张/自然/感人” | 先 `diagnose_scene`，再 `rewrite_scene` | 完整改写稿+变化说明 |
| “这几场戏怎么连接” | `workflows/design_sequence.md` + `modules/05_causality_and_continuity.md` | 场景链和状态图 |
| “人物太被动” | `modules/02_objective_obstacle_choice.md` | 目标、策略、选择阶梯 |
| “场景只有说话” | `modules/03_cinematic_expression.md` + `modules/04_dialogue_and_subtext.md` | 动作化和潜台词方案 |
| “悬念不够” | `modules/03_cinematic_expression.md` + T12 | 信息分配表 |
| “动作戏看不懂” | `modules/03_cinematic_expression.md` + T06 | 空间地图、动作因果 |
| “冲突太多很乱” | `modules/01_scene_engine.md` + T05边界 | 主冲突与次冲突排序 |
| “结尾没有劲” | `modules/02_objective_obstacle_choice.md` + T04/T07/T09 | 选择、代价、回收设计 |

## 模块说明

1. `modules/01_scene_engine.md`：场景职责、八步戏剧引擎、进入/退出状态。
2. `modules/02_objective_obstacle_choice.md`：人物目标、阻碍、策略、升级、选择与代价。
3. `modules/03_cinematic_expression.md`：空间、动作、道具、声音、视点和可拍摄性。
4. `modules/04_dialogue_and_subtext.md`：对白目标、战术、潜台词、信息量与声音差异。
5. `modules/05_causality_and_continuity.md`：因果链、规则、场景衔接、状态台账。
6. `modules/06_tension_emotion_and_pacing.md`：张力、情绪波形、节奏与释放。

## 工作流

- `workflows/generate_scene.md`
- `workflows/diagnose_scene.md`
- `workflows/rewrite_scene.md`
- `workflows/design_sequence.md`

## 最小加载原则

- 单场生成：主控入口 + 模块 01、02；按需要加入 03/04/05/06。
- 单场诊断：主控入口 + 模块 01、05 + 质量门禁；再按症状加载一个专门模块。
- 场景改写：先诊断，再加载与修改目标有关的最多 3 个模块。
- 连续场景：模块 01、02、05、06；必要时案例库最多选 1 个主案例和 2 个辅助案例。


## 路径与调用约束（v1.0.1）
- 本目录下工作流文件名必须与上方 `SKILL.md` 的能力模式表一致：`workflows/generate_scene.md`、`workflows/diagnose_scene.md`、`workflows/rewrite_scene.md`、`workflows/design_sequence.md`。
- 模块引用必须使用仓库内真实文件名；当前连续性模块为 `modules/05_causality_and_continuity.md`。
- 若索引引用的文件不存在，视为包完整性错误：停止调用该路径，先修复索引或文件，不得静默跳过。

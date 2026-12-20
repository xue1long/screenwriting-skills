# CHANGELOG v1.7.2

## 修复
1. 根 `SKILL.md` frontmatter 升级到 1.7.2，并重写项目级路由说明，删除与三大专业子 Skill 已安装状态冲突的旧能力声明。
2. 根 `SKILL.md`、根 `MODULE_INDEX.md`、系统 README、总控 `SKILL.md`、总控 README 统一专业深度执行入口与 `triage-only` 边界。
3. 总控 `SKILL.md` frontmatter 从 1.0.0 同步到其已存在的 v1.2.0 路由实现；总控 README 同步为 v1.2.0。
4. 增加固定《收到》60 秒回归样本、基准剧本和离线可执行回归脚本。

## 回归范围
- 入口版本与能力声明一致性。
- 总控与根入口的唯一深度路由一致性。
- 专业 Skill 工作流文件存在、数量和内容非完全重复。
- 《收到》故事约束、人物弧光、场景道具、关键选择、对白回扣与跨 Skill 接口不变量。

## 测试边界
v1.7.2 的原回归脚本（tests/run_v1_7_2_regression.py）是当时执行用的包级静态与工件回归，不调用外部模型，也不代表部署后的 agent-to-agent Skill runtime 测试。60 秒仍需实拍或按最终剪辑版本计时。该脚本在 v1.8.0 一致性整理中移除，历史结果不再由当前仓库复现；当前包级回归见 `tests/run_v1_8_0_regression.py`。

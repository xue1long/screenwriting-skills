# Skill compatibility report

The repository contains one root Markdown Skill entry and five child `SKILL.md` entries with `name`, `version`, and `description` frontmatter. Root and child indexes explain the modules and workflows to load. There is no standalone installer, runtime loader/router, or Agent-specific package configuration in the recovered source.

The project is therefore a structured Markdown Skill source package. Compatibility with a specific Agent's discovery path has **not** been broadly verified. Do not claim tested Codex, Claude Code, or other product support until installation and entry discovery have been exercised against that product's current documented workflow.

## Isolated runtime smoke check (2026-12-20)

OpenCode CLI 1.19.6 on Windows discovered and invoked the package from an isolated temporary workspace. The repository root was linked into the workspace at `.claude/skills/ai-screenwriting-development-system`; `opencode debug skill` then listed the root and all five child skills, including the nested `skills/*/SKILL.md` entries. A fresh `opencode run` session using `opencode/deepseek-v4.1-flash-free` completed `skill` tool loads for `ai-screenwriting-development-system`, `screenplay-development-orchestrator`, `story-structure-design`, `dialogue-screenplay-expression`, and `scene-generation-diagnosis`, then produced a routed response for a read-only prompt. Only the `skill` tool was invoked; no files were edited.

This verifies discovery and root/direct Skill invocation for that single OpenCode/Windows configuration. It does not verify Codex, Claude Code, other agents or operating systems, deeper workflow-file execution, production output quality, or deterministic model behavior.

#!/usr/bin/env python3
"""Offline package regression for AI Screenwriting System v1.8.0.

This validates package structure, authoritative routing metadata, workflow presence,
and preserved Shoudao sample artifacts. It does NOT invoke an LLM or external Skill runtime.
"""
from pathlib import Path
import json, re, sys
ROOT = Path(__file__).resolve().parents[1]
checks=[]
def check(name, condition, detail=""):
    checks.append({"check": name, "pass": bool(condition), "detail": detail})

def read(rel): return (ROOT/rel).read_text(encoding="utf-8")

def frontmatter_version(text):
    m=re.search(r"(?ms)^---\s*\n(.*?)\n---", text)
    if not m: return None
    v=re.search(r"(?m)^version:\s*([0-9.]+)\s*$",m.group(1))
    return v.group(1) if v else None

root_skill=read("SKILL.md")
orch_skill=read("skills/screenplay-development-orchestrator/SKILL.md")
root_readme=read("README.md")
orch_readme=read("skills/screenplay-development-orchestrator/README.md")
module_index=read("MODULE_INDEX.md")
orch_index=read("skills/screenplay-development-orchestrator/MODULE_INDEX.md")
check("root_version_1.8.0", frontmatter_version(root_skill)=="1.8.0", str(frontmatter_version(root_skill)))
check("orchestrator_version_1.2.0", frontmatter_version(orch_skill)=="1.2.0", str(frontmatter_version(orch_skill)))
check("root_readme_version_1.8.0", "系统 v1.8.0" in root_readme and "v1.8.0" in root_readme)
check("orchestrator_readme_version_1.2.0", "总控 Skill v1.2.0" in orch_readme)
for stale in ["当前已安装的专业子 Skill 是多电影案例库和", "结构、人物、对白和全稿审查暂由总控内置工作流执行", "当前真实集成的专业能力是多电影案例库和场景生成与诊断 Skill"]:
    check("stale_claim_absent:"+stale[:24], stale not in root_skill+orch_skill+orch_readme)

routes={
 "orchestrator":"skills/screenplay-development-orchestrator/SKILL.md",
 "story_structure":"skills/story-structure-design/SKILL.md",
 "character_relationship":"skills/character-relationship-design/SKILL.md",
 "dialogue_expression":"skills/dialogue-screenplay-expression/SKILL.md",
 "scene_generation":"skills/scene-generation-diagnosis/SKILL.md",
}
for name,path in routes.items():
    check("route_exists:"+name,(ROOT/path).is_file(),path)
    check("root_route_declared:"+name,path in root_skill,path)
check("root_has_unique_routing_contract","唯一权威路由表" in root_skill and "triage-only" in root_skill)
check("orchestrator_has_unique_deep_routes","唯一深度执行入口" in orch_skill and "triage-only" in orch_skill)
check("orchestrator_registry_has_all_specialists", all(p in orch_skill for p in ["../story-structure-design/SKILL.md","../character-relationship-design/SKILL.md","../dialogue-screenplay-expression/SKILL.md","../scene-generation-diagnosis/SKILL.md"]))
check("module_index_mentions_v1.2.0","总控 Skill（v1.2.0）" in module_index)
check("module_index_no_old_installed_claim","暂由总控内置工作流执行" not in module_index)

# All referenced workflow paths in the orchestrator's routing table must resolve.
for rel in re.findall(r"`((?:workflows|\.\./[^`]+/workflows)/[^`]+\.md)`", orch_skill):
    resolved=(ROOT/"skills/screenplay-development-orchestrator"/rel).resolve()
    check("orchestrator_workflow_exists:"+rel, resolved.is_file(), rel)

# Specialist workflow files: assert expected counts and distinct file bodies.
workflow_sets={
 "story_structure":("skills/story-structure-design/workflows",4),
 "character_relationship":("skills/character-relationship-design/workflows",4),
 "dialogue_expression":("skills/dialogue-screenplay-expression/workflows",5),
 "scene_generation":("skills/scene-generation-diagnosis/workflows",4),
}
for name,(folder,expected) in workflow_sets.items():
    files=sorted((ROOT/folder).glob("*.md"))
    check("workflow_count:"+name,len(files)==expected,f"{len(files)}/{expected}")
    normalized={re.sub(r"\s+"," ",f.read_text(encoding="utf-8")).strip() for f in files}
    check("workflow_bodies_not_identical:"+name,len(normalized)==len(files),f"unique={len(normalized)}")

# Sample regression: preserve the same fixed creative contract and golden screenplay.
brief=read("tests/fixtures/shoudao_60s/project_brief.md")
screenplay=read("tests/fixtures/shoudao_60s/golden_screenplay.md")
required_brief=["60 秒","小雨","阿凯","经理仅通过工作群消息出现","7 个节拍","主动说明边界","这回是你自己收到的"]
for token in required_brief:
    check("sample_brief_invariant:"+token,token in brief)
required_script=["17:59","自动回复：收到","谁留下补数据？","关闭自动回复","明早九点给你","请确认先保证数据准确","工作群｜经理：** 收到","这回是你自己收到的"]
for token in required_script:
    check("golden_script_invariant:"+token,token in screenplay)
# Cross-skill interface contract: downstream handoffs remain represented in the baseline report.
baseline=read("tests/fixtures/shoudao_60s/baseline_v1_7_1_execution.md")
for token in ["结构 Beat Sheet","人物 Bible/弧光","场景蓝图","对白策略","总控","场景诊断与回归修订记录","接口验收"]:
    check("cross_skill_handoff_preserved:"+token,token in baseline)

result={"package":"AI 编剧知识库与开发系统 v1.8.0","sample":"《收到》60秒职场喜剧","test_type":"offline executable package/static/artifact regression; no live LLM runtime invocation","passed":sum(x["pass"] for x in checks),"total":len(checks),"failed":[x for x in checks if not x["pass"]],"checks":checks}
out=ROOT/"audits/V1.8.0_REGRESSION_RESULTS.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"passed":result["passed"],"total":result["total"],"failed":result["failed"],"report":out.relative_to(ROOT).as_posix()},ensure_ascii=False,indent=2))
sys.exit(0 if not result["failed"] else 1)

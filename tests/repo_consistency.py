#!/usr/bin/env python3
"""Offline repository consistency checks for AI Screenwriting System v1.8.0.

Validates manifest coverage, relative reference resolution, absence of machine
absolute paths, and agreed entry/version/license consistency. Does not invoke
an LLM or a Skill runtime.
"""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
IGNORED_PARTS = {".git", "__pycache__", ".pytest_cache"}
MANIFEST_EXCLUDES = {".gitignore", "manifest.txt"}
TEXT_SUFFIXES = {".md", ".txt", ".py", ".json", ".csv", ".yaml", ".yml", ".toml"}
REF_SUFFIXES = (".md", ".json", ".csv", ".py", ".txt", ".yaml", ".yml", ".toml")
PLACEHOLDER_RE = re.compile(
    r"(^|/)(NN_|Txx|TNN|T\d\d|[A-Za-z_]+_slug|[a-z_]+_name|action_name|entity_template|topic)"
)
ABSOLUTE_PATTERNS = [
    re.compile(r"(?<![A-Za-z])[A-Za-z]:\\"),
    re.compile("/" + "Users/"),
    re.compile("/" + "home/"),
    re.compile("file:" + "///"),
]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_RE = re.compile(r"`([^`\n]+)`")
FRONTMATTER_VERSION_RE = re.compile(r"(?ms)^---\s*\n(.*?)\n---")
DESCRIPTION_RE = re.compile(r"(?m)^description:\s*(.+)$")
VALUE_VERSION_RE = re.compile(r"(?m)^version:\s*([0-9.]+)\s*$")

checks = []


def check(name, condition, detail=""):
    checks.append({"check": name, "pass": bool(condition), "detail": detail})


def rel_files():
    files = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT).as_posix()
        parts = path.relative_to(ROOT).parts
        if any(part in IGNORED_PARTS for part in parts):
            continue
        if rel in MANIFEST_EXCLUDES or path.suffix == ".pyc":
            continue
        files.append(rel)
    return sorted(files)


def read(rel, encoding="utf-8"):
    return (ROOT / rel).read_text(encoding=encoding)


def frontmatter(text):
    m = FRONTMATTER_VERSION_RE.match(text)
    return m.group(1) if m else ""


def frontmatter_version(text):
    m = VALUE_VERSION_RE.search(frontmatter(text))
    return m.group(1) if m else None


def frontmatter_description(text):
    m = DESCRIPTION_RE.search(frontmatter(text))
    return m.group(1).strip() if m else ""


def is_fixture(rel):
    parts = rel.split("/")
    return len(parts) >= 2 and parts[0] == "tests" and parts[1] == "fixtures"


# 1. Manifest matches all publishable files and has no leftovers or duplicates.
manifest_path = ROOT / "manifest.txt"
manifest_entries = [
    line.strip()
    for line in manifest_path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]
actual = rel_files()
deleted_in_manifest = sorted(
    e for e in manifest_entries if not (ROOT / e).is_file()
)
missing_from_manifest = sorted(set(actual) - set(manifest_entries))
extra_in_manifest = sorted(set(manifest_entries) - set(actual))
duplicates = sorted({e for e in manifest_entries if manifest_entries.count(e) > 1})
check("manifest_no_deleted_leftovers", not deleted_in_manifest, "; ".join(deleted_in_manifest))
check("manifest_no_duplicates", not duplicates, "; ".join(duplicates))
check(
    "manifest_covers_publishable_files",
    not missing_from_manifest and not extra_in_manifest,
    "missing=" + "; ".join(missing_from_manifest[:20]) + " extra=" + "; ".join(extra_in_manifest[:20]),
)
check("manifest_sorted", manifest_entries == sorted(manifest_entries))

# 2. Markdown links and inline-code relative references resolve.
link_count = 0
ref_count = 0
link_issues = []
ref_issues = []
for rel in actual:
    if not rel.endswith(".md"):
        continue
    path = ROOT / rel
    text = read(rel)
    for match in LINK_RE.finditer(text):
        raw = match.group(1).strip().split()[0].strip("<>")
        if raw.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = raw.split("#")[0]
        if not target:
            continue
        link_count += 1
        if not (path.parent / target).exists():
            link_issues.append(f"{rel} -> {target}")
    if is_fixture(rel):
        continue
    masked = FENCE_RE.sub(lambda m: " " * len(m.group(0)), text)
    masked = LINK_RE.sub(lambda m: " " * len(m.group(0)), masked)
    bases = [path.parent]
    parts = rel.split("/")
    if not (parts[0] == "skills" and len(parts) >= 3):
        bases.append(ROOT)
    for match in INLINE_RE.finditer(masked):
        token = match.group(1).strip()
        if not token or any(ch.isspace() for ch in token):
            continue
        if token.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if any(ch in token for ch in "<>{}|"):
            continue
        target = token.split("#")[0]
        if not target:
            continue
        if not (target.startswith(("./", "../")) or target.endswith(REF_SUFFIXES)):
            continue
        if PLACEHOLDER_RE.search(target) or "..." in target:
            continue
        ref_count += 1
        resolved = False
        for base in bases:
            try:
                if any(ch in target for ch in "*?["):
                    if list(base.glob(target)):
                        resolved = True
                elif (base / target).exists():
                    resolved = True
            except (OSError, ValueError):
                pass
        if not resolved:
            ref_issues.append(f"{rel} -> {token}")
check("markdown_links_resolve", not link_issues, "; ".join(link_issues[:30]))
check("inline_path_refs_resolve", not ref_issues, "; ".join(ref_issues[:30]))

# 3. No machine-specific absolute paths in publishable text files.
absolute_issues = []
for rel in actual:
    path = ROOT / rel
    if path.suffix.lower() not in TEXT_SUFFIXES:
        continue
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    for pattern in ABSOLUTE_PATTERNS:
        for match in pattern.finditer(text):
            snippet = text[max(0, match.start() - 20):match.end() + 30].replace("\n", " ")
            absolute_issues.append(f"{rel}: {snippet.strip()}")
check("no_absolute_paths", not absolute_issues, "; ".join(absolute_issues[:20]))

# 4. License and removed-artifact consistency.
license_text = read("LICENSE") if (ROOT / "LICENSE").is_file() else ""
readme = read("README.md")
contributing = read("CONTRIBUTING.md")
check("license_mit_file", "MIT License" in license_text)
check(
    "license_consistent_docs",
    "MIT" in readme
    and "MIT" in contributing
    and "没有 `LICENSE` 文件" not in readme
    and "许可证尚未由维护者确认" not in readme
    and "没有确认的开源许可证" not in contributing,
)
removed = [
    "\u6a21\u5757\u603b\u89c8.md",
    "tests/run_v1_7_2_regression.py",
    "audits/V1.7.2_REGRESSION_RESULTS.json",
]
check(
    "removed_stale_artifacts_absent",
    all(not (ROOT / item).exists() for item in removed)
    and all(item not in manifest_entries for item in removed),
)

# 5. Entry metadata, routing claims, versions, and changelog consistency.
root_skill = read("SKILL.md")
orch_skill = read("skills/screenplay-development-orchestrator/SKILL.md")
root_index = read("MODULE_INDEX.md")
orch_index = read("skills/screenplay-development-orchestrator/MODULE_INDEX.md")
orch_readme = read("skills/screenplay-development-orchestrator/README.md")
changelog = read("CHANGELOG.md")
registry = read("skills/screenplay-development-orchestrator/templates/capability_registry_template.md")

expected_versions = {
    "SKILL.md": "1.8.0",
    "skills/screenplay-development-orchestrator/SKILL.md": "1.2.0",
    "skills/story-structure-design/SKILL.md": "2.0.0",
    "skills/character-relationship-design/SKILL.md": "1.1.0",
    "skills/dialogue-screenplay-expression/SKILL.md": "1.1.0",
    "skills/scene-generation-diagnosis/SKILL.md": "1.0.0",
}
for rel, expected in expected_versions.items():
    actual_version = frontmatter_version(read(rel))
    check(f"version_unchanged:{rel}", actual_version == expected, f"{actual_version} != {expected}")

specialists = ["故事结构设计", "人物与关系设计", "对白与剧本表达", "场景生成与诊断"]
root_desc = frontmatter_description(root_skill)
orch_desc = frontmatter_description(orch_skill)
check(
    "frontmatter_description_lists_specialists",
    all(name in root_desc for name in specialists) and all(name in orch_desc for name in specialists),
)

stale_phrases = [
    "当前已安装的专业子 Skill 是多电影案例库和",
    "结构、人物、对白和全稿审查暂由总控内置工作流执行",
    "当前真实集成的专业能力是多电影案例库和场景生成与诊断 Skill",
    "暂由总控内置工作流执行",
    "当前仅案例库与场景生成诊断为已安装子 Skill",
    "系统 v1.7.2",
]
entry_docs = {
    "SKILL.md": root_skill,
    "README.md": readme,
    "MODULE_INDEX.md": root_index,
    "skills/screenplay-development-orchestrator/SKILL.md": orch_skill,
    "skills/screenplay-development-orchestrator/README.md": orch_readme,
    "skills/screenplay-development-orchestrator/MODULE_INDEX.md": orch_index,
}
stale_hits = []
for rel, text in entry_docs.items():
    for phrase in stale_phrases:
        if phrase in text:
            stale_hits.append(f"{rel}: {phrase}")
check("entry_docs_no_stale_claims", not stale_hits, "; ".join(stale_hits))

check(
    "root_skill_version_log_moved",
    "版本变更统一记录在" in root_skill and not re.search(r"(?m)^### v\d", root_skill),
)
check("root_skill_authoritative_routing", "唯一权威路由表" in root_skill and "triage-only" in root_skill)
check("orchestrator_routing_contract", "唯一深度执行入口" in orch_skill and "triage-only" in orch_skill)
check("orchestrator_v1_2_0_entry_once", len(re.findall(r"(?m)^### v1\.2\.0", orch_skill)) == 1)
check("changelog_consistency_entry", "仓库一致性与路径修复" in changelog and "不升级 Skill 版本" in changelog)
check(
    "capability_registry_current",
    all(
        token in registry
        for token in [
            "| 多电影案例知识库 | 子Skill/知识库 | 1.8.0 |",
            "| 故事结构设计 | 子Skill | 2.0.0 |",
            "| 人物与关系设计 | 子Skill | 1.1.0 |",
            "| 对白与剧本表达 | 子Skill | 1.1.0 |",
            "| 场景生成与诊断 | 子Skill | 1.0.0 |",
            "| 剧本项目总控 | 内置工作流 | 1.2.0 |",
        ]
    )
    and "1.6.0" not in registry,
)

# 6. All JSON artifacts remain valid.
json_issues = []
for rel in actual:
    if not rel.endswith(".json"):
        continue
    try:
        json.loads(read(rel))
    except json.JSONDecodeError as exc:
        json_issues.append(f"{rel}: {exc}")
check("json_artifacts_valid", not json_issues, "; ".join(json_issues[:10]))

failed = [item for item in checks if not item["pass"]]
summary = {
    "status": "PASS" if not failed else "FAIL",
    "checks": len(checks),
    "passed": sum(1 for item in checks if item["pass"]),
    "markdown_links_checked": link_count,
    "inline_path_refs_checked": ref_count,
    "broken_markdown_links": len(link_issues),
    "unresolved_inline_path_refs": len(ref_issues),
    "absolute_path_occurrences": len(absolute_issues),
    "failed": failed,
}
print(json.dumps(summary, ensure_ascii=False, indent=2))
sys.exit(0 if not failed else 1)

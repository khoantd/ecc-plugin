#!/usr/bin/env python3
"""Validate ecc-custom plugin packaging invariants."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANONICAL_REPO = "https://github.com/khoantd/ecc-plugin"
CANONICAL_OWNER = "khoantd"
STALE_OWNER = "noahpetshop89-dev"

MANIFESTS = [
    ROOT / "plugin.json",
    ROOT / ".claude-plugin" / "plugin.json",
    ROOT / ".claude-plugin" / "marketplace.json",
    ROOT / ".cursor-plugin" / "plugin.json",
    ROOT / ".cursor-plugin" / "marketplace.json",
]

SCAFFOLD_PREFIXES = (
    ".cursor/",
    ".claude/",
    ".kiro/",
    ".agents/",
    ".agent/rules/",
    "tasks/",
)
SCAFFOLD_FILES = {"AGENTS.md", "GEMINI.md"}

DANGLING_RULE_STRINGS = (
    "security-reviewer",
    "tdd-guide",
    "common/coding-style.md",
    "common/security.md",
    "patterns.md",
    "See hooks for automatic detection",
    "â†",
)

KEBAB_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_SKILL_DESCRIPTION = 300
MISSING_SKILL_NAMES = (
    "contract-testing",
    "playwright-automation",
    "test-data-management",
    "ci-cd-integration",
    "k6-docs",
    "k6-browser-test",
    "k6-perf-test-website",
    "testing-in-production",
    "synthetic-monitoring",
    "observability-driven-testing",
    "ai-system-testing",
    "qa-metrics",
    "compliance-testing",
    "quality-postmortem",
    "test-environments",
    "technical-writing",
    "writing-design-docs",
    "recording-decisions",
    "writing-changelogs",
)


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def load_json(path: Path, errors: list[str]) -> dict | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(errors, f"{path.relative_to(ROOT)}: invalid JSON ({exc})")
        return None


def check_license(errors: list[str]) -> None:
    license_path = ROOT / "LICENSE"
    if not license_path.is_file():
        fail(errors, "LICENSE file is missing")
        return
    text = license_path.read_text(encoding="utf-8")
    if "MIT License" not in text:
        fail(errors, "LICENSE must be the MIT License")
    if "Affaan Mustafa" not in text:
        fail(errors, "LICENSE must retain upstream copyright for Affaan Mustafa")


def check_manifests(errors: list[str]) -> None:
    for path in MANIFESTS:
        rel = path.relative_to(ROOT)
        if not path.is_file():
            fail(errors, f"{rel}: missing")
            continue
        data = load_json(path, errors)
        if data is None:
            continue
        blob = json.dumps(data)
        if STALE_OWNER in blob:
            fail(errors, f"{rel}: still references {STALE_OWNER}")
        if path.name == "plugin.json":
            if data.get("name") != "ecc-custom":
                fail(errors, f"{rel}: name must stay ecc-custom")
            if data.get("license") != "MIT":
                fail(errors, f"{rel}: license must be MIT")
            repository = data.get("repository")
            if repository != CANONICAL_REPO:
                fail(errors, f"{rel}: repository must be {CANONICAL_REPO}")
            for field in ("displayName", "homepage", "version", "keywords"):
                if not data.get(field):
                    fail(errors, f"{rel}: missing {field}")
            if data.get("homepage") != CANONICAL_REPO:
                fail(errors, f"{rel}: homepage must be {CANONICAL_REPO}")
        if path.name == "marketplace.json":
            owner = data.get("owner") or {}
            if owner.get("name") != CANONICAL_OWNER:
                fail(errors, f"{rel}: owner.name must be {CANONICAL_OWNER}")
            plugins = data.get("plugins") or []
            if not plugins or not plugins[0].get("version"):
                fail(errors, f"{rel}: marketplace plugin entry must include version")


def check_readme(errors: list[str]) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if STALE_OWNER in readme:
        fail(errors, "README.md still references noahpetshop89-dev")
    if "github.com/khoantd/ecc-plugin" not in readme:
        fail(errors, "README.md must document the canonical khoantd/ecc-plugin URL")
    if "LICENSE" not in readme:
        fail(errors, "README.md must mention LICENSE")
    if "Installation for AI agents" not in readme:
        fail(errors, "README.md must include Installation for AI agents")


def parse_frontmatter(text: str) -> dict[str, str]:
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}
    data: dict[str, str] = {}
    key = None
    chunks: list[str] = []
    for raw in text[4:end].splitlines():
        if raw.startswith(" ") or raw.startswith("\t"):
            if key is not None:
                chunks.append(raw.strip())
            continue
        if key is not None:
            data[key] = " ".join(chunks).strip().strip("\"'")
        if ":" not in raw:
            key = None
            chunks = []
            continue
        key, value = raw.split(":", 1)
        key = key.strip()
        chunks = [value.strip().lstrip(">").strip()]
    if key is not None:
        data[key] = " ".join(chunks).strip().strip("\"'")
    return data


def check_rules(errors: list[str]) -> None:
    rules_dir = ROOT / "rules"
    agents = (rules_dir / "AGENTS.md").read_text(encoding="utf-8")
    combined = agents
    always_apply: list[str] = []
    mdc_files = sorted(rules_dir.glob("*.mdc"))
    if not mdc_files:
        fail(errors, "rules/ must ship .mdc files with description and alwaysApply")
    for path in mdc_files:
        text = path.read_text(encoding="utf-8")
        combined += "\n" + text
        meta = parse_frontmatter(text)
        rel = path.relative_to(ROOT)
        if "description" not in meta or not meta["description"]:
            fail(errors, f"{rel}: missing description")
        if "alwaysApply" not in meta:
            fail(errors, f"{rel}: missing alwaysApply")
        if meta.get("alwaysApply", "").lower() == "true":
            always_apply.append(path.name)
        if path.name != "ecc-operating-charter.mdc" and meta.get("alwaysApply", "").lower() == "true":
            fail(errors, f"{rel}: only ecc-operating-charter.mdc may be alwaysApply")
    if always_apply != ["ecc-operating-charter.mdc"]:
        fail(errors, "ecc-operating-charter.mdc must be the only always-apply rule")
    charter = (rules_dir / "ecc-operating-charter.mdc").read_text(encoding="utf-8")
    if "HOW-WE-WORK.md" in charter and "T3" not in charter:
        fail(errors, "charter must load HOW-WE-WORK.md only for T3, conflict, or onboarding")
    if len(agents.splitlines()) > 120:
        fail(errors, "rules/AGENTS.md should be a short index after the rule split")
    for needle in DANGLING_RULE_STRINGS:
        if needle in combined:
            fail(errors, f"rules still contain {needle!r}")
    if "\npaths:\n" in agents:
        fail(errors, "rules/AGENTS.md still contains stray YAML paths: blocks")
    if "ecc-qe" not in combined or "security-review" not in combined:
        fail(errors, "rules should point security response at ecc-qe / security-review")
    if "tdd-workflow" not in combined:
        fail(errors, "rules should point TDD support at tdd-workflow")
    for required in (
        "ecc-security.mdc",
        "ecc-coding-style.mdc",
        "ecc-testing.mdc",
        "ecc-typescript.mdc",
        "ecc-typescript-security.mdc",
        "ecc-sdlc-routing.mdc",
        "ecc-design-orchestration.mdc",
    ):
        if not (rules_dir / required).is_file():
            fail(errors, f"rules/{required} is missing")
    ts_rule = rules_dir / "ecc-typescript.mdc"
    if ts_rule.is_file() and "globs:" not in ts_rule.read_text(encoding="utf-8"):
        fail(errors, "rules/ecc-typescript.mdc must be glob-scoped")


def check_skills(errors: list[str]) -> None:
    skill_dirs = sorted(
        path for path in (ROOT / "skills").iterdir() if (path / "SKILL.md").is_file()
    )
    shipped = {path.name for path in skill_dirs}
    if len(skill_dirs) != 81:
        fail(errors, f"expected 81 SKILL.md files, found {len(skill_dirs)}")
    for path in skill_dirs:
        skill = path / "SKILL.md"
        text = skill.read_text(encoding="utf-8").replace("\r\n", "\n")
        meta = parse_frontmatter(text)
        name = meta.get("name", "")
        desc = meta.get("description", "")
        rel = skill.relative_to(ROOT)
        if name != path.name:
            fail(errors, f"{rel}: name {name!r} must match folder {path.name!r}")
        if not KEBAB_NAME.match(name):
            fail(errors, f"{rel}: name must be lowercase kebab-case")
        if not desc:
            fail(errors, f"{rel}: missing description")
        elif len(desc) > MAX_SKILL_DESCRIPTION:
            fail(errors, f"{rel}: description is {len(desc)} chars; cap at {MAX_SKILL_DESCRIPTION}")
        line_count = len(text.splitlines())
        if line_count > 500:
            fail(
                errors,
                f"{rel}: {line_count} lines; keep SKILL.md at or under 500 and put examples in references/",
            )
        scan_targets = [skill]
        if (path / "references").is_dir():
            scan_targets.extend((path / "references").rglob("*.md"))
        for target in scan_targets:
            body = target.read_text(encoding="utf-8")
            for missing in MISSING_SKILL_NAMES:
                if missing in body:
                    fail(
                        errors,
                        f"{target.relative_to(ROOT)} still points at missing skill {missing}",
                    )
                    break
    impeccable = ROOT / "skills" / "impeccable"
    for target in impeccable.rglob("*"):
        if not target.is_file():
            continue
        if target.suffix.lower() not in {".md", ".toml", ".txt", ".json", ".cmd"}:
            continue
        body = target.read_text(encoding="utf-8", errors="ignore")
        if ".agents/skills/impeccable" in body:
            fail(
                errors,
                f"{target.relative_to(ROOT)} still hardcodes .agents/skills/impeccable",
            )


def check_agents(errors: list[str]) -> None:
    for path in sorted((ROOT / "agents").glob("ecc-*.md")):
        meta = parse_frontmatter(path.read_text(encoding="utf-8"))
        rel = path.relative_to(ROOT)
        if "readonly" not in meta:
            fail(errors, f"{rel}: declare readonly in frontmatter")
        if "model" not in meta:
            fail(errors, f"{rel}: declare model in frontmatter")


def check_manuals(errors: list[str]) -> None:
    how = (ROOT / "HOW-WE-WORK.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    continuity = (ROOT / "skills" / "agent-continuity" / "SKILL.md").read_text(
        encoding="utf-8"
    )
    if "77" in how and "ECC skills" in how:
        fail(errors, "HOW-WE-WORK.md still uses the stale 77-skill count")
    if "80 SDLC skills" not in how:
        fail(errors, "HOW-WE-WORK.md must inventory 80 SDLC skills")
    if "80 SDLC skills" not in readme:
        fail(errors, "README.md must inventory 80 SDLC skills")
    if "ecc-operating-charter" not in readme:
        fail(errors, "README.md must mention the charter skill separately from the 80")
    if "Grok Build" not in continuity:
        fail(errors, "agent-continuity must mention Grok Build")
    if ".cursor/agents" in continuity:
        fail(errors, "agent-continuity still assumes class-ai-agent scaffolding")


def check_packaging(errors: list[str]) -> None:
    try:
        tracked = subprocess.check_output(
            ["git", "ls-files"],
            cwd=ROOT,
            text=True,
        ).splitlines()
    except (OSError, subprocess.CalledProcessError) as exc:
        fail(errors, f"git ls-files failed: {exc}")
        return
    leaked = [
        path
        for path in tracked
        if path in SCAFFOLD_FILES or path.startswith(SCAFFOLD_PREFIXES)
    ]
    if leaked:
        preview = ", ".join(leaked[:8])
        extra = "" if len(leaked) <= 8 else f" (+{len(leaked) - 8} more)"
        fail(
            errors,
            f"plugin git tree still tracks scaffolding: {preview}{extra}",
        )


def main() -> int:
    errors: list[str] = []
    check_license(errors)
    check_manifests(errors)
    check_readme(errors)
    check_rules(errors)
    check_skills(errors)
    check_agents(errors)
    check_manuals(errors)
    check_packaging(errors)
    if errors:
        print("validate-plugin: FAIL")
        for item in errors:
            print(f" - {item}")
        return 1
    print("validate-plugin: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

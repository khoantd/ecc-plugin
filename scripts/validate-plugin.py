#!/usr/bin/env python3
"""Validate ecc-custom plugin packaging invariants."""

from __future__ import annotations

import json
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
        if path.name == "marketplace.json":
            owner = data.get("owner") or {}
            if owner.get("name") != CANONICAL_OWNER:
                fail(errors, f"{rel}: owner.name must be {CANONICAL_OWNER}")


def check_readme(errors: list[str]) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if STALE_OWNER in readme:
        fail(errors, "README.md still references noahpetshop89-dev")
    if "github.com/khoantd/ecc-plugin" not in readme:
        fail(errors, "README.md must document the canonical khoantd/ecc-plugin URL")
    if "LICENSE" not in readme:
        fail(errors, "README.md must mention LICENSE")


def check_rules(errors: list[str]) -> None:
    rules = (ROOT / "rules" / "AGENTS.md").read_text(encoding="utf-8")
    for needle in DANGLING_RULE_STRINGS:
        if needle in rules:
            fail(errors, f"rules/AGENTS.md still contains {needle!r}")
    if "\npaths:\n" in rules:
        fail(errors, "rules/AGENTS.md still contains stray YAML paths: blocks")
    if "ecc-qe" not in rules or "security-review" not in rules:
        fail(errors, "rules/AGENTS.md should point security response at ecc-qe / security-review")
    if "tdd-workflow" not in rules:
        fail(errors, "rules/AGENTS.md should point TDD support at tdd-workflow")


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

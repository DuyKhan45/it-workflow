#!/usr/bin/env python3
"""Validate skill frontmatter, unique names, links, and pack files."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)

SKILL_ROOTS = [
    ROOT / "skills",
    ROOT / "stacks" / "java-spring" / "skills",
    ROOT / "stacks" / "react-ts" / "skills",
    ROOT / "stacks" / "nestjs" / "skills",
    ROOT / "stacks" / "nextjs" / "skills",
    ROOT / "packages" / "playwright" / "skills",
]

REQUIRED_FILES = [
    ROOT / "plugin.json",
    ROOT / ".cursor-plugin" / "plugin.json",
    ROOT / ".codex-plugin" / "plugin.json",
    ROOT / "templates" / "AGENTS.md",
    ROOT / "templates" / "project.json",
    ROOT / "templates" / "work" / "BUSINESS.md",
    ROOT / "templates" / "work" / "PLAN.md",
    ROOT / "templates" / "work" / "TODO.md",
    ROOT / "templates" / "work" / "REVIEW.md",
    ROOT / "templates" / "work" / "SHIP.md",
    ROOT / "schemas" / "project.schema.json",
    ROOT / "rules" / "workflow-gates.md",
    ROOT / "rules" / "coding-standards.md",
    ROOT / "mcp" / "servers.json",
    ROOT / "mcp.json",
    ROOT / "adapters" / "cursor" / "rules" / "workflow-gates.mdc",
    ROOT / "adapters" / "cursor" / "rules" / "coding-standards.mdc",
    ROOT / "adapters" / "copilot" / "copilot-instructions.md",
    ROOT / "adapters" / "codex" / "AGENTS.md",
]


class Validator:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.names: dict[str, Path] = {}

    def error(self, message: str) -> None:
        self.errors.append(message)

    def parse_frontmatter(self, text: str) -> dict[str, str]:
        match = FRONTMATTER_RE.match(text)
        if not match:
            return {}
        data: dict[str, str] = {}
        current_key = None
        folded: list[str] = []
        for raw in match.group(1).splitlines():
            if current_key and raw[:1] in {" ", "\t"}:
                folded.append(raw.strip())
                continue
            if current_key:
                data[current_key] = " ".join(folded).strip()
                current_key = None
                folded = []
            if ":" not in raw:
                continue
            key, value = raw.split(":", 1)
            key = key.strip()
            value = value.strip()
            if value in {">", "|", ">-", "|-"}:
                current_key = key
                folded = []
            else:
                data[key] = value.strip("\"'")
        if current_key:
            data[current_key] = " ".join(folded).strip()
        return data

    def check_skill(self, skill_md: Path) -> None:
        text = skill_md.read_text(encoding="utf-8")
        meta = self.parse_frontmatter(text)
        folder = skill_md.parent.name
        if not meta:
            self.error(f"{skill_md}: missing YAML frontmatter")
            return
        name = meta.get("name", "")
        description = meta.get("description", "")
        if name != folder:
            self.error(f"{skill_md}: name '{name}' must match directory '{folder}'")
        if not NAME_RE.match(name or ""):
            self.error(f"{skill_md}: invalid skill name '{name}'")
        if not description:
            self.error(f"{skill_md}: missing description")
        elif len(description) > 1024:
            self.error(f"{skill_md}: description exceeds 1024 characters")
        elif "Use when" not in description:
            self.error(f"{skill_md}: description must include 'Use when'")
        if name in self.names:
            self.error(f"duplicate skill name '{name}': {self.names[name]} and {skill_md}")
        else:
            self.names[name] = skill_md
        line_count = text.count("\n") + 1
        if line_count > 500:
            self.error(f"{skill_md}: {line_count} lines exceeds 500")
        extra_keys = set(meta) - {
            "name",
            "description",
            "license",
            "compatibility",
            "metadata",
            "allowed-tools",
        }
        if extra_keys:
            self.error(f"{skill_md}: unsupported frontmatter keys {sorted(extra_keys)}")
        self.check_links(skill_md, text)

    def check_links(self, path: Path, text: str) -> None:
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            resolved = (path.parent / clean).resolve()
            if not resolved.exists():
                self.error(f"{path}: broken link '{target}'")

    def check_json(self, path: Path) -> dict:
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            self.error(f"{path}: invalid JSON ({exc})")
            return {}

    def check_project_template(self) -> None:
        data = self.check_json(ROOT / "templates" / "project.json")
        schema = self.check_json(ROOT / "schemas" / "project.schema.json")
        required = schema.get("required", [])
        for key in required:
            if key not in data:
                self.error(f"templates/project.json: missing '{key}'")

    def check_plugin(self) -> None:
        plugin = self.check_json(ROOT / "plugin.json")
        if plugin.get("name") != "it-workflow":
            self.error("plugin.json: name must be it-workflow")
        if "$schema" not in plugin:
            self.error("plugin.json: missing $schema")
        cursor_plugin = self.check_json(ROOT / ".cursor-plugin" / "plugin.json")
        if cursor_plugin.get("name") != "it-workflow":
            self.error(".cursor-plugin/plugin.json: name must be it-workflow")

    def run(self) -> int:
        for path in REQUIRED_FILES:
            if not path.exists():
                self.error(f"missing required file: {path.relative_to(ROOT)}")

        for root in SKILL_ROOTS:
            if not root.exists():
                self.error(f"missing skill root: {root.relative_to(ROOT)}")
                continue
            skill_files = sorted(root.glob("*/SKILL.md"))
            if not skill_files:
                self.error(f"no skills found in {root.relative_to(ROOT)}")
            for skill_md in skill_files:
                self.check_skill(skill_md)

        for md in ROOT.rglob("*.md"):
            if "adapters" in md.parts:
                continue
            self.check_links(md, md.read_text(encoding="utf-8"))

        self.check_project_template()
        self.check_plugin()
        self.check_json(ROOT / "mcp.json")
        self.check_json(ROOT / "mcp" / "servers.json")

        if self.errors:
            print("validate.py failed:")
            for item in self.errors:
                print(f"- {item}")
            return 1
        print(f"validate.py passed ({len(self.names)} skills)")
        return 0


if __name__ == "__main__":
    sys.exit(Validator().run())

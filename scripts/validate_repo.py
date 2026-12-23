#!/usr/bin/env python3
"""Validate plugin manifests, skill/command frontmatter, README table, and docs."""

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = [
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
    ".agents/plugins/marketplace.json",
]
COMMAND_NAMES = sorted(p.stem for p in (ROOT / "commands").glob("*.md"))
UNPREFIXED_COMMAND = re.compile(
    r"(?<![\w:/])/(?:" + "|".join(re.escape(n) for n in COMMAND_NAMES) + r")\b"
)
errors = []


def fail(message):
    errors.append(message)


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---(?:\n|\Z)", text, re.DOTALL)
    if not match:
        fail(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return None, text
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        fail(f"{path.relative_to(ROOT)}: invalid YAML frontmatter ({exc})")
        return None, text
    if not isinstance(data, dict):
        fail(f"{path.relative_to(ROOT)}: frontmatter must be a YAML mapping")
        return None, text
    return data, text


# Manifests: valid JSON, matching versions.
versions = {}
for name in MANIFESTS:
    path = ROOT / name
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"{name}: invalid JSON ({exc})")
        continue
    version = data.get("version") or data.get("metadata", {}).get("version")
    if version is not None:
        versions[name] = version

if len(set(versions.values())) > 1:
    fail(f"manifest versions disagree: {versions}")

# Skills: strict YAML, name matches folder, description within limit.
skills = {}
for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
    data, text = frontmatter(path)
    if data is None:
        continue
    name = data.get("name")
    description = data.get("description")
    folder = path.parent.name
    if name != folder:
        fail(f"{path.relative_to(ROOT)}: name {name!r} must match folder {folder!r}")
    if not isinstance(description, str) or not description.strip():
        fail(f"{path.relative_to(ROOT)}: missing non-empty description")
        continue
    if len(description) > 1024:
        fail(f"{path.relative_to(ROOT)}: description is {len(description)} chars (max 1024)")
    if "This skill implements a proven product management framework" in text:
        fail(f"{path.relative_to(ROOT)}: generic boilerplate paragraph must not return")
    if re.search(r"\.\.\.\s*$", text, re.MULTILINE):
        fail(f"{path.relative_to(ROOT)}: contains a truncated line ending in '...'")
    skills[folder] = description

if not skills:
    fail("no skills/*/SKILL.md files found")

# Commands: strict YAML, description and argument-hint present.
for path in sorted((ROOT / "commands").glob("*.md")):
    data, _ = frontmatter(path)
    if data is None:
        continue
    for key in ("description", "argument-hint"):
        value = data.get(key)
        if not isinstance(value, str) or not value.strip():
            fail(f"{path.relative_to(ROOT)}: missing non-empty {key}")

# README skill table must list every skill with its exact frontmatter description.
readme = (ROOT / "README.md").read_text(encoding="utf-8")
rows = {
    match.group(1): match.group(2)
    for match in re.finditer(
        r"^\| \[([a-z0-9-]+)\]\(skills/\1/\) \| (.*) \|$", readme, re.MULTILINE
    )
}
for name, description in sorted(skills.items()):
    if name not in rows:
        fail(f"README.md: missing skill table row for {name}")
    elif rows[name].strip() != description.strip():
        fail(f"README.md: description for {name} does not match its frontmatter")
for name in sorted(set(rows) - set(skills)):
    fail(f"README.md: skill table lists unknown skill {name}")

# Commands docs must mention every command with the /pmprompt: namespace.
docs = (ROOT / "docs/commands.md").read_text(encoding="utf-8")
for name in COMMAND_NAMES:
    if f"`/pmprompt:{name}`" not in docs:
        fail(f"docs/commands.md: missing namespaced row for /pmprompt:{name}")

# No unprefixed command references in commands or command docs.
for path in sorted((ROOT / "commands").glob("*.md")) + [ROOT / "docs/commands.md"]:
    for match in UNPREFIXED_COMMAND.finditer(path.read_text(encoding="utf-8")):
        line = path.read_text(encoding="utf-8")[: match.start()].count("\n") + 1
        fail(f"{path.relative_to(ROOT)}:{line}: use /pmprompt:{match.group(0)[1:]}")

if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)

print(
    f"OK: {len(MANIFESTS)} manifests, {len(skills)} skills, "
    f"{len(COMMAND_NAMES)} commands, README table, and docs validated"
)

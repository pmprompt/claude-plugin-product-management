#!/usr/bin/env python3
"""Validate plugin manifests, skills, commands, README table, docs, and links."""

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
SKILL_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DESCRIPTION_BUDGET = 400  # Repo budget; Anthropic limit is 1024.
REQUIRED_SKILL_SECTIONS = [
    "When to Use",
    "When Not to Use",
    "Process",
    "Output Format",
    "Guardrails",
    "Checklist",
]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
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


def headings_outside_code(text):
    headings = []
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and line.startswith("## "):
            headings.append(line[3:].strip())
    return headings


def check_links(path):
    text = path.read_text(encoding="utf-8")
    for match in LINK.finditer(text):
        target = match.group(1).strip().split()[0].strip("<>")
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            fail(f"{path.relative_to(ROOT)}: broken relative link {target!r}")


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

# Skills: Anthropic frontmatter rules, progressive disclosure, structure, links.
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
    if not isinstance(name, str) or not SKILL_NAME.fullmatch(name) or len(name) > 64:
        fail(f"{path.relative_to(ROOT)}: name must be lowercase letters/numbers/hyphens, max 64 chars")
    if isinstance(name, str) and any(word in name for word in ("anthropic", "claude")):
        fail(f"{path.relative_to(ROOT)}: name must not contain reserved words")
    if not isinstance(description, str) or not description.strip():
        fail(f"{path.relative_to(ROOT)}: missing non-empty description")
        continue
    if len(description) > 1024:
        fail(f"{path.relative_to(ROOT)}: description is {len(description)} chars (max 1024)")
    if len(description) > DESCRIPTION_BUDGET:
        fail(f"{path.relative_to(ROOT)}: description is {len(description)} chars (repo budget {DESCRIPTION_BUDGET})")
    if re.search(r"<[^>]+>", description):
        fail(f"{path.relative_to(ROOT)}: description must not contain XML tags")
    if re.search(r"\b(I|we|our|us|you|your|yours)\b", description, re.IGNORECASE):
        fail(f"{path.relative_to(ROOT)}: description must be in third person")
    if not re.search(r"\bUse (when|for|after|before|to)\b", description):
        fail(f"{path.relative_to(ROOT)}: description must say what the skill does and when to use it")
    if "This skill implements a proven product management framework" in text:
        fail(f"{path.relative_to(ROOT)}: generic boilerplate paragraph must not return")
    if re.search(r"\.\.\.\s*$", text, re.MULTILINE):
        fail(f"{path.relative_to(ROOT)}: contains a truncated line ending in '...'")
    if "/pmprompt:" in text:
        fail(f"{path.relative_to(ROOT)}: skills must reference skill names, not /pmprompt: commands")
    if len(text.splitlines()) > 500:
        fail(f"{path.relative_to(ROOT)}: SKILL.md is over the 500-line Anthropic guideline")
    present = set(headings_outside_code(text))
    for required in REQUIRED_SKILL_SECTIONS:
        if required not in present:
            fail(f"{path.relative_to(ROOT)}: missing required section '## {required}'")
    skills[folder] = description
    check_links(path)

if not skills:
    fail("no skills/*/SKILL.md files found")

# Reference files: links resolve, and long files include a table of contents.
for path in sorted((ROOT / "skills").glob("*/references/*.md")):
    check_links(path)
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) > 100 and "## Contents" not in "\n".join(lines[:20]):
        fail(f"{path.relative_to(ROOT)}: reference file over 100 lines needs a '## Contents' TOC")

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

# Relative links across docs resolve.
for path in [
    ROOT / "README.md",
    ROOT / "CONTRIBUTING.md",
    ROOT / "AGENTS.md",
    ROOT / ".claude/CLAUDE.md",
    *sorted((ROOT / "docs").glob("*.md")),
]:
    check_links(path)

if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)

print(
    f"OK: {len(MANIFESTS)} manifests, {len(skills)} skills, "
    f"{len(COMMAND_NAMES)} commands, README table, docs, and links validated"
)

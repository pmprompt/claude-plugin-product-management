#!/usr/bin/env python3
"""Build release packages and starter packs for Claude, ChatGPT, Codex, and skills.sh."""

import argparse
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))["version"]
FIXED_TIME = (2026, 1, 1, 0, 0, 0)
IGNORE_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini", "__pycache__", ".gitkeep"}
IGNORE_SUFFIXES = {".pyc", ".pyo"}

CLAUDE_PLUGIN_FILES = [
    ".claude-plugin/",
    "agents/",
    "commands/",
    "docs/",
    "skills/",
    ".mcp.json",
    "CONNECTORS.md",
    "LICENSE",
    "NOTICE",
    "PRIVACY.md",
    "README.md",
]

OPENAI_PLUGIN_FILES = [
    "plugin.json",
    ".codex-plugin/",
    "docs/",
    "skills/",
    "assets/",
    "CONNECTORS.md",
    "LICENSE",
    "NOTICE",
    "PRIVACY.md",
    "README.md",
]


def iter_files(path):
    if path.is_file():
        yield path
        return
    for child in sorted(path.rglob("*")):
        if child.is_file() and child.name not in IGNORE_NAMES and child.suffix not in IGNORE_SUFFIXES:
            yield child


def add_file(zf, source, arcname):
    info = zipfile.ZipInfo(str(arcname), date_time=FIXED_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, source.read_bytes())


def add_tree(zf, source, prefix=""):
    if source.is_file():
        add_file(zf, source, f"{prefix}{source.relative_to(ROOT).as_posix()}")
        return
    for path in iter_files(source):
        arcname = path.relative_to(ROOT).as_posix()
        add_file(zf, path, f"{prefix}{arcname}")


def build_tree_zip(dest, entries):
    with zipfile.ZipFile(dest, "w") as zf:
        for entry in entries:
            source = ROOT / entry
            if not source.exists():
                raise SystemExit(f"Missing package input: {entry}")
            add_tree(zf, source)
    return dest


def build_skill_zips(zips_dir):
    zips_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for skill_dir in sorted((ROOT / "skills").iterdir()):
        if not (skill_dir / "SKILL.md").exists():
            continue
        dest = zips_dir / f"{skill_dir.name}-v{VERSION}.zip"
        with zipfile.ZipFile(dest, "w") as zf:
            for path in iter_files(skill_dir):
                add_file(zf, path, path.relative_to(skill_dir).as_posix())
        paths.append(dest)
    return paths


def build_claude_skills_pack(dest, skill_zips):
    readme = (
        "# PM Prompt skills for Claude\n\n"
        f"Version {VERSION}\n\n"
        "Upload each skill ZIP in this folder under **Settings -> Capabilities -> Skills** "
        "in Claude, or unzip a skill into `.claude/skills/` for Claude Code.\n\n"
        "Each ZIP contains one skill (`SKILL.md` plus `references/`). For the full plugin with "
        "commands, agents, and optional MCP connectors, install the PM Prompt plugin from the "
        "Claude plugin directory or marketplace.\n\n"
        "Skills work standalone. Connectors are optional; see `CONNECTORS.md` in this pack.\n"
    )
    with zipfile.ZipFile(dest, "w") as zf:
        info = zipfile.ZipInfo("INSTALL.md", date_time=FIXED_TIME)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        zf.writestr(info, readme.encode("utf-8"))
        connectors = ROOT / "CONNECTORS.md"
        if connectors.exists():
            add_file(zf, connectors, "CONNECTORS.md")
        for path in skill_zips:
            add_file(zf, path, f"skills/{path.name}")
    return dest


def build_codex_skills_pack(dest):
    agents_md = (
        "# PM Prompt skills\n\n"
        f"Installed skills are in `.agents/skills/` (version {VERSION}).\n\n"
        "Ask for a skill by name, for example:\n\n"
        "- \"Use `review-spec` on this ticket and prototype.\"\n"
        "- \"Use `prd-writer` to draft a PRD from these notes.\"\n"
        "- \"Use `pm-navigator` to route what I should do next.\"\n\n"
        "For the multi-step core workflow, ask for the `feature-kickoff` workflow: "
        "discover, shape, PRD, review, launch. Skills work without connectors; "
        "connected tools are optional.\n"
    )
    with zipfile.ZipFile(dest, "w") as zf:
        for skill_dir in sorted((ROOT / "skills").iterdir()):
            if not (skill_dir / "SKILL.md").exists():
                continue
            for path in iter_files(skill_dir):
                arcname = ".agents/skills/" + path.relative_to(ROOT / "skills").as_posix()
                add_file(zf, path, arcname)
        info = zipfile.ZipInfo("AGENTS.md", date_time=FIXED_TIME)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        zf.writestr(info, agents_md.encode("utf-8"))
        connectors = ROOT / "CONNECTORS.md"
        if connectors.exists():
            add_file(zf, connectors, "CONNECTORS.md")
    return dest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=str(ROOT / "dist"))
    args = parser.parse_args()
    out = Path(args.output_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)

    built = []
    built.append(build_tree_zip(out / f"pmprompt-claude-plugin-v{VERSION}.zip", CLAUDE_PLUGIN_FILES))
    built.append(build_tree_zip(out / f"pmprompt-chatgpt-codex-v{VERSION}.zip", OPENAI_PLUGIN_FILES))
    skill_zips = build_skill_zips(out / "skill-zips")
    built.append(build_claude_skills_pack(out / f"pmprompt-claude-skills-v{VERSION}.zip", skill_zips))
    built.append(build_codex_skills_pack(out / f"pmprompt-codex-skills-v{VERSION}.zip"))

    for path in built:
        print(f"built {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path} ({path.stat().st_size} bytes)")
    print(f"built {len(skill_zips)} individual skill zips in {out.name}/skill-zips")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Release helpers for reading, validating, and extracting release notes."""

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = [
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
]


def manifest_version():
    data = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    version = data.get("version")
    if not isinstance(version, str) or not version:
        raise SystemExit("plugin.json has no version")
    return version


def validate(tag, notes_file=None):
    match = re.fullmatch(r"v(\d+\.\d+\.\d+)", tag)
    if not match:
        raise SystemExit(f"Expected a semantic version tag like v1.2.3, got {tag!r}")
    version = match.group(1)

    for name in MANIFESTS:
        data = json.loads((ROOT / name).read_text(encoding="utf-8"))
        actual = data.get("version") or data.get("metadata", {}).get("version")
        if actual != version:
            raise SystemExit(f"{name} has version {actual!r}; expected {version!r}")

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    section = re.search(
        rf"(?ms)^## \[{re.escape(version)}\](?:[^\n]*)\n(.*?)(?=^## \[|\Z)",
        changelog,
    )
    if not section:
        raise SystemExit(f"CHANGELOG.md has no section for [{version}]")
    notes = section.group(1).strip()
    if not notes:
        raise SystemExit(f"CHANGELOG.md section for [{version}] is empty")

    if notes_file:
        Path(notes_file).write_text(notes + "\n", encoding="utf-8")
    print(f"Validated {tag}: manifests match and CHANGELOG.md has notes")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("version", help="Print the plugin manifest version")
    v = sub.add_parser("validate", help="Validate a tag against manifests and changelog")
    v.add_argument("--tag", required=True, help="Tag such as v0.7.0")
    v.add_argument("--notes-file", help="Write extracted release notes to this file")
    args = parser.parse_args()

    if args.command == "version":
        print(manifest_version())
    elif args.command == "validate":
        validate(args.tag, args.notes_file)
    else:
        parser.print_help()
        sys.exit(2)


if __name__ == "__main__":
    main()

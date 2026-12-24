# AGENTS.md

Standards for agents (and humans) working in this repository.

## Non-negotiables

- **No secrets**: never commit tokens, cookies, API keys, credentials, or private URLs.
- **No internal ops**: this repo must remain clean for public distribution.
- **Small PRs**: changes should be easy to review.
- **Truthful content**: no fabricated metrics/testimonials.

## What good looks like

- Skills are practical for professional PM workflows.
- Outputs are structured and shareable.
- The README stays accurate and concise.
- Skills follow [docs/skill-authoring.md](docs/skill-authoring.md) and Anthropic's Skill authoring best practices.
- Skill handoffs and overlaps are clear in [docs/skill-map.md](docs/skill-map.md).

## Workflow

1. Make changes in a branch.
2. Validate manifests, agent/skill/command frontmatter, connectors, output contracts, README skill table, and docs:
   - `python3 scripts/validate_repo.py` (requires `pyyaml`)
3. Check eval coverage:
   - `python3 evals/product-management/check_cases.py`
4. Check the plugin manifest and build release packages:
   - `claude plugin validate --strict .`
   - `python3 scripts/package.py --output-dir dist`
5. Update `CHANGELOG.md` for user-facing changes.

## Directories and key files

- `.claude-plugin/` — Claude plugin and marketplace metadata
- `.codex-plugin/` — Codex plugin manifest
- `.agents/plugins/` — Codex marketplace metadata
- `plugin.json` — portable Agent Plugins manifest (ChatGPT/Codex)
- `.mcp.json` / `CONNECTORS.md` — optional connector configuration and tool-agnostic connector guidance
- `skills/` — skill folders with `SKILL.md`, `references/template.md`, and `references/example.md`
- `commands/` — workflow commands chaining skills
- `agents/` — specialist agents (for example `red-team`)
- `docs/` — authoring, commands, skill map, landscape, publishing, and eval results
- `evals/` — eval cases, rubric, routing evals, and coverage checks
- `scripts/` — validation, release, and packaging scripts

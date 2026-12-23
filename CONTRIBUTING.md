# Contributing

Thanks for helping improve the **pmprompt** Claude plugin.

## What this repo is

This is a public plugin that packages product management skills (workflows) for Claude (Claude Code + Cowork).

## Ground rules

- **No secrets**: never commit tokens, cookies, API keys, IDs, or private URLs.
- **No internal ops**: keep anything specific to Andy/pmprompt operations out of this repo.
- **Keep skills generic**: write skills so they work for professional PMs across industries.
- **Be honest**: don’t invent metrics, testimonials, or results.

## How to add or modify a skill

Read [docs/skill-authoring.md](docs/skill-authoring.md) first. In short:

1. Skills live in `skills/<skill-name>/SKILL.md`; optional long background, templates, and examples live in `skills/<skill-name>/references/`.
2. Each `SKILL.md` must include YAML frontmatter with:
   - `name:` (kebab-case, matching the folder, max 64 chars)
   - `description:` (third person; what the skill does and when to use it; max 400 chars in this repo)
3. Include the required sections: `When to Use`, `When Not to Use`, `Process`, `Output Format`, `Guardrails`, and `Checklist`.
4. Keep instructions:
   - specific and concise; assume the model already knows the framework
   - tool-agnostic and harness-neutral where possible (refer to other skills by name, not `/pmprompt:` commands)
   - written for professional PM workflows
   - free of invented metrics, quotes, or customer proof
5. Keep `SKILL.md` under 500 lines and move detailed material to one-level-deep `references/` files.

## How to add or modify a workflow command

1. Commands live in `commands/<command-name>.md`
2. Each command needs YAML frontmatter with `description:` and `argument-hint:`
3. Commands orchestrate skills; keep the execution instructions in the skill
4. Reference commands with the `/pmprompt:` namespace in docs and next steps
5. Update `docs/commands.md` with the command's purpose and skills used

## Testing locally (Claude Code)

```bash
git clone https://github.com/pmprompt/claude-plugin-product-management.git
cd claude-plugin-product-management
claude --plugin-dir .
```

Then run a skill like:

- `/pmprompt:prd-writer`

Before opening a PR, run the repository checks:

```bash
pip install pyyaml
python3 scripts/validate_repo.py
python3 evals/product-management/check_cases.py
claude plugin validate --strict .
```

## Releasing

1. Bump the version in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `.codex-plugin/plugin.json`.
2. Move the changelog entries from `[Unreleased]` into a `## [X.Y.Z] - YYYY-MM-DD` section.
3. Merge to `main`. The Auto Release workflow creates the `vX.Y.Z` tag and GitHub Release once for that version.
4. Optionally validate locally first: `python3 scripts/release.py validate --tag vX.Y.Z`.

## Submitting changes

- Open a PR with:
  - what changed
  - why
  - how you tested
- Keep PRs small and focused.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

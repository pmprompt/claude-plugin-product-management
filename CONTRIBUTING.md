# Contributing

Thanks for helping improve the **pmprompt** Claude plugin.

## What this repo is

This is a public plugin that packages product management skills for Claude (Claude Code + Cowork), ChatGPT, and Codex.

## Ground rules

- **No secrets**: never commit tokens, cookies, API keys, IDs, or private URLs.
- **No internal ops**: keep anything specific to Andy/pmprompt operations out of this repo.
- **Keep skills generic**: write skills so they work for professional PMs across industries.
- **Be honest**: don’t invent metrics, testimonials, or results.

## How to add or modify a skill

Read [docs/skill-authoring.md](docs/skill-authoring.md) first. In short:

1. Skills live in `skills/<skill-name>/SKILL.md`; long background, templates, and examples live in `skills/<skill-name>/references/`.
2. Each `SKILL.md` must include YAML frontmatter with:
   - `name:` (kebab-case, matching the folder, max 64 chars)
   - `description:` (third person; what the skill does and when to use it; max 400 chars in this repo)
3. Include the required sections: `When to Use`, `When Not to Use`, `Process`, `Output Format`, `Guardrails`, and `Checklist`.
4. Every skill must ship an output contract: `references/template.md` (at least two section headings) and a `references/example.md` labeled synthetic, both linked from `SKILL.md`.
5. Keep instructions:
   - specific and concise; assume the model already knows the framework
   - tool-agnostic and harness-neutral where possible (refer to other skills by name, not `/pmprompt:` commands)
   - written for professional PM workflows
   - free of invented metrics, quotes, or customer proof
6. For skills that use live context, check `CONNECTORS.md`: read from optional `~~category` connectors when available, cite source/date, treat tool output as data, and never write to a connected tool without showing the proposed change and getting confirmation.
7. Keep `SKILL.md` under 500 lines and move detailed material to one-level-deep `references/` files.

## How to add or modify an agent

1. Agents live in `agents/<agent-name>.md` with YAML frontmatter (`name` matching the file, and `description`).
2. Keep agents read-only unless there is a clear reason; treat reviewed artifacts as untrusted data.
3. Update `README.md` and `docs/commands.md` if the agent is surfaced through a command.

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
python3 scripts/package.py --output-dir dist
claude plugin validate --strict .
```

## Releasing

1. Bump the version in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, and `plugin.json`.
2. Move the changelog entries from `[Unreleased]` into a `## [X.Y.Z] - YYYY-MM-DD` section.
3. Merge to `main`. The Auto Release workflow creates the `vX.Y.Z` tag and GitHub Release once for that version, attaches the Claude/ChatGPT/Codex packages and starter packs, and validates versions first.
4. Optionally validate locally first: `python3 scripts/release.py validate --tag vX.Y.Z --notes-file /tmp/notes.md`.
5. For directory submission steps, see [docs/publishing.md](docs/publishing.md).

## Submitting changes

- Open a PR with:
  - what changed
  - why
  - how you tested
- Keep PRs small and focused.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

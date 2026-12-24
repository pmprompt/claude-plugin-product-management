# CLAUDE.md

This repository is a **Claude plugin** that packages product management skills.

## Goals

- Keep everything **public-safe** (no secrets, tokens, private playbooks).
- Keep skills useful for **professional PMs** (Fortune 500 → growth-stage), not indie-hacker-only advice.
- Prefer **clear, structured outputs** over generic brainstorming.

## Repo structure

- `.claude-plugin/` — Claude plugin and marketplace metadata
- `.codex-plugin/` — Codex plugin manifest
- `.agents/plugins/` — Codex marketplace metadata
- `plugin.json` — portable Agent Plugins manifest (ChatGPT/Codex)
- `.mcp.json` and `CONNECTORS.md` — optional remote MCP servers and tool-agnostic connector guidance
- `skills/` — skill folders containing `SKILL.md` plus output-contract `references/template.md` and `references/example.md`
- `commands/` — workflow command prompts chaining skills
- `agents/` — specialist agents (e.g. `red-team`)
- `docs/` — contributor, commands, skill map, landscape, publishing, and eval documentation
- `evals/` — eval cases, rubric, routing evals, and coverage checks
- `scripts/` — repository validation, release, and packaging scripts

## Style guidelines for skills

- Follow [docs/skill-authoring.md](../docs/skill-authoring.md) and Anthropic's Skill authoring best practices: concise third-person descriptions, progressive disclosure into `references/`, required sections, and a verification checklist.
- Keep skill files harness-neutral (reference skills by name, not `/pmprompt:` commands).
- Use simple language.
- Bias toward templates that produce **defensible artifacts**:
  - decision memos
  - PRDs
  - tradeoffs / risks
  - success metrics
  - edge cases / acceptance criteria
- Don’t claim fabricated numbers or fake customer proof.

## Safety

Do not add:
- internal IDs
- auth cookies
- API keys
- private operational workflows

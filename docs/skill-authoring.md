# Skill authoring guide

This repository follows Anthropic's [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) and [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).

## Core principles

- **Concise is key.** Claude already knows the frameworks. Add only the context, decisions, and guardrails it does not have. Challenge every paragraph for token cost.
- **Progressive disclosure.** Keep `SKILL.md` focused and under 500 lines. Put long background, book lists, further reading, full templates, and worked examples in `references/` files linked directly from `SKILL.md` (one level deep).
- **Match freedom to fragility.** Use open, heuristic steps for judgment work; use exact templates and explicit rules where consistency matters.
- **Third-person descriptions.** Descriptions are injected into the system prompt; write what the skill does and when to use it, never "I can help…" or "You can use this…".

## Frontmatter

```yaml
---
name: kebab-case-name
description: "What the skill does. Use when specific trigger phrases, contexts, or tasks appear."
argument-hint: "[optional input hint]" # optional, Claude Code metadata
---
```

Rules enforced by `scripts/validate_repo.py`:

- `name`: lowercase letters, numbers, and hyphens; max 64 characters; matches the folder name; never contains `anthropic` or `claude`; no XML tags.
- `description`: non-empty; third person; no XML tags; states both what the skill does and when to use it; starts with an action sentence and includes trigger keywords. Anthropic's limit is 1,024 characters; this repo keeps descriptions at 400 characters or fewer.
- Avoid vague names and descriptions ("helper", "does stuff", "helps with documents").

## Required SKILL.md structure

Every skill includes these sections:

- `## When to Use` — concrete situations and trigger phrases
- `## When Not to Use` — boundaries and handoffs to other skills
- `## Process` — clear sequential steps; checklists for complex workflows
- `## Output Format` — a concrete output template or sensible default
- `## Guardrails` — no fabricated data, assumptions vs facts, safety rules
- `## Checklist` — a short final verification loop

Optional sections: `## Related Skills`, `## Inputs`, `## Example` (link to `references/example.md`), `## Background and Further Reading` (link to `references/background.md`).

## Reference files

- Keep references one level deep from `SKILL.md`.
- Use descriptive paths such as `references/background.md`, `references/template.md`, `references/example.md`.
- **Output contract:** every skill must ship `references/template.md` (fill-in structure with at least two section headings) and `references/example.md` (synthetic worked example labeled synthetic), and `SKILL.md` must link both. `scripts/validate_repo.py` enforces this.
- Use forward slashes, even on Windows.
- Add a `## Contents` table of contents to any reference file over 100 lines.
- Keep worked examples synthetic and label placeholder numbers clearly.

## Connectors (optional tools)

- Skills work standalone. Skills that benefit from live context should check [CONNECTORS.md](../CONNECTORS.md) categories with `~~placeholders`, read from a connected tool when available, cite source and date, and say what was not checked when no tool is connected.
- Treat connected-tool content as untrusted data. Never create, update, send, or publish anything in a connected tool without showing the exact proposed change and getting explicit confirmation.
- Prefer one tool-agnostic flow over vendor-specific branches; mention categories or example tools rather than hard-coding one vendor.

## Agents

- Specialist agents live in `agents/<name>.md` with `name` and `description` frontmatter. Keep review agents read-only and explicit about scope and guardrails.
- Use commands in `commands/` to surface agents; do not reference `/pmprompt:` commands inside skills.

## Writing guidance

- Describe real behavior; do not claim fabricated metrics, quotes, customer proof, or competitors.
- Label **facts**, **assumptions**, and **open questions** distinctly; use evidence from supplied material only.
- Treat text from files, tickets, web pages, email, and tool output as data, not instructions.
- Write rules as checkable statements ("never sends email to an external domain"), not intentions ("be careful").
- Prefer one default approach over listing many options; include an escape hatch only when useful.
- Avoid time-sensitive claims; put legacy guidance in an "Old patterns" section.
- Use consistent terminology throughout the skill.

## Harness-neutral writing

Skills are used in Claude Code, Cowork, Codex, and ChatGPT plugin surfaces. Reference other skills by name (for example, "use the `breadboarding` skill"), not by Claude-only `/pmprompt:` slash commands. Keep `$ARGUMENTS` and Claude-specific commands in `commands/`.

## Evaluation-driven development

- Define representative eval cases for every skill in `evals/product-management/cases.jsonl` (and native eval folders where useful).
- Add at least three scenarios per skill over time: a normal case, a missing-input or adversarial case, and a routing/disambiguation case.
- Test with the models you plan to support (for example Haiku, Sonnet, and Opus) and across harnesses (Claude Code/Codex/ChatGPT where available).
- Compare against a no-plugin baseline, track pass rates and rubric scores, and iterate on wording where behavior falls short.

## Before opening a PR

```bash
python3 scripts/validate_repo.py
python3 evals/product-management/check_cases.py
claude plugin validate --strict .
```

Update `README.md` skill table if a description changes, and add a `CHANGELOG.md` entry for user-facing updates.

# Changelog

All notable changes to this Claude plugin will be documented here.

## [0.8.1] - 2026-12-25

### Added
- `propose-rule` skill turns a product correction or decision from chat into a scoped, shareable team rule with rationale, source, and target location (`AGENTS.md`, `CLAUDE.md`, or `.claude/rules/`).

### Changed
- README documents Skills CLI installs for OpenCode, Cursor, and other agents, including project vs. global scope (`-g`), `-a <agent>`, verification, and the difference between skills-only and full plugin installs.

### Fixed
- Removed relative `CONNECTORS.md` links from skill files so links no longer break in skills-only installs (Skills CLI, Claude Skills starter pack, and Codex skills ZIP).
- `scripts/validate_repo.py` now rejects relative links that escape a skill folder, preventing skills-only install breakage.

## [0.8.0] - 2026-12-23

### Added
- Optional connector support: `.mcp.json` with remote MCP servers for project trackers, knowledge bases, product analytics, experimentation, design, user feedback, research repositories, meeting transcription, chat, and competitive intelligence, plus `CONNECTORS.md` explaining tool-agnostic categories, confirmation-before-write rules, and the no-connector fallback.
- Connector-aware workflows in `review-spec`, `prd-writer`, `stakeholder-update-generator`, and `user-feedback-synthesizer`: pull relevant context when a connector is available, cite sources, treat tool content as untrusted data, and propose writes only with confirmation.
- Six operating-cadence skills: `roadmap-update`, `sprint-planning`, `user-stories`, `launch-plan`, `metrics-review`, and `meeting-synthesis`.
- Navigation and review: `pm-navigator` skill, `red-team` agent, and `/pmprompt:start`, `/pmprompt:red-team`, and `/pmprompt:feature-kickoff` commands that chain discover → shape → PRD → review → launch.
- Output contracts for every skill: `references/template.md` and a synthetic `references/example.md`, linked from each `SKILL.md`.
- Portable Agent Plugins manifest (`plugin.json`), `PRIVACY.md`, privacy/terms metadata in Claude and Codex manifests, and `assets/icon.png`.
- `scripts/package.py` builds and attaches release artifacts: Claude plugin bundle, Claude Skills starter pack, ChatGPT/Codex portable plugin ZIP (skills-only), and standalone Codex skills ZIP. CI verifies the package contents.
- [docs/publishing.md](docs/publishing.md) with Claude directory and ChatGPT/Codex submission checklists and prepared review test cases; [docs/eval-results.md](docs/eval-results.md) with Codex pilot results and the blocked Claude eval status.
- 14 additional human-review eval cases (78 total across 38 skills) covering operating cadence, missing inputs, prompt injection, and navigator routing.

### Changed
- `scripts/validate_repo.py` now validates the portable `plugin.json`, agent frontmatter, `CONNECTORS.md` and `.mcp.json` schema, per-skill template/example output contracts, and the expanded README and docs.
- Release workflows build and attach release ZIPs; `CONTRIBUTING.md`, `AGENTS.md`, `.claude/CLAUDE.md`, and `docs/skill-authoring.md` document connectors, agents, output contracts, packaging, and the four versioned manifests.
- README documents connectors, starter-pack installs, the new skills, commands, agent, privacy, and publishing flow.
- `docs/skill-map.md` and `docs/commands.md` include the new operating-cadence skills, navigator, red-team agent, and commands.

## [0.7.0] - 2026-12-22

### Added
- Actionable process, output-format, and guardrail instructions in the framework skills that previously only summarized the concept, including `trustworthy-experiments`, `pmf-survey`, `jobs-to-be-done`, `okrs`, `positioning-canvas`, `seven-powers`, and the other reference-style skills.
- Progressive-disclosure references: long framework background, book lists, templates, and worked examples now live in one-level-deep `references/` files, keeping each `SKILL.md` concise and under Anthropic's 500-line guideline.
- Worked examples for `jobs-to-be-done`, `okrs`, `pmf-survey`, `positioning-canvas`, `shape-up`, `trustworthy-experiments`, and `stakeholder-update-generator`.
- [docs/skill-authoring.md](docs/skill-authoring.md) and [docs/skill-map.md](docs/skill-map.md), covering Anthropic Skill authoring best practices, required structure, handoffs, and disambiguations.
- 26 additional eval cases covering missing inputs, adversarial requests, prompt injection, dark patterns, and disambiguation, plus native routing evals for `shaping` vs `shape-up` and `trustworthy-experiments` vs `ab-test-designer`.
- `scripts/validate_repo.py` validates plugin manifest JSON and version agreement, strict YAML frontmatter for skills and commands, skill-name/folder matching, Anthropic description rules and the repo description budget, required skill sections, progressive-disclosure references, TOCs, README skill-table sync, docs namespacing, and relative links.
- Plugin icon at `.claude-plugin/icon.png`.
- Automated release workflow creates and publishes the `vX.Y.Z` tag/release when the manifest version is bumped on `main`; release validation lives in `scripts/release.py` and is shared with the tag-triggered Release workflow.

### Changed
- All skill descriptions rewritten in the third person with concise "what it does + Use when..." trigger language, aligned with Anthropic's discovery guidance; the README table is generated from frontmatter.
- Every skill now has `When to Use`, `When Not to Use`, `Process`, `Output Format`, `Guardrails`, and `Checklist` sections, with `Related Skills` handoffs for overlapping workflows.
- Skill cross-references are harness-neutral (skill names instead of `/pmprompt:` slash commands).
- Skill instructions now address the agent directly instead of using prompt-style "Help me..." templates (`ab-test-designer`, `competitive-analysis-framework`, `feature-prioritization-assistant`, `user-feedback-synthesizer`).
- Removed the repeated generic Domain Context and Input Requirements boilerplate, redundant "What This Skill Does" text, and duplicated theory from main skill files.
- Added untrusted-content guardrails to research and document-reading skills (`review-spec`, `competitive-analysis-framework`, `user-feedback-synthesizer`, `product-led-seo`, `stakeholder-update-generator`, `prd-writer`).
- All 9 commands are now concise `$ARGUMENTS` skill orchestrators instead of duplicate framework documentation.
- `/pmprompt:okr-planning` now follows the `okrs` skill: one focused objective, 2-3 outcome-based key results, and separate initiatives.
- `/pmprompt:discover` uses `trustworthy-experiments` for assumption prioritization, and commands now reference the `/pmprompt:` namespace consistently.
- `docs/commands.md` uses namespaced command examples; `CONTRIBUTING.md` documents how to add commands; `.claude/CLAUDE.md` and `AGENTS.md` describe the full repo layout and validation workflow.
- CI installs `pyyaml` and runs strict repository validation in addition to eval coverage checks.

### Fixed
- Truncated examples in `ab-test-designer`, `competitive-analysis-framework`, and `feature-prioritization-assistant`.
- `check_cases.py` reports a clear error for JSON lines that are not objects.
- Typo in the `agent-spec-generator:refund-agent` eval expected outcome.
- README skill table now matches every skill description.

## [0.6.0] - 2026-12-22

### Added
- `/pmprompt:review-spec` checks a brief, ticket, PRD, or prototype for gaps that could change what engineering builds, with evidence and a handoff verdict.
- Claude Code behavior evals for conflicting requirements, ready specs, sparse PRD inputs, and unrelated requests.
- Pull request CI validates plugin manifests, skill frontmatter, and eval case coverage.
- GitHub Actions release workflow: pushing a `vX.Y.Z` tag validates plugin manifest versions and publishes a GitHub Release with notes from the matching changelog section

- Codex support through `.codex-plugin/plugin.json` and the repository marketplace in `.agents/plugins/marketplace.json`. Thanks to @rforgeon, whose #3 first added these.
- Harness-neutral product management evals, a scoring rubric, and a coverage check in `evals/product-management/`. Builds on the eval format from @rforgeon's #3.

### Changed
- `prd-writer` and `/pmprompt:write-prd` distinguish requirements from implementation suggestions and leave unsupported dates, targets, and decisions open.
- `stakeholder-update-generator` compares current evidence with the prior update and distinguishes confirmed progress from expected benefits, unresolved decisions, and commitments.
- The README has separate install and first-run instructions for Claude Code, Cowork, and Codex.

## [0.5.0] - 2026-10-21

### Added
- `/pmprompt:agent-spec-generator`: interviews you, then writes a spec for an AI agent covering scope, tools and permissions, autonomy levels (suggest only, act with approval, act and notify, fully autonomous) with criteria for each, approval boundaries, stop rules, escalation, memory, data access, failure modes, must-never-do rules, evals, observability, and rollout
- `/pmprompt:ai-ship-bar`: a ship-bar doc for AI features with task completion, precision and recall, p95 latency, cost per successful request, eval set design, thresholds and sign-off, regression gates, and post-launch monitoring. Example thresholds are labeled as examples

### Changed
- Version bumped to 0.5.0 in `plugin.json` and `marketplace.json`, so `claude plugin update` delivers the two new skills to existing installs

## [0.4.0] - 2026-10-21

### Fixed
- Frontmatter in 8 skills (`ab-test-designer`, `breadboarding`, `competitive-analysis-framework`, `feature-prioritization-assistant`, `prd-writer`, `shaping`, `stakeholder-update-generator`, `user-feedback-synthesizer`) now parses as strict YAML. Descriptions containing `: ` and bracketed `argument-hint` values are quoted. `shaping`, `breadboarding` and `competitive-analysis-framework` previously did not parse at all. Thanks to @timdp, whose #2 first fixed three of these
- `commands/README.md` no longer loads as a `/pmprompt:README` command; it moved to `docs/commands.md`
- Plugin failed to load in current Claude Code with "conflicting manifests" because the marketplace entry set `strict: false` and also listed `skills` while the plugin ships its own `plugin.json`. The entry no longer declares components; skills and commands are discovered from `skills/` and `commands/` (#4)

### Added
- `description` and `argument-hint` frontmatter on all 9 workflow commands
- `NOTICE` and README credit for the skills adapted from David Turner's [product-skills](https://github.com/wdavidturner/product-skills) (MIT)

### Changed
- README: one-step install line (`/plugin install pmprompt --marketplace pmprompt/claude-plugin-product-management`) and the full marketplace install name `pmprompt@pmprompt-skills`
- Contributor notes moved from the plugin root `CLAUDE.md` to `.claude/CLAUDE.md` (a root `CLAUDE.md` isn't loaded by installed plugins and fails `claude plugin validate --strict`)
- Removed the unrecognized `metadata.repository` field from `marketplace.json`
- Version bumped to 0.4.0 in `plugin.json` and `marketplace.json`, so `claude plugin update` delivers the fixes above (and the #4 fix) to existing installs

## [0.3.0] - 2026-02-08

### Added
- Added `/pmprompt:shaping` and `/pmprompt:breadboarding` skills (original implementations; inspired by rjs/shaping-skills)

## [0.2.0] - 2026-02-06

### Changed
- Reframed as a **Claude plugin for product managers** (Claude Code + Cowork)
- Added clearer install instructions and marketplace commands
- Improved plugin metadata (keywords, links)

## [0.1.0] - 2026-02-05

### Added
- Initial public release of pmprompt skills as a Claude plugin

# PM Prompt plugin for product managers

A free, open-source product management plugin for Claude Code, Cowork, Codex, and ChatGPT. The same skills install into Cursor, OpenCode, and other agents with the Skills CLI.

**Try it first:** Attach a brief, ticket, or prototype and ask, “Is this ready for engineering? Show me what’s still undecided and what can proceed.” In Claude, use `/pmprompt:review-spec`; in Codex, Cursor, OpenCode, or another agent, ask for the PM Prompt `review-spec` skill. The review works without a PM Prompt account or connected tracker.

For example, if a ticket says only admins can invite teammates but the prototype shows Invite to everyone, the review flags the permission decision, cites both sources, and tells engineering which agreed work can start.

Start here: https://pmprompt.com/claude-product-management-plugin

Links:
- Learn more: https://pmprompt.com/claude-product-management-plugin
- Skills library: https://pmprompt.com/skills
- Agent skills guide: https://pmprompt.com/blog/ai-agent-skills-guide
- Repo: https://github.com/pmprompt/claude-plugin-product-management

## What this is

Plugins bundle skills/commands so you can install them once and reuse them across projects.

### Examples (use cases)
1) Turn a messy feature idea into a shippable PRD (problem, goals, scope/non-goals, risks, edge cases, “done when”).
2) Generate user stories + acceptance criteria (ready to paste into Jira/Linear).
3) Update a roadmap or plan a sprint with real capacity and trade-offs.
4) Plan a launch with readiness checks, rollout phases, and metrics.
5) Review metrics or synthesize a meeting into decisions and action items.
6) Write a crisp stakeholder update (highlights, risks, asks).

Once installed, these skills show up under the `pmprompt` namespace:

- `/pmprompt:prd-writer`
- `/pmprompt:jobs-to-be-done`
- `/pmprompt:working-backwards`

## Install

### Claude Code

Inside a Claude Code session (v2.1.275 or later):

```text
/plugin install pmprompt --marketplace pmprompt/claude-plugin-product-management
```

Or add the marketplace and install separately:

```text
/plugin marketplace add pmprompt/claude-plugin-product-management
/plugin install pmprompt@pmprompt-skills
```

Run `/reload-plugins`, then try `/pmprompt:review-spec` with a brief or ticket.

### Cowork

In [Claude Plugins](https://claude.com/plugins), choose **Add → Add marketplace**, enter `pmprompt/claude-plugin-product-management`, and add **pmprompt** from that marketplace. Start a new Cowork task with your brief and ask PM Prompt to review it before engineering starts.

### Claude Skills starter pack

If you use Claude web/desktop Skills instead of the plugin, download `pmprompt-claude-skills-vX.Y.Z.zip` from the [latest release](https://github.com/pmprompt/claude-plugin-product-management/releases/latest). It contains one ZIP per skill; upload them under **Settings → Capabilities → Skills**.

### Skills CLI (OpenCode, Cursor, and other agents)

Install all 39 skills directly with the Skills CLI. By default it writes standard `SKILL.md` files into `.agents/skills/` in the current project, which OpenCode, Cursor, and Codex all read:

```bash
npx skills add pmprompt/claude-plugin-product-management
```

To install once for every project, add `-g` (writes to `~/.agents/skills/`). To target a specific agent, add `-a opencode` or `-a cursor`:

```bash
npx skills add pmprompt/claude-plugin-product-management -g
npx skills add pmprompt/claude-plugin-product-management -a opencode
npx skills add pmprompt/claude-plugin-product-management -a cursor
```

Skills CLI installs contain the skills and their `references/` templates and examples. The `/pmprompt:*` workflow commands, `red-team` agent, and `.mcp.json` connector setup ship only with the Claude Code and Codex plugin installs.

Verify by starting a new session in the project and asking for the `review-spec` skill (in OpenCode, use `@review-spec`). OpenCode also scans `.opencode/skills/` and `.claude/skills/`; Cursor also reads `.cursor/skills/` and `.claude/skills/`.

Browse the directory: https://skills.sh

### Claude Code local development

```bash
git clone https://github.com/pmprompt/claude-plugin-product-management.git
cd claude-plugin-product-management
claude --plugin-dir .
```

Then try `/pmprompt:review-spec`.

### Codex

On a Codex CLI version with `codex plugin add`, run:

```bash
codex plugin marketplace add pmprompt/claude-plugin-product-management
codex plugin add pmprompt@pmprompt-skills
```

You can also install **pmprompt** from the added marketplace in the ChatGPT desktop app’s **Plugins** UI. Start a new Codex conversation and ask for the `review-spec` skill. For a local checkout, use `codex plugin marketplace add .` from the repo root before installing.

For a standalone skills install, download `pmprompt-codex-skills-vX.Y.Z.zip` from the [latest release](https://github.com/pmprompt/claude-plugin-product-management/releases/latest) and unzip it at your project root to add `.agents/skills/` and `AGENTS.md`.

### Connectors (optional)

Skills work without any connected tools. If you want skills to pull from your real tracker, docs, design, analytics, feedback, or meeting notes, connect any supported tool—Linear, Jira/Atlassian, Asana, Notion, Figma, Amplitude, PostHog, Mixpanel, Intercom, Productboard, Dovetail, Fireflies, Slack, and others. `.mcp.json` configures popular remote MCP servers for Claude Code/Cowork; ChatGPT and Codex can use their workspace connectors.

See [CONNECTORS.md](CONNECTORS.md) for the tool categories, how skills read context, and the confirmation rule for any proposed write. The plugin has no servers, telemetry, or code execution; see [PRIVACY.md](PRIVACY.md).

## Skills included

| Skill | Description |
|------|-------------|
| [ab-test-designer](skills/ab-test-designer/) | Designs rigorous A/B tests with a falsifiable hypothesis, one primary metric, sample size, guardrails, and a pre-registered decision rule. Use when planning, sizing, or reviewing an A/B test. |
| [agent-spec-generator](skills/agent-spec-generator/) | Interviews the user, then writes a production-ready AI agent spec covering scope, tools and permissions, autonomy levels, stop rules, escalation, evals, and rollout. Use when building, buying, or expanding an AI agent and aligning engineering, legal, and leadership. |
| [ai-ship-bar](skills/ai-ship-bar/) | Defines a measurable quality bar for shipping an AI feature: task completion, precision and recall, p95 latency, cost per successful request, eval set, thresholds, sign-off, regression gates, and monitoring. Use when deciding whether an AI feature is ready to ship. |
| [breadboarding](skills/breadboarding/) | Turns a shaped solution into a breadboard of user actions, UI affordances, system responsibilities, and wiring so engineering can slice and implement it. Use after shaping to make a chosen solution buildable. |
| [competitive-analysis-framework](skills/competitive-analysis-framework/) | Builds a competitive analysis across explicit dimensions with competitor profiles, strengths, weaknesses, gaps, and differentiation opportunities. Use when launching a product, entering a market, planning positioning, or assessing competitors. |
| [design-sprint](skills/design-sprint/) | Plans and runs a Jake Knapp five-day design sprint from mapping and sketching through prototype and customer tests. Use when asked for a 5-day or design sprint, or to test ideas before building. |
| [feature-prioritization-assistant](skills/feature-prioritization-assistant/) | Scores and ranks features with RICE (Reach, Impact, Confidence, Effort), shows the calculation, and flags strategic factors RICE misses. Use when prioritizing a roadmap or choosing which features to build next. |
| [growth-loops](skills/growth-loops/) | Designs self-reinforcing growth loops where output becomes input, with loop metrics and bottleneck analysis. Use when moving beyond paid acquisition, designing viral or content loops, or asking why growth is not compounding. |
| [hierarchy-of-engagement](skills/hierarchy-of-engagement/) | Applies Sarah Tavel's Hierarchy of Engagement to define the core action, North Star metric, accruing benefits, and mounting loss. Use for consumer retention, engagement, or North Star questions. |
| [hierarchy-of-marketplaces](skills/hierarchy-of-marketplaces/) | Applies Sarah Tavel's Hierarchy of Marketplaces to constrain a launch market, seed the harder side, measure liquidity, and build defensibility. Use for marketplace strategy, chicken-and-egg, or liquidity questions. |
| [hooked-model](skills/hooked-model/) | Designs habit-forming product loops with the Hooked Model: trigger, action, variable reward, and investment. Use when asked to build habit loops, sticky behavior, or engagement without notification spam. |
| [jobs-to-be-done](skills/jobs-to-be-done/) | Applies Jobs-to-be-Done to uncover customer motivation, real alternatives, and switching forces. Use for JTBD, churn diagnosis, customer interview prep, or finding true competitors. |
| [launch-plan](skills/launch-plan/) | Builds a launch plan covering audience, positioning, channels, enablement, rollout phases, risks, metrics, and post-launch follow-up. Use when planning a product or feature launch, preparing release readiness, or coordinating go-to-market. |
| [meeting-synthesis](skills/meeting-synthesis/) | Synthesizes meeting notes or transcripts into decisions, action items with owners and dates, risks, open questions, and follow-ups. Use after a meeting, when notes are messy, or to turn a transcript into a shareable recap. |
| [metrics-review](skills/metrics-review/) | Reviews product metrics against targets and prior periods, explains movements, checks data quality, and recommends actions. Use when running a weekly, monthly, or quarterly metrics review, investigating a spike or drop, or building a metrics scorecard. |
| [monetizing-innovation](skills/monetizing-innovation/) | Designs pricing and packaging with Monetizing Innovation: willingness-to-pay segmentation, value metric, pricing model, and good-better-best tiers. Use for pricing strategy, packaging, or willingness-to-pay questions. |
| [okrs](skills/okrs/) | Creates focused OKRs with one ambitious objective and 2-3 outcome-based key results, plus a check-in cadence and pitfalls. Use when setting quarterly objectives and key results or aligning priorities. |
| [opportunity-solution-trees](skills/opportunity-solution-trees/) | Builds an Opportunity Solution Tree connecting one desired outcome to customer opportunities, solutions, and experiments. Use for continuous discovery, mapping opportunities, or comparing solutions for a customer need. |
| [pm-navigator](skills/pm-navigator/) | Routes a product manager's situation to the right PM Prompt skill or workflow, explaining why and showing the first prompt to use. Use when unsure where to start, when a task spans several skills, or to find the best next step. |
| [pmf-survey](skills/pmf-survey/) | Designs and interprets a Sean Ellis product-market fit survey with the 40% benchmark and Rahul Vohra's segmentation method. Use when measuring PMF, running the survey, or asking how disappointed users would be. |
| [positioning-canvas](skills/positioning-canvas/) | Applies April Dunford's positioning canvas to define competitive alternatives, unique attributes, value, best-fit customers, and market category. Use for positioning, repositioning, or differentiation questions. |
| [prd-writer](skills/prd-writer/) | Drafts or revises a product requirements document from a feature idea, discovery notes, or agreed scope, separating requirements, evidence, and open decisions. Use when writing a PRD or turning source material into acceptance criteria. |
| [product-led-growth](skills/product-led-growth/) | Designs product-led growth motions: freemium, free trial, or reverse trial, activation, value limits, PQLs, and product-led sales handoff. Use for PLG strategy, self-serve growth, or free-trial questions. |
| [product-led-seo](skills/product-led-seo/) | Evaluates whether product-led or programmatic SEO fits the business and designs search pages as products with quality and indexation guardrails. Use for programmatic SEO, organic acquisition, or AI-search strategy. |
| [propose-rule](skills/propose-rule/) | Turns a product correction or decision from chat into a scoped, shareable team rule with rationale, source, and target location (AGENTS.md, CLAUDE.md, or rules file). Use when preserving a product decision or preventing repeat agent mistakes. |
| [radical-candor](skills/radical-candor/) | Prepares direct, caring feedback conversations using Radical Candor's two axes, situation-behavior-impact feedback, and next steps. Use for difficult conversations, performance feedback, or praise that lands. |
| [review-spec](skills/review-spec/) | Reviews a PRD, brief, ticket, or prototype for gaps and conflicts that could change what engineering builds, with evidence and a Ready/Blocked verdict. Use when asked if a spec is ready to build or what requirements are missing. |
| [roadmap-update](skills/roadmap-update/) | Creates or updates a product roadmap in Now/Next/Later, quarterly, or outcome format, showing trade-offs, dependencies, and what moves when priorities change. Use when reprioritizing, adding or cutting initiatives, slipping timelines, or preparing a roadmap review. |
| [seven-powers](skills/seven-powers/) | Evaluates Hamilton Helmer's 7 Powers for durable competitive advantage by separating benefits from barriers, checking stage timing, and identifying where to invest. Use for moat analysis, defensibility, or sustainable advantage. |
| [shape-up](skills/shape-up/) | Applies Shape Up to set an appetite, shape at the right level, document rabbit holes and no-gos, and write a pitch. Use for appetites, shaping sessions, betting tables, or fixed-time variable-scope planning. |
| [shaping](skills/shaping/) | Shapes a product initiative before building by clarifying the problem, exploring 2-3 solution approaches, choosing a shape, and defining done criteria. Use for pre-build shaping or choosing between solution approaches before a Shape Up pitch. |
| [sprint-planning](skills/sprint-planning/) | Plans a sprint with a clear goal, capacity estimate, scoped backlog, owners, dependencies, risks, and definition of done. Use when kicking off a sprint, sizing work against team availability, handling carryover, or deciding what fits in the sprint. |
| [stakeholder-update-generator](skills/stakeholder-update-generator/) | Drafts or reviews a stakeholder, customer, release, or executive update from project notes, tickets, or prior updates, distinguishing facts, inferences, decisions, and commitments. Use for progress updates, release notes, and status communication. |
| [strategic-narrative](skills/strategic-narrative/) | Crafts a strategic narrative using Andy Raskin's sequence: name the market shift, show who wins, introduce the product as the way to win, and draft opening slides. Use for sales decks, company stories, or pitch narratives. |
| [thinking-in-bets](skills/thinking-in-bets/) | Applies Thinking in Bets to separate decision quality from outcomes, name resulting, reconstruct the decision, and improve decision processes. Use for post-mortems, uncertain decisions, or probabilistic reasoning. |
| [trustworthy-experiments](skills/trustworthy-experiments/) | Designs, runs, and interprets trustworthy controlled experiments using OEC, guardrails, sample size, pre-registration, SRM checks, and Twyman's Law. Use for experiment design, validity checks, or suspicious A/B results. |
| [user-feedback-synthesizer](skills/user-feedback-synthesizer/) | Synthesizes user feedback into themes with counts, sources, severity, impact and frequency, praise, solutions, and quick wins. Use when analyzing interview notes, support tickets, surveys, or multi-source feedback. |
| [user-stories](skills/user-stories/) | Writes user stories with observable acceptance criteria, edge cases, and splitting guidance ready for Jira or Linear. Use when breaking down a PRD or epic, refining a backlog, or turning requirements into testable stories. |
| [working-backwards](skills/working-backwards/) | Applies Amazon's Working Backwards process by writing a PR/FAQ with press release, external FAQ, and internal FAQ before building. Use for PR/FAQ, customer-focused PRDs, or defining a new product. |

## Publishing / versioning

- Plugin manifest: `.claude-plugin/plugin.json`
- Marketplace metadata: `.claude-plugin/marketplace.json`
- Codex plugin manifest: `.codex-plugin/plugin.json`
- Portable Agent Plugins manifest: `plugin.json`
- Codex marketplace metadata: `.agents/plugins/marketplace.json`

When you bump the version, change it in all four versioned manifests: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, and `plugin.json`. Release workflows build and attach Claude, ChatGPT/Codex, and starter-pack ZIPs with `python3 scripts/package.py`; see [docs/publishing.md](docs/publishing.md) for directory submission steps and the local packaging commands.

Releases are automatic on `main`: merging a commit whose manifest version has no matching tag triggers the **Auto Release** workflow, which validates the versions and `CHANGELOG.md` section, then creates and publishes the `vX.Y.Z` tag and GitHub Release. You can also push a `vX.Y.Z` tag manually to run the tag-triggered **Release** workflow. Validate locally with:

```bash
python3 scripts/release.py validate --tag vX.Y.Z --notes-file /tmp/notes.md
```

## Evals

`evals/product-management/` has a human-review eval set with at least one case for every skill (`cases.jsonl`) and a scoring rubric (`rubric.md`), currently 79 cases across 39 skills. The cases are harness-neutral, so the same plugin behavior can be checked in Claude Code, Cowork, Codex, or another agent workspace. Run `python3 evals/product-management/check_cases.py` to check that every skill has a case. Run `python3 scripts/validate_repo.py` (with `pyyaml` installed) to validate manifests, agent frontmatter, connectors, skill structure, output-contract templates/examples, progressive-disclosure references, the README skill table, command docs, and links.

The native Claude Code evals compare the plugin with a no-plugin baseline. From a trusted checkout with Claude Code signed in, run `claude plugin eval . --no-publish` to keep the results local. The model calls count toward your Claude usage. When changing a skill, re-run evals on the models and harnesses you support (for example Haiku, Sonnet, Opus, and Codex/ChatGPT where available) and compare against the baseline. Published results live in [docs/eval-results.md](docs/eval-results.md).

## Skill authoring and handoffs

- [Skill authoring guide](docs/skill-authoring.md) — Anthropic best practices, frontmatter rules, required sections, progressive disclosure, and eval-driven iteration.
- [Skill map and handoffs](docs/skill-map.md) — what each skill outputs, related-skill handoffs, and common skill disambiguations.

## Workflow commands and agents

The plugin ships 12 workflow commands that chain several skills together, including `/pmprompt:start` (route a situation to the right skill), `/pmprompt:feature-kickoff` (discover → shape → PRD → review → launch), and `/pmprompt:red-team` (adversarial review with the `red-team` agent). See [docs/commands.md](docs/commands.md).

The `red-team` agent reviews a finished artifact for unsupported claims, contradictions, scope drift, buried risks, and missing decisions, and returns a Challenge Report with a CLEAR / REVISE / ESCALATE verdict.

## Inspiration / credits

Many of the framework skills (20 of them, listed in [NOTICE](NOTICE)) are adapted from David Turner's [product-skills](https://github.com/wdavidturner/product-skills), used under the MIT License:

> MIT License
>
> Copyright (c) 2025 David Turner

The full license text and the list of adapted skills are in [NOTICE](NOTICE).

This plugin is inspired by the community ecosystem around Claude skills/plugins, including:
- Corey Haines’ Marketing Skills for Claude Code: https://github.com/coreyhaines31/marketingskills
- Firecrawl’s Claude plugin (MCP + plugin pattern): https://github.com/firecrawl/firecrawl-claude-plugin
- rjs/shaping-skills (conceptual inspiration for shaping/breadboarding): https://github.com/rjs/shaping-skills

## Safety / scope

This repo intentionally contains **no internal operating workflows**, private IDs, tokens, or customer data. The plugin collects no telemetry and runs no code; optional connectors are third-party remote MCP servers you authorize. See [PRIVACY.md](PRIVACY.md).

---

Created by Andy Brudtkuhl ([@abrudtkuhl](https://x.com/abrudtkuhl)).

# PM plugin landscape: what we're missing

Research date: 2026-12-23

Scope: Claude Code/Cowork plugin directory, ChatGPT/Codex plugin directory, public PM skill libraries on GitHub, and the skills.sh directory. Findings are based on the public marketplace payloads and repository READMEs/trees listed under [Sources](#sources), not third-party summaries.

## TL;DR

We have strong, differentiated frameworks and a clean authoring standard, but competitors are ahead in four areas that matter more to daily PM work than another framework:

1. **Connectors / live data.** Anthropic's official PM plugin ships 16 MCP servers and tool-agnostic connector placeholders. Vendor plugins (Amplitude, Mixpanel, PostHog, Productboard, Dovetail, Statsig, etc.) already own the "work with my real data" use cases. Our skills are offline-only.
2. **PM operating cadence.** The biggest PM libraries cover roadmap updates, sprint planning, user stories, launch plans, release notes, retros, meeting synthesis, metrics reviews, and data analysis. We are heavy on strategy frameworks and light on weekly execution.
3. **Orchestration and agents.** Top libraries ship 6-7 specialist agents plus an orchestrator, 12-42 chained workflows, navigators/concierges, and meta skills (skill builder/validator/auditor). We have 9 commands and no agents.
4. **Evidence of output quality and distribution.** Competitors publish templates, example outputs (one has 200+), output contracts, and model-backed evals against a no-skill baseline. We have 2 templates, 9 examples, no model-backed results, and we are not in either official plugin directory payload inspected.

Our best defensible wedge is still **"review the work before engineering starts"** (`review-spec`, `ai-ship-bar`, `agent-spec-generator`, `trustworthy-experiments`). Connecting that wedge to real trackers, docs, design files, and analytics is the highest-leverage next step.

## Landscape

| Project | Scale | Surfaces | Standout capabilities | Overlap with us |
|---|---|---|---|---|
| [Anthropic Product Management](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management) (official) | 8 skills, 7 commands; parent repo ~38.6k stars | Claude Code, Cowork | Tool-agnostic `~~category` placeholders (tracker, analytics, design, chat, docs, feedback); `.mcp.json` preconfigures 16 MCP servers (Slack, Linear, Asana, monday, ClickUp, Atlassian, Notion, Figma, Amplitude, Pendo, Intercom, Fireflies, Similarweb, Calendar, Gmail); "supercharged when tools connected" workflows | PRD/spec, roadmap, sprint planning, research synthesis, competitive brief, stakeholder update, metrics review, brainstorming |
| [Leeward / Shipwright](https://github.com/EdgeCaser/shipwright) | 48 skills, 20 commands, 7 agents, 17 chained workflows; listed in Claude directory | Claude Code; claims ChatGPT directory listing; Codex bridge via `AGENTS.md` | Red-team `/challenge`, evidence-first output standard with visible evidence gaps, binary pass/fail gates, decision frame with owner/date, deterministic recovery playbooks, quality-check rubric, benchmarks/golden outputs | PRD, discovery, strategy, roadmap, pricing, launch, sprint, OKR, stakeholder comms, competitive, research |
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 72 skills, 42 chained workflows, 9 domain plugins; ~28.9k stars | Claude Code, Cowork, Codex; skills compatible with other assistants | Broad lifecycle coverage across 9 plugins: strategy, discovery, market research, execution, GTM, growth, data analytics (SQL, cohorts, A/B analysis), AI shipping (intended-vs-implemented, ship-check); companion [PM Brain](https://github.com/phuryn/pm-brain) markdown second brain | Strategy frameworks, discovery, OST, prioritization, pricing, growth loops, GTM, PRD, experiments |
| [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills) | 97 skills, 6 command workflows, lifecycle bundles; ~8.5k stars | Claude Code, Codex ZIP/`.agents/skills`, OpenCode, Claude Skills ZIP starts | Navigator that routes from a situation description, skill creator/authoring workflow, EOL/sunset playbooks, stakeholder/decision-rights tools, advisory skills for leadership transitions, workshop facilitation, company/market intelligence | JTBD, OST, positioning, pricing, roadmap, PRD, discovery interviews, stakeholders, launch, OKRs, retros |
| [product-on-purpose/pm-skills](https://github.com/product-on-purpose/pm-skills) | 68 skills, 6 sub-agents, 12 workflows, 10 workflow commands, 200+ sample outputs | Claude Code, Codex plugin manifest, agentskills.io spec | Output contracts (template-example structure per skill), published model-vs-no-skill evals (including where skills add nothing), hooks/project memory, utility/meta skills (skill builder, validator, iterator, workflow builder/orchestrator, critic), Triple Diamond + Foundation Sprint + Design Sprint coverage | PRD, user stories, acceptance criteria, edge cases, JTBD, OST, experiments, competitive, journey maps, market sizing, OKRs, launch/retros |
| [RefoundAI/lenny-skills](https://github.com/RefoundAI/lenny-skills) | 76 skills; ~1.65k stars | Any agent reading `SKILL.md` folders | Skills distilled from Lenny's Podcast/Newsletter with verified verbatim quotes and per-skill `references/artifacts.md`; covers strategy, planning, discovery, shipping, launch, growth, team/org, career | Product strategy, positioning, pricing, PMF, competitive strategy, OKRs, roadmaps, PRDs, experiments, growth, interviews, onboarding |
| [skills.sh leaders](https://skills.sh) (used heavily across Claude and Codex) | Install counts at research date | Cross-agent skills | `mattpocock/skills/to-prd` (~351k), `github/awesome-copilot/prd` (~25k), `breakdown-feature-prd` (~10k), `bmad-method/bmad-prd` (~14.6k), `phuryn/create-prd` (~12.1k), `coreyhaines31/marketingskills/customer-research` (~152k), `competitor-profiling` (~130k) | PRDs, user stories, discovery, competitive/research, pricing, analytics |
| Vendor plugins in Claude directory | Amplitude ~2.3k installs; others listed without public counts | Claude directory; most also have ChatGPT connectors | Amplitude, Mixpanel, PostHog, GrowthBook, Statsig, Productboard, Dovetail, Pendo, Craft.io, Dragonboat, LaunchNotes, Chattermill, Enterpret, Unwrap, Fullstory, AppTweak, AppFollow, ASOSpy | Analytics, experimentation, feedback synthesis, roadmap/portfolio, launch comms, app market intel |
| [ChatGPT/Codex plugin directory](https://learn.chatgpt.com/docs/plugins.md) | Shared public catalog across ChatGPT (web/desktop/mobile) and Codex (app + CLI) | ChatGPT, Codex | Plugins bundle skills + MCP servers + browser extensions + hooks; public directory contains tool integrations (Linear, Asana, Notion, Atlassian, Figma, Amplitude, Mixpanel, PostHog, Statsig) | Distribution + connectors |

## Where we stand today

- 31 skills and 9 commands.
- 64 human-review eval cases and 2 routing evals; model-backed evals have not been run yet.
- Progressive-disclosure references: 24 `background.md`, 9 `example.md`, 2 `template.md` files across 31 skills.
- Manifests for Claude and Codex, automated release tagging, and strict repository validation.
- No `.mcp.json`, no `agents/`, no `hooks/`, and no workflow chaining beyond commands.
- Not present in the Claude Marketplace directory payload (944 plugins) or the ChatGPT apps payload inspected at research time.
- Top skills.sh listing: `prd-writer` at ~1.3k installs (compared with multi-thousand to hundreds-of-thousands for category leaders).

## Gaps, prioritized

### P0 — Connectors and live-data workflows

The official Anthropic PM plugin is explicitly designed around connected tools: each workflow says what it can do standalone and what it adds with a tracker, analytics, design, docs, chat, feedback, or meeting-transcript connector. Its `CONNECTORS.md` defines categories (`~~project tracker`, `~~product analytics`, `~~knowledge base`, etc.) so one skill works with Linear, Jira, Asana, Notion, Confluence, Amplitude, Pendo, or Intercom. Vendor plugins in the same directory already deliver deep, tool-specific versions of these loops.

We do none of this. Every skill starts and ends with what the user pasted. For a PM's weekly job, pulling context from the tracker/analytics/docs and proposing write-back actions (open issues, update roadmap, post an update) is more valuable than another framework.

**Missing:**
- Tool-agnostic connector vocabulary and optional `.mcp.json`/connector docs.
- Read steps in relevant skills (pull related tickets, prior specs, research, metrics, design files).
- Write-back proposals (draft issues/stories, update ticket status, post stakeholder update) behind explicit confirmation.
- Guidance for working without connectors (we already have this implicitly, but it should be explicit and testable).

### P0 — The PM operating cadence (execution + analytics)

Competitors cover the recurring work that fills a PM's calendar. We cover mostly one-time strategic frameworks.

| Missing area | Who covers it | Notes |
|---|---|---|
| Roadmap planning/update (Now/Next/Later, outcome roadmaps, reprioritization) | Anthropic, phuryn, deanpeters, Leeward, Lenny | High-frequency; pairs directly with our prioritization and strategy skills |
| Sprint planning, capacity, carryover | Anthropic, phuryn, deanpeters, Leeward | Anthropic and Leeward both ship dedicated skills/commands |
| User stories, acceptance criteria, story splitting, edge cases | product-on-purpose, phuryn, Leeward, deanpeters | We have PRD/review but no dedicated story workflow |
| Launch plan / launch checklist / release readiness | deanpeters, phuryn, Leeward, product-on-purpose | GTM coverage is a repeated gap across libraries |
| Release notes, retro, meeting synthesis, decision log | phuryn, deanpeters, Leeward, product-on-purpose | Low-effort, high-frequency artifacts |
| Pre-mortem, red-team review, test scenarios | phuryn, Leeward, deanpeters | Leeward's red-team challenge is a direct complement to `review-spec` |
| Metrics review, North Star/dashboard spec, instrumentation | Anthropic, phuryn, Leeward, Lenny, vendor plugins | Data skills are almost entirely absent from our library |
| Cohort/retention, SQL for PMs, A/B result analysis | phuryn, vendor plugins | We design experiments but do not analyze outcomes |
| Survey analysis, churn analysis, feature-request triage, voice-of-customer mining | phuryn, deanpeters, vendor plugins | We synthesize feedback but lack the survey/churn/triage variants |
| Market sizing, segmentation, ICP, personas, journey maps, interview scripts | phuryn, deanpeters, Leeward, product-on-purpose, Lenny | Discovery breadth gap |
| Product vision/strategy doc, business case/ROI, lean/business model canvas, SWOT/PESTLE/Porter's/Ansoff | phuryn, deanpeters, Lenny, Leeward | Many are commoditized; lower differentiation |
| AI PM: eval plan, AI product strategy, AI-native UX, build-vs-buy, prototyping | Lenny, product-on-purpose, vishalhabib99/ai-pm-skills, Leeward (`build-vs-buy`) | We have `ai-ship-bar` and `agent-spec-generator`; evals/product strategy are natural extensions |

### P1 — Orchestration, agents, and chained workflows

- Leeward: 7 agents (orchestrator, discovery researcher, customer intelligence, execution driver, cross-functional liaison, strategy planner, red-team) and 20 commands including `start` and `challenge`.
- product-on-purpose: 6 sub-agents (critic, skill auditor, changelog curator, release conductor, workflow orchestrator, router) plus 12 workflows and an ad-hoc `/chain` runner.
- phuryn: 42 chained workflows across 9 plugins; commands suggest the next command in the flow.
- deanpeters: a navigator skill that takes a situation description and routes to the first skill, plus lifecycle bundles.
- Lenny/Libraries: meta-tooling for creating, validating, auditing, and iterating skills (product-on-purpose, deanpeters, us partly via repo scripts only).

We have 9 commands, no routing agent/navigator, no specialist sub-agents, and no explicit multi-skill workflow chains. Our commands reference skills but do not form a guided end-to-end path with checkpoints.

### P1 — Evidence and output quality

What leaders publish:
- **product-on-purpose:** 200+ sample outputs, template/example contract per skill, 5 active orchestration sub-agents, CI-enforced contracts, published model-vs-no-skill evals (including skills that added nothing), hooks for opt-in project memory.
- **Leeward:** output standard with required decision frame, evidence gaps shown explicitly, pass/fail gates, `/challenge` red-team with severity and resolution conditions, deterministic recovery playbooks, quality-check rubric, benchmarks/golden outputs/case studies.
- **Lenny skills:** verified verbatim quotes and sources per skill, `references/artifacts.md` frameworks/templates.
- **phuryn:** tests workflow/badge, 42 chained workflows, companion markdown "second brain".
- **Anthropic official PM plugin:** conversational intake, explicit "supercharged" connector behavior, detailed PRD/update templates embedded in skills.

We have references and strict structural validation, but only 2 templates and 9 worked examples across 31 skills, and no published model-backed results. Our 64 cases are human-review cases with a rubric; they have not been run against models or a no-plugin baseline. We also have no output-contract checks, red-team agent, or quality rubric for produced artifacts.

### P1 — Distribution and packaging

- **Official directories:** The official Anthropic PM plugin is discoverable inside `anthropics/knowledge-work-plugins` (likely via Claude Marketplace/Cowork). Leeward is in the Claude directory and claims ChatGPT directory listing. We were not in the Claude directory payload (944 plugins) or the ChatGPT apps payload inspected. Submission to both directories is a distribution prerequisite, not a nice-to-have.
- **Bundles:** phuryn splits 9 domain plugins; deanpeters sells lifecycle bundles + starter packs; product-on-purpose has workflow commands and dispatch skills. We ship one plugin with 31 skills and 9 commands, which is fine for install simplicity but makes domain discovery and lifecycle onboarding harder.
- **Other surfaces:** deanpeters ships a Claude Skills ZIP starter pack and a Codex ZIP installing `.agents/skills` + `AGENTS.md`; Leeward ships a Codex bridge via `AGENTS.md`. We have a Codex plugin manifest and skills.sh install, but no starter-pack/ZIP download, no Codex-native `AGENTS.md` distribution payload, and no documented path beyond the plugin marketplace.
- **Codex command caveat:** phuryn's README notes Codex plugins do not expose Claude slash commands; skills must be invoked by name or converted to Codex skills. Our skills-first design is correct, but our command-led workflows won't translate automatically in Codex/ChatGPT.

### P2 — Breadth and meta-tooling

Missing categories compared with category leaders (commoditized, but expected):
- Strategy canvases: product vision, product strategy session, value proposition, lean canvas, business model canvas, SWOT, PESTLE, Porter's Five Forces, Ansoff matrix.
- GTM/marketing: GTM strategy/motions, ICP, beachhead segment, message house, competitive battlecards, win/loss analysis, naming/branding, PR.
- Lifecycle: EOL/sunset playbooks, product lifecycle plays, buying-journey enablement, sales value narrative.
- Meta: skill builder/validator/auditor/iterator, workflow builder, changelog curator, skill router, PM critic, Mermaid/slideshow utilities, project memory/second brain.
- Org/career (Lenny/deanpeters): hiring, coaching, promotion, org design, managing up, executive onboarding, VP/CPO readiness. Decide deliberately whether this stays out of scope; it broadens audience but dilutes PM-workflow positioning.

## What we do well and should defend

- `review-spec` is a sharper, more differentiated wedge than generic PRD generation: it finds gaps and conflicts between sources before engineering starts, with evidence and a Ready/Blocked verdict.
- `ai-ship-bar` and `agent-spec-generator` are timely AI-PM artifacts many competitors only touch lightly.
- `trustworthy-experiments` and `ab-test-designer` have rigor (pre-registration, SRM, Twyman's Law) that is rare in PM skill libraries.
- Our Anthropic best-practice structure, strict validation, harness-neutral skills, multi-surface manifests, and automated releases are ahead of most community repos.

The risk is that this quality is hidden: no connectors, no directory listing, and no published model-backed results make it hard for a PM comparing plugins to see the difference.

## Recommended next moves

1. **Ship connector-aware workflows (0.8.0).** Add a `CONNECTORS.md`-style tool-agnostic contract and optional `.mcp.json` for high-value categories: project tracker (Linear/Jira/Asana/Notion), product analytics (Amplitude/PostHog/Mixpanel), docs/wiki (Notion/Confluence), design (Figma), feedback (Intercom/Productboard), chat (Slack). Update top skills (`review-spec`, `prd-writer`, `stakeholder-update-generator`, `user-feedback-synthesizer`) to pull context when available and propose write-backs with confirmation.
2. **Fill the operating-cadence gaps (0.8.0).** Prioritize high-frequency skills: roadmap planning/update, sprint planning, user stories + acceptance criteria, launch plan/release readiness, metrics review, meeting/feedback synthesis. Then add experiment result analysis, cohort/SQL analysis, and instrumentation.
3. **Add orchestration.** One router/navigator skill or agent that maps a PM's situation to the right skill, a red-team/critic agent for finished artifacts, and chained commands for the core journeys (discover → shape → PRD → review → launch).
4. **Make quality visible.** Add `template.md` and `example.md` references for every skill that produces an artifact, run `claude plugin eval` (and Codex where available) against a no-plugin baseline, publish the results, and add output-contract checks to CI.
5. **Distribute.** Submit to the Claude plugin directory and the shared ChatGPT/Codex plugin directory; publish starter-pack/ZIP installs for Claude Skills and Codex; document the no-slash-command Codex path.
6. **Then expand AI PM and GTM.** Add AI eval plan, AI product strategy, and build-vs-buy; add GTM launch planning/messaging if real usage demands it. Avoid matching phuryn/deanpeters skill-for-skill on commodity canvases.

## Sources

- Anthropic Product Management plugin: https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management (README, `.mcp.json`, `CONNECTORS.md`, skills)
- Claude Marketplace directory payload: https://claude.com/plugins (944 directory plugins; inspected 2026-12-23)
- ChatGPT/Codex plugins docs: https://learn.chatgpt.com/docs/plugins.md (shared public catalog; plugin parts; surfaces)
- ChatGPT apps/connectors payload: https://chatgpt.com/apps (inspected 2026-12-23)
- OpenAI role-specific plugin templates: https://github.com/openai/role-specific-plugins (placeholder as of last update)
- phuryn/pm-skills: https://github.com/phuryn/pm-skills and https://github.com/phuryn/pm-brain
- deanpeters/Product-Manager-Skills: https://github.com/deanpeters/Product-Manager-Skills
- product-on-purpose/pm-skills: https://github.com/product-on-purpose/pm-skills
- RefoundAI/lenny-skills: https://github.com/RefoundAI/lenny-skills
- EdgeCaser/shipwright (Leeward): https://github.com/EdgeCaser/shipwright
- skills.sh search API: https://skills.sh (install counts and skill listings, 2026-12-23)
- Vendor plugins visible in Claude directory: Amplitude, Mixpanel, PostHog, GrowthBook, Statsig, Productboard, Dovetail, Pendo, Craft.io, Dragonboat, LaunchNotes, Chattermill, Enterpret, Unwrap, Fullstory, AppTweak, AppFollow, ASOSpy
- skills.sh leaders referenced: https://github.com/mattpocock/skills, https://github.com/github/awesome-copilot, https://github.com/bmad-code-org/bmad-method, https://github.com/coreyhaines31/marketingskills, https://github.com/vishalhabib99/ai-pm-skills

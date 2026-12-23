# PM Prompt plugin for product managers

A free, open-source product management plugin for Claude Code, Cowork, and Codex.

**Try it first:** Attach a brief, ticket, or prototype and ask, “Is this ready for engineering? Show me what’s still undecided and what can proceed.” In Claude, use `/pmprompt:review-spec`; in Codex, ask for the PM Prompt `review-spec` skill. The review works without a PM Prompt account or connected tracker.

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
3) Write a crisp stakeholder update (highlights, risks, asks).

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

### Skills CLI

If you just want the **skills**, you can install them directly via the Skills CLI:

```bash
npx skills add pmprompt/claude-plugin-product-management
```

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

## Skills included

| Skill | Description |
|------|-------------|
| [ab-test-designer](skills/ab-test-designer/) | Design robust A/B test experiments. Use when testing a new feature, validating a hypothesis, or optimizing conversion rates. |
| [agent-spec-generator](skills/agent-spec-generator/) | Write a production-ready spec for an AI agent: scope, tools and permissions, autonomy levels, stop rules, escalation, failure modes, evals, and rollout. Use when you are about to build, buy, or expand an AI agent and need engineering, legal, and leadership to agree on what it may and may not do. |
| [ai-ship-bar](skills/ai-ship-bar/) | Define a measurable quality bar for shipping an AI feature: task completion, precision and recall, p95 latency, cost per successful request, eval set design, thresholds, sign-off, regression gates, and post-launch monitoring. Use when an AI feature looks good in demos and you need to decide, with numbers, whether it is ready to ship. |
| [breadboarding](skills/breadboarding/) | Turn a shaped solution into a breadboard: user actions, UI affordances, system responsibilities, and wiring so it can be sliced and implemented. |
| [competitive-analysis-framework](skills/competitive-analysis-framework/) | Create detailed competitive analysis and positioning. Use when launching a new product, planning positioning, or identifying differentiation opportunities. |
| [design-sprint](skills/design-sprint/) | Use when asked to "run a design sprint", "5-day sprint", "prototype in a week", "test ideas before building", or "Jake Knapp sprint". Helps teams go from problem to tested prototype in five days. The Design Sprint framework (created by Jake Knapp at Google Ventures) compresses months of work into one focused week. |
| [feature-prioritization-assistant](skills/feature-prioritization-assistant/) | Calculate RICE scores and prioritize features systematically. Use when building your product roadmap and need to make data-driven prioritization decisions. |
| [growth-loops](skills/growth-loops/) | Use when asked to "growth loops", "build a growth engine", "design a viral loop", "create a content loop", "move beyond paid acquisition", or "why isn't growth compounding". Helps design self-reinforcing growth systems where output becomes input. The Growth Loops framework (from Brian Balfour / Reforge and Elena Verna) shifts thinking from linear funnels to compounding loops. |
| [hierarchy-of-engagement](skills/hierarchy-of-engagement/) | Use when asked to "define our core action", "North Star metric", "accruing benefits", "improve retention mechanics", "hierarchy of engagement", or "Sarah Tavel framework". Helps consumer products identify the actions and benefits that drive long-term retention. The Hierarchy of Engagement framework (created by Sarah Tavel at Benchmark) maps progression from core action to mounting loss. |
| [hierarchy-of-marketplaces](skills/hierarchy-of-marketplaces/) | Use when asked about "marketplace strategy", "chicken and egg problem", "liquidity", "two-sided market", "tipping a marketplace", "GMV growth", or "Sarah Tavel marketplaces". Helps founders and product leaders build defensible marketplace businesses by sequencing supply and demand. The Hierarchy of Marketplaces framework (created by Sarah Tavel / Benchmark) provides a progression from focused launch to market dominance. |
| [hooked-model](skills/hooked-model/) | Use when asked to "build habit-forming products", "Hooked model", "trigger action reward investment", "create sticky behavior loops", or "design habit loops". Helps design products that form unprompted user habits. The Hooked Model (created by Nir Eyal) explains how products create habits through Trigger, Action, Variable Reward, and Investment. |
| [jobs-to-be-done](skills/jobs-to-be-done/) | Use when asked to "jobs to be done", "JTBD", "why customers churn", "prep for customer interviews", "hire and fire products", or "find real competitors". Helps discover unmet needs and the context behind purchasing decisions. The Jobs to be Done framework (created by Clayton Christensen and Bob Moesta) explains why customers hire and fire products. |
| [monetizing-innovation](skills/monetizing-innovation/) | Use when asked about "pricing strategy", "willingness to pay", "value metric", "packaging tiers", "good better best pricing", "subscription vs usage pricing", or "price before product". Helps design products customers will pay for and choose pricing models that capture value. Based on Madhavan Ramanujam's Monetizing Innovation framework from Simon-Kucher. |
| [okrs](skills/okrs/) | Use when asked to "set OKRs", "objectives and key results", "quarterly OKR planning", "align objectives", "measure OKR progress", or "focus priorities with OKRs". Helps teams focus on what matters most and create a cadence of progress. The OKR framework (originated by Andy Grove at Intel, popularized by John Doerr at Google) creates alignment, focus, and learning cycles. Christina Wodtke's Radical Focus approach emphasizes simplicity and avoiding common pitfalls. |
| [opportunity-solution-trees](skills/opportunity-solution-trees/) | Use when asked to "opportunity solution tree", "OST", "Teresa Torres", "map customer opportunities to outcomes", "structure discovery around opportunities", or "compare solutions for a customer need". Helps product teams connect outcomes to customer opportunities and test solutions with Opportunity Solution Trees (created by Teresa Torres). |
| [pmf-survey](skills/pmf-survey/) | Use when asked to "PMF survey", "measure product-market fit", "40% rule", "Sean Ellis test", "Rahul Vohra method", or "how disappointed would you be". Helps quantify product-market fit and systematically improve it. The PMF Survey framework (created by Sean Ellis, popularized by Rahul Vohra at Superhuman) measures how disappointed users would be without your product and turns that data into a roadmap. |
| [positioning-canvas](skills/positioning-canvas/) | Use when asked to "position my product", "positioning canvas", "differentiate from competitors", "figure out our category", "repositioning", or "why customers should pick us". Helps define competitive alternatives, differentiated value, target customers, and market category. April Dunford's positioning framework from "Obviously Awesome" makes your product's value obvious to the right customers. |
| [prd-writer](skills/prd-writer/) | Draft or revise a product requirements document from a feature idea, discovery notes, or agreed scope. Use when asked to write a PRD or turn source material into requirements and acceptance criteria. |
| [product-led-growth](skills/product-led-growth/) | Use when asked about "product-led growth", "PLG strategy", "self-serve growth", "freemium model", "free trial design", "product-led sales", "PQL", or "bottoms-up growth". Helps design and optimize product-led growth motions where the product drives acquisition, activation, and monetization. Based on frameworks from Elena Verna and Hila Qu. |
| [product-led-seo](skills/product-led-seo/) | Use when asked to "product-led SEO", "programmatic SEO", "build programmatic pages", "organic acquisition for product", "decide if SEO is worth it", or "optimize for AI search". Helps evaluate whether SEO fits your business model and how to approach it as a product, not just marketing. The Product-Led SEO framework (created by Eli Schwartz) treats SEO as building products for search users. |
| [radical-candor](skills/radical-candor/) | Use when asked to "radical candor", "give feedback that cares", "have a difficult conversation", "challenge directly", "manage performance issues", or "give praise that lands". Helps deliver direct feedback while showing you care. The Radical Candor framework (created by Kim Scott) teaches how to challenge directly while caring personally. |
| [review-spec](skills/review-spec/) | Review an existing PRD, feature brief, ticket, or prototype before engineering starts. Use when asked whether a spec is ready to build, what requirements are missing, or where proposed behavior conflicts with an existing decision. |
| [seven-powers](skills/seven-powers/) | Use when asked to "7 Powers", "build a competitive moat", "analyze defensibility", "find sustainable advantage", "economic moats", or "Hamilton Helmer framework". Helps identify durable competitive advantages. The 7 Powers framework (created by Hamilton Helmer) reveals the economic structures that protect business value from competition. |
| [shape-up](skills/shape-up/) | Use when asked to "shape up", "run a shaping session", "set an appetite", "scope a project without estimates", "betting table", or "ship in fixed cycles". Helps teams escape estimate-driven development and Scrum fatigue. The Shape Up method (created by Ryan Singer at Basecamp/37signals) uses fixed time boxes, variable scope, and collaborative shaping to ship meaningful work predictably. |
| [shaping](skills/shaping/) | Shape a product initiative before building: clarify the problem, explore solution approaches, choose a shape, and define what “done” means. |
| [stakeholder-update-generator](skills/stakeholder-update-generator/) | Prepare or review a stakeholder, customer, release, or executive progress update from project notes, tickets, prior updates, or supplied facts. Use when communicating shipped work, current status, risks, decisions, or next steps. |
| [strategic-narrative](skills/strategic-narrative/) | Use when asked to "strategic narrative", "Andy Raskin", "tell our company story", "write a pitch deck", "explain why customers should care", or "movement narrative". Helps craft compelling narratives that define movements rather than just selling products. The Strategic Narrative framework (created by Andy Raskin) transforms pitches from feature lists into stories about change. |
| [thinking-in-bets](skills/thinking-in-bets/) | Use when asked to "thinking in bets", "make decisions under uncertainty", "think probabilistically", "avoid resulting", "separate decision quality from outcomes", or "reduce bias in decisions". Helps make explicit bets and evaluate decisions on process, not results. The Thinking in Bets framework (from Annie Duke) applies poker strategy to business and life decisions. |
| [trustworthy-experiments](skills/trustworthy-experiments/) | Use when asked to "run an A/B test", "design an experiment", "check statistical significance", "trust our results", "avoid false positives", or "experiment guardrails". Helps design, run, and interpret controlled experiments correctly. Based on Ronny Kohavi's framework from "Trustworthy Online Controlled Experiments". |
| [user-feedback-synthesizer](skills/user-feedback-synthesizer/) | Analyze collections of user feedback to identify patterns and themes. Use when you have user feedback from multiple sources that needs synthesis. |
| [working-backwards](skills/working-backwards/) | Use when asked to "working backwards", "PR/FAQ", "Amazon PR/FAQ", "write a press release", "define a new product", or "write a customer-focused PRD". Helps define products by starting with the customer problem and desired outcome before building. The Working Backwards process (developed at Amazon) forces clarity on customer value before committing engineering resources. |

## Publishing / versioning

- Plugin manifest: `.claude-plugin/plugin.json`
- Marketplace metadata: `.claude-plugin/marketplace.json`
- Codex plugin manifest: `.codex-plugin/plugin.json`
- Codex marketplace metadata: `.agents/plugins/marketplace.json`

When you bump the version, change it in all three places: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `.codex-plugin/plugin.json`.

## Evals

`evals/product-management/` has a human-review eval set with at least one case for every skill (`cases.jsonl`) and a scoring rubric (`rubric.md`). The cases are harness-neutral, so the same plugin behavior can be checked in Claude Code, Cowork, Codex, or another agent workspace. Run `python3 evals/product-management/check_cases.py` to check that every skill has a case. Run `python3 scripts/validate_repo.py` (with `pyyaml` installed) to validate manifests, frontmatter, the README skill table, and command docs.

The native Claude Code evals compare the plugin with a no-plugin baseline. From a trusted checkout with Claude Code signed in, run `claude plugin eval . --no-publish` to keep the results local. The model calls count toward your Claude usage.

## Workflow commands

The plugin also ships 9 workflow commands (for example `/pmprompt:discover`, `/pmprompt:write-prd`) that chain several skills together. See [docs/commands.md](docs/commands.md).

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

This repo intentionally contains **no internal operating workflows**, private IDs, tokens, or customer data.

---

Created by Andy Brudtkuhl ([@abrudtkuhl](https://x.com/abrudtkuhl)).

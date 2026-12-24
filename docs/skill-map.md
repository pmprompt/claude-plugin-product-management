# Skill map and handoffs

Use this map to choose the right skill and understand what each one produces.

## Discovery and validation

| Skill | Primary output | Handoff / related |
|---|---|---|
| `jobs-to-be-done` | Job statements, switch-interview guide, forces analysis | `opportunity-solution-trees` → experiments |
| `opportunity-solution-trees` | Outcome → opportunities → solutions → experiments tree | `jobs-to-be-done`, `trustworthy-experiments` |
| `trustworthy-experiments` | Experiment design, assumption ranking, validity review | `ab-test-designer`, `ai-ship-bar` |
| `ab-test-designer` | A/B test plan with sample size and decision rule | `trustworthy-experiments` for interpretation |
| `pmf-survey` | PMF survey design, scoring, segmentation, roadmap loop | `product-led-growth` after fit is measured |
| `design-sprint` | Five-day sprint plan and interview guide | `shaping`, `trustworthy-experiments` for lighter tests |

## Strategy, positioning, and narrative

| Skill | Primary output | Handoff / related |
|---|---|---|
| `competitive-analysis-framework` | Competitive matrix, profiles, differentiation options | `seven-powers`, `positioning-canvas` |
| `seven-powers` | Power-by-power benefit/barrier assessment | `competitive-analysis-framework` |
| `positioning-canvas` | Filled canvas and positioning statement | `strategic-narrative`, `monetizing-innovation` |
| `strategic-narrative` | Shift-led narrative outline and opening slides | `positioning-canvas` |
| `product-led-seo` | SEO fit verdict, page concepts, quality guardrails | `positioning-canvas`, `growth-loops` |
| `monetizing-innovation` | Value metric, pricing model, Good/Better/Best tiers | `positioning-canvas`, `product-led-growth` |

## Shaping and delivery

| Skill | Primary output | Handoff / related |
|---|---|---|
| `shaping` | Problem statement, 2-3 solution shapes, chosen shape, pitch or memo | `shape-up`, `breadboarding` |
| `shape-up` | Appetite, pitch, rabbit holes, no-gos | `shaping` before, `breadboarding` after |
| `breadboarding` | Journey, UI affordances, system responsibilities, slices | `shaping`, `prd-writer` |
| `working-backwards` | Future-dated press release, external FAQ, internal FAQ | `prd-writer` |
| `prd-writer` | PRD with requirements, acceptance criteria, open decisions | `review-spec`, `shaping`, `working-backwards`, `user-stories` |
| `review-spec` | Ready / Ready with caveats / Blocked verdict with evidence | `prd-writer` for rewrites, `propose-rule` to capture settled decisions, `red-team` for deeper critique |
| `propose-rule` | Scoped Team rule or Playbook card with rationale, source, and target snippet | `review-spec`, `prd-writer`, `agent-spec-generator` |
| `agent-spec-generator` | 15-section AI agent spec with autonomy and guardrails | `ai-ship-bar`, `prd-writer`, `breadboarding` |
| `ai-ship-bar` | Measurable AI feature quality bar and eval plan | `agent-spec-generator`, `trustworthy-experiments`, `ab-test-designer` |

## Operating cadence

| Skill | Primary output | Handoff / related |
|---|---|---|
| `roadmap-update` | Now/Next/Later or themed roadmap with change log and trade-offs | `feature-prioritization-assistant`, `okrs`, `sprint-planning` |
| `sprint-planning` | Sprint goal, capacity, scoped backlog, risks, definition of done | `roadmap-update`, `user-stories`, `review-spec` |
| `user-stories` | Backlog-ready stories with acceptance criteria and edge cases | `prd-writer`, `sprint-planning` |
| `launch-plan` | Launch phases, readiness checklist, channels, metrics, post-launch review | `positioning-canvas`, `stakeholder-update-generator`, `metrics-review` |
| `metrics-review` | Metric scorecard, trend analysis, data caveats, recommended actions | `trustworthy-experiments`, `ab-test-designer`, `okrs` |
| `meeting-synthesis` | Decisions, owners/actions, risks, open questions, follow-ups | `stakeholder-update-generator`, `sprint-planning` |
| `pm-navigator` | Route to the right skill with a first prompt | any skill |

## Navigation and review

| Skill / agent | Primary output | Handoff / related |
|---|---|---|
| `pm-navigator` | Situation summary, recommended skill, first prompt | routes to all skills |
| `red-team` agent (via `/pmprompt:red-team`) | Challenge Report with CLEAR / REVISE / ESCALATE verdict and findings | `review-spec`, `thinking-in-bets`, `prd-writer` |

## Growth, retention, and communication

| Skill | Primary output | Handoff / related |
|---|---|---|
| `growth-loops` | Loop diagrams and loop metrics | `product-led-growth`, `pmf-survey` |
| `product-led-growth` | Entry motion, activation definition, PQL plan | `growth-loops`, `pmf-survey` |
| `hooked-model` | Ethical Hooked loop and measures | `hierarchy-of-engagement`, `growth-loops` |
| `hierarchy-of-engagement` | Core action, North Star, accruing benefits, mounting loss | `hooked-model`, `growth-loops` |
| `hierarchy-of-marketplaces` | Constrained launch market, seed side, liquidity metrics, defensibility | `seven-powers`, `growth-loops` |
| `okrs` | Focused objective, 2-3 outcome key results, cadence | `opportunity-solution-trees`, `shaping` |
| `feature-prioritization-assistant` | RICE scoring table and sensitivity notes | `opportunity-solution-trees`, `okrs` |
| `user-feedback-synthesizer` | Theme table, severity, priority, quick wins | `jobs-to-be-done`, `opportunity-solution-trees` |
| `stakeholder-update-generator` | Evidence-checked update draft | `prd-writer`, `working-backwards` |
| `radical-candor` | Feedback conversation plan and follow-up | `stakeholder-update-generator`, `thinking-in-bets` |
| `thinking-in-bets` | Decision review or bet memo | `trustworthy-experiments`, `radical-candor` |

## Common disambiguations

- **`shape-up` vs `shaping` vs `breadboarding`**: `shaping` explores and chooses a solution shape; `shape-up` writes the appetite, pitch, rabbit holes, and no-gos; `breadboarding` maps the chosen shape into affordances, responsibilities, and slices.
- **`trustworthy-experiments` vs `ab-test-designer`**: `ab-test-designer` creates the A/B test plan; `trustworthy-experiments` covers experiment validity, pretotypes, SRM, peeking, and interpreting results.
- **`prd-writer` vs `review-spec`**: `prd-writer` writes or revises; `review-spec` judges handoff readiness and finds conflicts.
- **`positioning-canvas` vs `strategic-narrative`**: canvas defines category, alternatives, value, and best-fit customers; narrative turns that into a change-led story and opening slides.
- **`jobs-to-be-done` vs `opportunity-solution-trees`**: JTBD uncovers motivation and switching forces; OST maps opportunities to solutions and experiments.
- **`product-led-growth` vs `growth-loops`**: PLG designs the self-serve acquisition/activation motion; growth loops designs compounding loops where output becomes input.
- **`seven-powers` vs `competitive-analysis-framework`**: the framework maps competitors and gaps; 7 Powers tests durable economic advantage.
- **`pmf-survey` vs `product-led-growth`**: PMF measures and segments fit; PLG designs the motion after fit.
- **`agent-spec-generator` vs `ai-ship-bar`**: agent spec defines scope, permissions, autonomy, stop rules, and escalation; ship bar defines quality thresholds, evals, sign-off, and regression gates.
- **`roadmap-update` vs `feature-prioritization-assistant` vs `shape-up`**: roadmap-update maintains the roadmap and shows what moves; feature-prioritization-assistant scores candidates with RICE; shape-up defines one fixed-time pitch with appetite and no-gos.
- **`sprint-planning` vs `roadmap-update`**: sprint-planning plans one sprint's capacity and commitment; roadmap-update plans the multi-sprint horizon.
- **`user-stories` vs `prd-writer`**: user-stories turns requirements into backlog-ready stories and acceptance criteria; prd-writer defines the feature requirements and decisions.
- **`launch-plan` vs `working-backwards`**: working-backwards defines a new product's customer narrative and PR/FAQ; launch-plan coordinates readiness, rollout, and go-to-market for a launch.
- **`metrics-review` vs `pmf-survey`**: metrics-review reads live product metrics and trends; pmf-survey designs and interprets the Sean Ellis survey.
- **`meeting-synthesis` vs `stakeholder-update-generator`**: meeting-synthesis extracts decisions and actions from one meeting; stakeholder-update-generator writes an audience-specific progress update across a period.
- **`pm-navigator` vs `red-team`**: pm-navigator routes a situation to the right skill; red-team adversarially reviews a finished artifact.

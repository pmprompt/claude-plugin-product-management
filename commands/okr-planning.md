---
description: "Focused OKR creation aligned with company objectives."
argument-hint: "[team and context]"
---

# /pmprompt:okr-planning — OKR Planning Workflow

Focused OKR creation aligned with company objectives.

## What It Does

Creates one focused team objective per quarter with 2-3 outcome-based key results, confidence, and a check-in cadence.

## When to Use

- Quarterly or annual planning cycle
- New team forming
- OKRs feel disconnected from strategy
- Need better measurement discipline

## Workflow

1. **Company Context** — Understand top-level company OKRs and strategy (uses `okrs` skill)

2. **Team Objective** — Define one ambitious, qualitative objective for the quarter; if the user wants multiple themes, explain the tradeoff and make priority order explicit (uses `okrs` skill)

3. **Key Results** — Write 2-3 measurable, outcome-based key results with baselines and targets; keep initiatives separate (uses `okrs` skill)

4. **Confidence & Dependencies** — Assess confidence, dependencies, and blockers (uses `okrs` skill)

## Usage

```
/pmprompt:okr-planning [team and context]
```

**Example:**
```
/pmprompt:okr-planning Product team for B2B SaaS, company objective is expand into enterprise
```

## Output

- 1 team Objective (or explicit tradeoff if multiple themes are kept)
- 2-3 Key Results with baseline → target
- Separate initiatives list
- Confidence levels (consistent scale, e.g. 1-10)
- Dependencies and blockers
- Weekly check-in and quarterly retrospective cadence

## Next Steps After /pmprompt:okr-planning

- Review with team and manager
- Align with cross-functional partners
- Set up weekly progress tracking

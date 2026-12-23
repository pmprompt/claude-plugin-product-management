---
description: "End-to-end launch planning from positioning to post-launch metrics."
argument-hint: "[product or feature]"
---

Create a launch plan for the user's input in `$ARGUMENTS`.

1. Use the `positioning-canvas` skill to confirm target audience, category, and differentiated value.
2. Define a phased launch approach (soft, limited, full), channels, owners only where supplied, and timeline.
3. Use the `pmf-survey` skill to design the post-launch PMF measurement plan.
4. Use the `okrs` skill to define success metrics with baselines and targets, or clearly marked placeholders.

Return launch positioning and messaging, a phase-by-phase launch plan, the PMF measurement approach, and a success dashboard. Suggest `/pmprompt:growth` next. If `$ARGUMENTS` is empty, ask for the product or feature. Do not invent launch dates, targets, or customer metrics; label assumptions.

---
description: "End-to-end launch planning from positioning to post-launch review."
argument-hint: "[product or feature]"
---

Create a launch plan for the user's input in `$ARGUMENTS` using the `launch-plan` skill.

Use `positioning-canvas` first if the target audience, category, or differentiated value is unsettled. Use `pmf-survey` or `metrics-review` to design post-launch measurement when needed. If `$ARGUMENTS` is empty, ask for the product or feature. Return the launch plan, readiness gaps, risks, and post-launch review plan. Suggest the `growth-loops` skill or `/pmprompt:growth` next when applicable. Do not invent launch dates, targets, or customer metrics; label assumptions.

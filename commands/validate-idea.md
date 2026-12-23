---
description: "Fast, rigorous validation before building."
argument-hint: "[product or feature idea]"
---

Validate the idea in `$ARGUMENTS` before committing engineering time.

1. Use the `jobs-to-be-done` skill to uncover the customer's real job, alternatives, and switching forces.
2. Use the `trustworthy-experiments` skill to surface Value, Usability, Viability, and Feasibility assumptions and design 3-5 cheap pretotype experiments with success criteria.
3. Use the `pmf-survey` skill to plan how product-market fit will be measured after launch or pilot.

Return the JTBD analysis, prioritized risky assumptions, experiment designs, and PMF measurement plan. If validated, suggest `/pmprompt:strategy` and `/pmprompt:write-prd`; if invalidated, recommend a pivot or stop. If `$ARGUMENTS` is empty, ask for the product or feature idea. Do not invent market sizes or customer evidence.

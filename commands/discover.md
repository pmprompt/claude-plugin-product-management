---
description: "Structured product discovery from problem to validated experiments."
argument-hint: "[product idea or problem statement]"
---

Run product discovery for the user's input in `$ARGUMENTS`.

1. Use the `opportunity-solution-trees` skill to connect one desired outcome to customer opportunities, candidate solutions, and experiments.
2. Use the `trustworthy-experiments` skill to surface Value, Usability, Viability, and Feasibility assumptions, rank them by impact x risk, and design 3-5 cheap tests with success criteria.

Return the opportunity solution tree, prioritized assumptions, experiment designs, and suggested next steps. After validation, suggest the `shaping` skill to choose a solution, then `/pmprompt:write-prd` to document it, or run `/pmprompt:feature-kickoff` to continue the core discover → shape → PRD → review → launch journey. Suggest `/pmprompt:strategy` if the direction itself is unsettled. If `$ARGUMENTS` is empty, ask for the product idea or problem statement. Do not invent metrics, research, or customer evidence; label assumptions.

---
description: "Run the core feature journey from discovery to launch with checkpoints at each stage."
argument-hint: "[feature idea, problem, or brief]"
---

Run the core PM Prompt journey for `$ARGUMENTS` as a staged workflow. Pause after each stage, show the artifact, and ask whether to continue, revise, or stop.

1. **Discover:** Use `opportunity-solution-trees` (and `jobs-to-be-done` if the customer problem is unclear) to connect an outcome to opportunities, solutions, and assumptions.
2. **Shape:** Use `shaping` to compare 2-3 solution approaches and choose a shape with done criteria. Use `breadboarding` if the chosen shape needs a buildable map. Use `shape-up` only if the team wants a fixed-time pitch.
3. **Spec:** Use `prd-writer` to turn the chosen shape into a PRD with scope, requirements, acceptance criteria, metrics, and open decisions. Use `working-backwards` first if the team needs a customer-facing PR narrative; use `user-stories` to prepare backlog-ready stories.
4. **Review:** Use `review-spec` to check handoff readiness with a Ready / Ready with caveats / Blocked verdict. Use the red-team review if the user asks for a deeper critique.
5. **Launch:** Use `launch-plan` to plan readiness, rollout, channels, metrics, and post-launch review. Use `positioning-canvas` if positioning is unsettled and `metrics-review` after launch.

If `$ARGUMENTS` is empty, ask for the feature idea or problem and the current stage. If the user is already past an early stage, start from the relevant stage and say so. Do not invent customer evidence, dates, targets, or owners; label assumptions and open questions.

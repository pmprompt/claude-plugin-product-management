---
name: feature-prioritization-assistant
description: "Scores and ranks features with RICE (Reach, Impact, Confidence, Effort), shows the calculation, and flags strategic factors RICE misses. Use when prioritizing a roadmap or choosing which features to build next."
argument-hint: "[features to evaluate]"
---

# Feature Prioritization Assistant

## When to Use

- Building your product roadmap
- Need to choose between multiple feature ideas
- Stakeholders are debating which features to build first
- Want to make data-driven prioritization decisions
- Need to justify prioritization decisions to leadership

## When Not to Use

- Comparing discovery assumptions or experiment risk — use `trustworthy-experiments`
- Setting outcomes and key results — use `okrs`

## Process

1. **List the candidate features** and the product context. If any feature is too vague to score, ask one clarifying question or state an assumption.
2. **Estimate each input for every feature:**
   - **Reach:** number of users or events affected per time period (use the supplied numbers first).
   - **Impact:** effect per user on the 0.25 (minimal) / 0.5 (low) / 1 (medium) / 2 (high) / 3 (massive) scale.
   - **Confidence:** 0-100%, reflecting how sure you are in the Reach and Impact estimates. Keep confidence separate from impact and lower it for untested assumptions.
   - **Effort:** person-months including design, engineering, testing, and launch.
3. **Calculate and show work:** RICE = (Reach x Impact x Confidence) / Effort. Use supplied values exactly; do not silently replace them.
4. **Rank and sanity-check.** Present the ranked table. Flag the estimates that most change the ranking (sensitivity), dependencies, and strategic factors RICE misses (for example enterprise deal value behind SSO) without silently overriding the scores.
5. **Recommend the next bet.** Name the top item or items and suggest how to validate low-confidence assumptions.

## Output Format

A table with Feature | Reach | Impact | Confidence | Effort | RICE score, followed by ranking, assumptions, sensitivity, strategic caveats, and a recommended next bet.

Use [references/template.md](references/template.md) as the default structure.

## Best Practices

- Gather data on current user behavior before estimating Reach
- Base Impact on user research and pain point severity
- Be honest about Confidence levels - lower confidence for assumptions
- Include design, development, and testing time in Effort estimates
- Revisit estimates after initial discovery work
- Consider dependencies between features

## Guardrails

- Do not invent reach, impact, confidence, or effort numbers; mark them as assumptions and show what would change the score.
- Do not let strategic factors silently override the RICE math; call them out explicitly as overrides to discuss.

## Example

**Input:** Five features (notifications, dark mode, API access, mobile app, analytics dashboard) with rough user counts.
**Output:** RICE scores calculated for each, the arithmetic shown, a ranked list with reasoning, recommendations on which to prioritize, and suggestions for validating assumptions on low-confidence items.

See [references/example.md](references/example.md) for a synthetic worked example.

## Checklist
- [ ] Every section in Output Format is complete
- [ ] Facts, assumptions, and open questions are labeled
- [ ] No metrics, quotes, dates, or customer data were invented
- [ ] Next step or handoff is clear

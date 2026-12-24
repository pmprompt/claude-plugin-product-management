# Feature Prioritization Template

> Replace every [bracket]. Label each score as supplied or assumed. Show the RICE arithmetic.

## Context

- Product: [product and stage]
- Planning horizon: [quarter or period]
- Source of Reach and Effort inputs: [analytics, interviews, engineering estimate]

## RICE Scores

| Feature | Reach | Impact | Confidence | Effort | RICE score |
|---|---|---|---|---|---|
| [feature 1] | [n users/period] | [0.25 / 0.5 / 1 / 2 / 3] | [x%] | [person-months] | [score] |
| [feature 2] | [n] | [scale] | [x%] | [pm] | [score] |
| [feature 3] | [n] | [scale] | [x%] | [pm] | [score] |
| [feature 4] | [n] | [scale] | [x%] | [pm] | [score] |

## Calculations

- [Feature 1]: RICE = ([Reach] × [Impact] × [Confidence]) / [Effort] = [score]
- [Feature 2]: RICE = ([Reach] × [Impact] × [Confidence]) / [Effort] = [score]

## Ranking

1. [Feature] — [score] — [one-line reason]
2. [Feature] — [score] — [reason]
3. [Feature] — [score] — [reason]

## Assumptions

- [Feature and input]: [value] is assumed because [reason]; impact if wrong: [direction].
- Open questions: [question]

## Sensitivity

- Ranking is most sensitive to: [input] for [feature] — if it changes to [value], [feature] moves to [rank].
- Low-confidence items: [feature] — validate by [method].

## Strategic Caveats (RICE misses)

- [Factor, e.g. enterprise deal value behind SSO] — discuss as a possible override, do not silently change scores.
- Dependencies: [feature] blocks [feature].

## Recommended Next Bet

- Build next: [feature] — because [rank and rationale].
- Validate first: [assumption] via [experiment or research] before committing Effort.

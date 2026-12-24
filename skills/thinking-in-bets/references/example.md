# Thinking in Bets — Synthetic Example

Synthetic example; all names, numbers, dates, and claims are placeholders.

**Input:** "We shipped a new onboarding flow and activation dropped. The team says the decision was wrong. Review it."

**Output:**

# Decision review: [new onboarding flow]
Date of decision: [placeholder] · Reviewer: [placeholder] · Decision owner: [placeholder]

## 1. Decision statement
- What was decided: [replace the onboarding flow with a shorter variant]
- Decision-maker: [role placeholder]
- Stakes: medium — [activation for new signups was at risk]

## 2. Information available at the time
- Known then: [user testing favored the shorter flow]
- Unknown then: [whether the drop would persist beyond the first week]
- Assumptions made then: [shorter flow would reduce setup confusion]
- Base rates or references used: [none supplied — mark unknown]

## 3. Options and probabilities
| Option | Probability assigned | Rationale at the time |
|---|---|---|
| [new shorter flow] | [placeholder %] | [user testing signal] |
| [keep existing flow and iterate] | [placeholder %] | [lower upside, lower risk] |

## 4. What actually happened
- Outcome: [activation dropped — placeholder metric, not supplied]
- Compared with expected distribution: [unexpected direction]

## 5. Luck vs skill
- Within control: [flow design, rollout plan, follow-up instrumentation]
- Outside control: [seasonality, traffic mix, unrelated release]
- Resulting check: yes — the team is treating a bad outcome as proof of a bad decision
- Other outcomes that could plausibly have happened: [the sample was small, so a flat or positive result was also plausible]

## 6. Process improvements
- Add a pre-registered success metric and evaluation window before rollout
- Run a premortem on rollout risks and unrelated concurrent changes
- Log the decision and predicted probabilities in a decision journal

---

# Bet memo: [roll forward or revert]
## Options and probabilities
| Option | Probability of success | Upside if right | Cost if wrong |
|---|---|---|---|
| [revert and retest with an A/B test] | [placeholder] | [restores baseline while learning] | [delay] |
| [keep flow and watch another cycle] | [placeholder] | [possible recovery] | [more lost activation] |

## Expected value
[Calculation to be filled with the team's own estimates; no numbers supplied.]

## Kill criteria
- [Activation stays below baseline after the next measurement window]
- [Check-in at the scheduled review date]

## Open questions
- Was the drop real or noise? — [data owner]
- Did any unrelated release ship in the same window? — [eng lead]

## Next step
Run a trustworthy experiment with a pre-registered metric before deciding again.

# Metrics Review — Synthetic Example

Synthetic example; all names, numbers, and dates are placeholders.

**Input:** Weekly review. Activation rate (definition: completed onboarding within 7 days of signup) fell from 42% to 36% week over week. A new onboarding checklist launched Monday. Signups were flat at 5,000/week.

## Summary
Activation dropped 6 points week over week while signups stayed flat. The timing aligns with the new onboarding checklist, but the data does not establish causation; check step-level completion and tracking before changing the rollout.

## Metric scorecard
| Metric | Current | Previous | Change | Target | Status |
|---|---|---|---|---|---|
| Activation (7-day onboarding complete) | 36% | 42% | -6 pts | 45% | At risk |
| Signups | 5,000 | 5,000 | 0% | 5,000 | On track |
| Day-30 retention | 28% | 29% | -1 pt | Not supplied | Unknown |

## Trend analysis
- **Activation:** Dropped 6 points in the week the checklist launched. Hypothesis: one or more checklist steps block completion, or the event name changed with the release. Check step-level drop-off and instrumented event counts before attributing the drop to the new UX.

## Bright spots
- Signups held steady, so traffic is not driving the drop.

## Risks and concerns
- Day-30 retention is slightly down; too early to attribute to the checklist.

## Data quality and caveats
- Week-over-week comparison only; no same-period-last-quarter data supplied.
- Confirm the activation event definition did not change with the release.

## Recommended actions
| Action | Owner | Why | Next check |
|---|---|---|---|
| Pull step-level checklist drop-off and compare event volume | Data (suggested) | Distinguish behavior change from tracking break | Before next review |
| Hold checklist rollout to 50% until confirmed | PM (suggested) | Limit downside while investigating | Next review |

## Open questions
- Did the checklist release change the activation event or its trigger?

## Proposed dashboard or tracker updates
None proposed.

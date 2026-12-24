# Feature Prioritization Example

Synthetic example; all names, numbers, dates, and claims are placeholders.

**Input:** "Rank three placeholder features for a B2B app: (1) Notifications — reach 2,000 users/month, impact medium, confidence 80%, effort 1.5 person-months. (2) Dark mode — reach 900, impact low, confidence 70%, effort 0.5. (3) API access — reach 150, impact high, confidence 50%, effort 3."

**Output:**

## Context

- Product: placeholder B2B app, growth stage.
- Inputs: reach counts supplied by requester; impact and confidence assumptions unless stated.

## RICE Scores

| Feature | Reach | Impact | Confidence | Effort | RICE score |
|---|---|---|---|---|---|
| Notifications | 2,000 | 1 (medium) | 80% | 1.5 | 1,067 |
| Dark mode | 900 | 0.5 (low) | 70% | 0.5 | 630 |
| API access | 150 | 2 (high) | 50% | 3 | 50 |

## Calculations

- Notifications: (2,000 × 1 × 0.8) / 1.5 = 1,067
- Dark mode: (900 × 0.5 × 0.7) / 0.5 = 630
- API access: (150 × 2 × 0.5) / 3 = 50

## Ranking

1. Notifications — 1,067 — broad reach with low effort.
2. Dark mode — 630 — small effort and decent reach.
3. API access — 50 — high impact per user but narrow reach and low confidence.

## Assumptions

- Impact scores are assumed from requester descriptions; confirm with user research.
- Reach for Notifications counts eligible users/month from requester.
- API access confidence is low because demand is untested.

## Sensitivity

- Notifications stays first unless Reach drops below [threshold] or Effort doubles.
- Dark mode moves above Notifications if its Reach exceeds [threshold].
- Lowest-confidence item: API access — validate demand with [interviews] before effort.

## Strategic Caveats (RICE misses)

- API access may unlock enterprise deals not captured in Reach; raise as a possible override for discussion.
- Dark mode may be a retention factor not reflected in per-user Impact.

## Recommended Next Bet

- Build next: Notifications — top score and short effort.
- Validate first: API access demand via [5 customer interviews] before scheduling work.

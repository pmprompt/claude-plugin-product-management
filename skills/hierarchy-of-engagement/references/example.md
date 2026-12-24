# Hierarchy of Engagement Example

Synthetic example; all names, numbers, dates, and claims are placeholders.

**Input:** "We run a placeholder habit-tracking app. Users log workouts but many stop after a few weeks. Apply the Hierarchy of Engagement and suggest experiments."

**Output:**

## Product Context

- Product: placeholder consumer habit-tracking app.
- Core value: users see their fitness consistency over time.
- Retention baseline: unknown — instrument before judging.

## Level 1 — Core Action

- Core action: logging a completed workout.
- North Star metric: weekly active loggers — users who log at least one workout per week.
- Reason for the user: a clear streak and progress summary.

## Level 2 — Accruing Benefits

- Accrued benefit: workout history, personal records, and progress charts.
- Visible on: profile history and weekly summary screen.
- Return trigger: streak reminder and progress comparison.

## Level 3 — Mounting Loss

- User would lose: workout history and streaks.
- Switching-cost feature: exportable history plus yearly recap.
- Self-perpetuation: friends can follow progress (social accountability).

## Experiments by Level

| Level | Mechanism | Proposed change | Metric | Experiment |
|---|---|---|---|---|
| Core action | Reduce friction | One-tap "log same workout" | Weekly active loggers | A/B test prompt placement |
| Accruing benefits | Make history visible | Weekly progress card | Return rate after week 2 | Holdout test |
| Mounting loss | Show accumulated value | "Your year in workouts" recap | 4-week retention | Cohort launch test |

## Dark-Pattern Check

- Avoid: fake urgency or guilt notifications to prevent churn.
- Justification: history and streaks are user-owned value they chose to build.

## Recommendation

- Core action: logging a completed workout.
- North Star metric: weekly active loggers.
- First experiment: one-tap repeat logging, measured by weekly active loggers.

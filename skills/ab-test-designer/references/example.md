# A/B Test Design Example

Synthetic example; all names, numbers, dates, and claims are placeholders.

**Input:** "Should we change our checkout button from 'Continue' to 'Pay now'? Baseline checkout conversion is 3.1%, we get about 40,000 weekly sessions, and I want to detect a 10% relative lift."

**Output:**

## Hypothesis

- Baseline: placeholder baseline of 3.1% checkout conversion among eligible sessions (supplied).
- Change: relabel the final checkout button from "Continue" to "Pay now".
- Expected effect: an increase of at least 10% relative (about 0.31 pp) in checkout conversion.
- Rationale: a clearer label may reduce hesitation at payment.

## Metrics

- Primary metric: checkout conversion — completed orders / eligible checkout sessions.
- Secondary: payment-form error rate.
- Guardrails: refund rate, support contacts per order, average order value, page latency.
- Randomization unit: session. Eligible population: first-time and returning shoppers who reach checkout.

## Sample Size and Duration

- Baseline rate: 3.1% (supplied). MDE: 10% relative (assumed from request).
- Alpha: 0.05 two-sided. Power: 0.80.
- Required per variant: [calculate with a standard power tool] | Total: [calculate].
- Calculation: [show formula and arithmetic from the power tool].
- Expected traffic: 40,000 sessions/week (supplied).
- Minimum runtime: whole weeks needed to reach the required sample; at least 2 full weeks.
- Planned start: [date] | Planned end: [date].

## Variants

- Control (A): current "Continue" button.
- Variant (B): "Pay now" button; nothing else changes.
- Additional variants: none.

## Risks and Guardrails

- Risk of confusing "Pay now" as immediate charge → monitor payment-form abandonment.
- Edge cases: express-checkout sessions excluded.

## Analysis Plan and Decision Criteria

- Significance: 0.05 two-sided.
- Stopping rule: run to planned end; early stop only on a documented guardrail breach.
- SRM check: confirm observed split matches the planned 50/50 split before interpreting.
- Segment cuts: pre-register mobile vs desktop only if sample supports it.
- Ship if: primary metric lifts at threshold with guardrails intact.
- Do not ship if: primary metric is flat or negative or a guardrail breaches.
- Inconclusive if: trend is positive but underpowered; document next test.

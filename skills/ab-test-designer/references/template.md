# A/B Test Design Template

> Replace every [bracket]. Label each number as supplied or assumed before launch.

## Hypothesis

- Baseline: [current primary-metric rate] among [eligible population]
- Change: [specific variant B change]
- Expected effect: [direction] of at least [MDE, e.g. X pp or X% relative]
- Rationale: [why the change should move the metric]

## Metrics

- Primary metric: [single metric] — defined as [numerator] / [denominator]

| Type | Metric | Definition | Guardrail threshold |
|---|---|---|---|
| Secondary | [metric] | [definition] | — |
| Guardrail | [metric] | [definition] | [alert if ...] |

- Randomization unit: [user / session / account]
- Eligible population: [who is included and excluded]

## Sample Size and Duration

- Baseline rate: [x%] (supplied / assumed)
- Minimum detectable effect: [x% relative or pp]
- Alpha: [0.05, two-sided] | Power: [0.80]
- Required sample per variant: [n] | Total: [n]
- Calculation: [show formula, inputs, and arithmetic]
- Expected traffic: [n per week]
- Minimum runtime: [n full weeks]
- Planned start: [date] | Planned end: [date]

## Variants

- Control (A): [current experience]
- Variant (B): [single change]
- Additional variants: [none, or list and justify]

## Risks and Guardrails

- [Risk] → mitigation: [guardrail, alert, or rollback plan]
- Edge cases: [segments or states to exclude or watch]

## Analysis Plan and Decision Criteria

- Significance threshold: [alpha]
- Stopping rule: [run to planned end; early stop only if ...]
- SRM check: [expected split, method, and action if it fails]
- Pre-registered segment cuts: [list or none]
- Ship if: [primary metric result and guardrails pass]
- Do not ship if: [negative result or guardrail breach]
- Inconclusive if: [criteria and next test]

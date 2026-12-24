---
name: ab-test-designer
description: "Designs rigorous A/B tests with a falsifiable hypothesis, one primary metric, sample size, guardrails, and a pre-registered decision rule. Use when planning, sizing, or reviewing an A/B test."
argument-hint: "[feature/change to test]"
---

# A/B Test Designer

## When to Use

- Testing a new feature or design variation
- Validating a hypothesis before full rollout
- Optimizing conversion rates or key metrics
- Choosing between multiple design approaches
- Need to make a data-driven decision on a change

## When Not to Use

- Low-traffic or pre-launch questions where an A/B test is impractical — use `trustworthy-experiments` for pretotypes and other cheap tests
- Interpreting a suspicious or invalid result — use `trustworthy-experiments`

## Related Skills

Use `trustworthy-experiments` when interpreting results, checking validity, or handling SRM or peeking problems.

## Process

1. **Write a falsifiable hypothesis.** State the current baseline, the proposed change, the expected direction and effect size, and the reason it should work. A hypothesis that cannot fail is not ready to test.
2. **Choose one primary metric.** Pick the single metric that proves or disproves the hypothesis. Add secondary metrics and guardrail metrics (revenue, errors, refunds, support contacts, latency). Define the unit of randomization and the eligible population.
3. **Size the test explicitly.** Use the baseline rate, the minimum detectable effect (MDE), two-sided alpha (typically 0.05), and power (typically 0.80). Show the inputs and arithmetic. If the user did not give an MDE or baseline, mark it as an assumption or ask for it.
4. **Set duration in whole weekly cycles.** Cover at least one full week (and a full business cycle where relevant) to account for day-of-week effects; extend until the required sample size is reached. State any minimum runtime.
5. **Define variants and controls.** Describe control (A) and variant (B), plus additional variants only if needed. Avoid running more variants than the analysis can support.
6. **Pre-register the analysis plan.** Fix the significance threshold, stopping rules (only documented early-stop rules such as sequential testing or a safety guardrail), segment cuts if any, and decision criteria before launch. Check the split for sample ratio mismatch (SRM) before interpreting results.
7. **State risks and what would change your mind.** List negative impacts, guardrails, and any edge cases.

## Output Format

Hypothesis, primary metric, secondary and guardrail metrics, sample size and duration with calculation, control and variant definitions, risks, analysis plan, and decision criteria.

Use [references/template.md](references/template.md) as the default structure.

## Best Practices

- Start with a clear, falsifiable hypothesis
- Choose one primary metric to avoid multiple comparison issues
- Calculate sample size upfront based on expected effect size
- Run tests for full weekly cycles to account for day-of-week effects
- Set a minimum test duration (usually 1-2 weeks)
- Define success criteria before running the test
- Monitor guardrail metrics (revenue, errors, performance)

## Guardrails

- Do not invent baselines, traffic, or MDE; label assumptions clearly.
- Never accept a result that stopped early on a peek or failed an SRM check at face value.
- Do not run more variants or segment cuts than the sample can support.

## Example

**Input:** Changing a checkout button from "Continue" to "Pay now" with a 3.1% baseline conversion and about 40,000 weekly sessions.

**Output:** Hypothesis that the clearer label raises checkout conversion; primary metric checkout conversion; guardrails refunds, support contacts, and AOV; sample size from the stated baseline and a chosen MDE; duration in full weeks; control/variant definitions; pre-registered significance threshold and decision criteria.

Use the `trustworthy-experiments` skill when you also need to interpret results, check validity, or redesign around SRM or peeking problems.

See [references/example.md](references/example.md) for a synthetic worked example.

## Checklist
- [ ] Every section in Output Format is complete
- [ ] Facts, assumptions, and open questions are labeled
- [ ] No metrics, quotes, dates, or customer data were invented
- [ ] Next step or handoff is clear

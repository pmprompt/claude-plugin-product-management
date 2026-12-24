---
name: trustworthy-experiments
description: "Designs, runs, and interprets trustworthy controlled experiments using OEC, guardrails, sample size, pre-registration, SRM checks, and Twyman's Law. Use for experiment design, validity checks, or suspicious A/B results."
---

# Trustworthy Experiments

## When to Use

Use Trustworthy Experiments when you need to:

- **Design an A/B test** that will produce valid, actionable results
- **Determine sample size and runtime** for statistical power
- **Validate experiment results** before making ship/no-ship decisions
- **Build an experimentation culture** at your company
- **Choose metrics (OEC)** that balance short-term gains with long-term value
- **Diagnose why results look suspicious** (Twyman's Law)
- **Speed up experimentation** without sacrificing validity

## When Not to Use

Don't use controlled experiments when:

- **You don't have enough users** — Need tens of thousands minimum
- **The decision is one-time** — Can't A/B test mergers or acquisitions
- **There's no real user choice** — Employer-mandated software
- **You need immediate decisions** — Experiments need time
- **The metric can't be measured** — No experiment without observable outcomes

## Related Skills

Use `ab-test-designer` for a focused A/B test design, and `ai-ship-bar` for offline AI feature quality bars.

## Process

1. **State the decision and the assumption.** Write the decision this test informs and the riskiest assumption (Value, Usability, Viability, or Feasibility). If the product is pre-launch or traffic is too low for a reliable A/B test, choose a cheap pretotype (landing page, fake door, concierge, wizard-of-oz, pre-order, prototype test). Rank assumptions by impact x risk.
2. **Pick the OEC and guardrails before launch.** Choose one Overall Evaluation Criterion, secondary metrics, and guardrail metrics (revenue, latency, crashes, refunds, churn). Define the unit of randomization and the eligible population.
3. **Size the test.** Use the baseline rate, the smallest meaningful effect (MDE), a two-sided alpha (typically 0.05), and power (typically 0.80). Report the sample size per variant, the implied runtime in whole weekly cycles, and the traffic assumption. Show the inputs and the calculation; never hand-wave a sample size.
4. **Pre-register the analysis.** Decide the significance threshold, stopping rules, segments, and ship/no-ship criteria in writing before launch. Do not peek or stop on significance. If peeking is required, use a method designed for it (sequential testing or fixed-horizon alpha spending).
5. **Run validity checks.** Test the 50/50 split for a sample ratio mismatch (SRM), verify exposure and logging, check for novelty and primacy effects, seasonality, multiple comparisons, and whether treatment contaminated control (SUTVA).
6. **Interpret against Twyman's Law.** Flag any surprisingly large or too-good-to-be-true result and investigate SRM, bots, outliers, or instrumentation first. Consider an A/A test or holdout when platform data is suspect. Separate statistical significance from practical significance.
7. **Make the call.** Recommend ship, no-ship, or rerun with the metric movement, caveats, and next step.

## Output Format

Return: **Decision and assumption**, **Experiment design** (unit, population, variants), **Metrics** (OEC, secondary, guardrails), **Sample size and duration** (inputs and calculation), **Pre-registered analysis plan**, **Risks and validity checks**, **Result interpretation** (when data is supplied), and **Recommendation**. Use [references/template.md](references/template.md) as the default structure.

## Guardrails

- Show the arithmetic behind sample sizes and p-values; do not invent baselines, conversion rates, or traffic. Ask for them or mark them unknown.
- If the user supplies a result with an SRM, peeking, or early stop, do not accept it at face value.
- Confidence intervals and practical impact matter more than a p-value alone.

## Example

See [references/example.md](references/example.md) for a synthetic worked example.

## Checklist
- [ ] Every section in Output Format is complete
- [ ] Facts, assumptions, and open questions are labeled
- [ ] No metrics, quotes, dates, or customer data were invented
- [ ] Next step or handoff is clear

## Background and Further Reading

See [references/background.md](references/background.md) for the framework overview, attribution sources, and further reading.

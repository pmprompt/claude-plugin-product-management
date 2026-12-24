# Trustworthy Experiments Template

```markdown
# Experiment design: [experiment name]
Owner: [name] · Status: [draft / pre-registered / running / analyzed] · Date: [date]

## 1. Decision and assumption
- Decision this test informs: [ship / no-ship / which variant]
- Riskiest assumption: [Value / Usability / Viability / Feasibility — one sentence]
- If traffic is too low for an A/B test: [pretotype chosen, or "not applicable"]

## 2. Experiment design
- Unit of randomization: [user / account / session]
- Eligible population: [who is included and excluded]
- Variants: [control and treatment, described plainly]
- Duration: [whole weekly cycles — derived from section 4]

## 3. Metrics
- **OEC:** [one primary metric, with definition]
- **Secondary:** [metrics that explain the movement]
- **Guardrails:** [revenue, latency, crashes, refunds, churn — with limits]

## 4. Sample size and duration
| Input | Value |
|---|---|
| Baseline rate | [supplied value, or unknown] |
| Minimum detectable effect (MDE) | [supplied value, or unknown] |
| Two-sided alpha | [typically 0.05] |
| Power | [typically 0.80] |
| Traffic per week | [supplied value, or unknown] |

- Calculation: [show the formula and arithmetic; do not hand-wave]
- Sample size per variant: [result, or "cannot compute without inputs"]
- Runtime: [n whole weekly cycles]

## 5. Pre-registered analysis plan
- Significance threshold: [value]
- Stopping rule: [fixed horizon; no peeking unless sequential method named]
- Segments: [pre-declared only]
- Ship / no-ship criteria: [written before launch]

## 6. Risks and validity checks
| Check | Planned test | Status |
|---|---|---|
| Sample ratio mismatch (SRM) | [chi-square on 50/50 split] | [pending / passed / failed] |
| Exposure and logging | [verify assignment and events] | [pending] |
| Novelty / primacy | [compare early vs late window] | [pending] |
| Seasonality and multiple comparisons | [review] | [pending] |
| Control contamination (SUTVA) | [check] | [pending] |

## 7. Result interpretation
[Populate only when data is supplied. Report CIs and practical impact, not p-values alone; flag any too-good-to-be-true result for Twyman's Law investigation.]

## 8. Recommendation
- Call: [ship / no-ship / rerun]
- Metric movement and caveats: [fill from section 7]
- Next step: [action and owner]
```

Never invent baselines, conversion rates, or traffic. Mark unknown inputs as `[unknown]` and ask for them.

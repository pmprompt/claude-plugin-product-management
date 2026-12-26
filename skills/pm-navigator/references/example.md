# PM Navigator — Synthetic Example

Synthetic example; all names and details are placeholders.

**Input:** "We have a shipped onboarding flow but activation is flat. I don't know whether to run an experiment, talk to users, or change the roadmap."

# Route

**Situation:** Activation is flat after shipping an onboarding flow; the user is deciding between research, experiments, or roadmap changes.
**Stage:** Discovery / diagnosis

## Recommended next skill
`metrics-review` — first separate a real activation drop from a tracking or definition issue, then decide whether to investigate with users or run a test.

## First prompt
```text
Review our activation metrics for the last 8 weeks. Activation definition: [paste definition]. Current rate: [paste]. Previous period: [paste]. Recent changes: new onboarding flow launched [date]. Identify data-quality issues and the most likely explanations to check.
```

## Expected output
- Metric scorecard with data-quality caveats and recommended next checks

## What the skill will ask for
- Activation definition, time window, baseline/target, recent launches, and any segment breakdown

## Connector needed (optional)
- `~~product analytics` if you want the skill to pull metrics directly. See `CONNECTORS.md` in the plugin repository.

## Next step after that
- `trustworthy-experiments` if a specific change is worth testing; `jobs-to-be-done` or `opportunity-solution-trees` if the data points to a user problem

## Alternatives
- `opportunity-solution-trees` — if you already know activation is blocked by a customer problem and want to map solutions

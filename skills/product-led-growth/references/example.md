# Product-Led Growth — Example

Synthetic example; all names, numbers, dates, and claims are placeholders.

**Input:** "We sell a project tracking tool to small teams. Should we add a free tier? We have no usage data yet."

**Output:**

## Context

- **Product:** [ExampleTrack], project tracking for small teams
- **Current motion:** sales-led with monthly demos
- **Segment and buyer:** team leads use it; operations managers pay
- **Time to value:** a user can create and share a project in one session

## PLG Fit Verdict

- **Verdict:** Hybrid (self-serve entry, sales-assisted expansion)
- **Reasoning:** time to value is short and individuals can get value alone, but larger teams need onboarding.
- **Open questions:** willingness to pay at lower tiers; support cost per free user.

## Motion Comparison

| Option | Pros | Cons | Key assumption |
| --- | --- | --- | --- |
| Freemium | Broad reach, low friction | Free-user support cost | Free users convert with team growth |
| Free trial | Clear deadline to convert | Users may skip setup | 14 days is enough to reach the aha moment |
| Reverse trial | Full value upfront | Harder to message | Paid features drive urgency |

- **Recommendation:** Free trial as the first experiment.
- **Data that would change it:** if trials show low activation or high support load, test a limited freemium tier instead.

## Activation Definition

- **Aha moment:** a user shares a live project with at least one teammate.
- **Core action:** create a project and invite a teammate.
- **Activation metric:** share action within 7 days of signup.
- **Onboarding path:** signup → create sample project → invite teammate → first task.

## Free-Tier Limits

- **Feature gates:** reporting and automations are paid.
- **Usage caps:** proposed cap on active projects [value to validate].
- **Seat limits:** single-user on free; team features on paid.
- **Time limits:** trial length [14 days, to validate].

## PQLs and Sales Handoff

- **Signals:** multiple active projects, invites, paid-feature visits.
- **Scoring:** [thresholds to be set from early data].
- **Routing:** to sales only after a team has activated, not at signup.
- **Timing guardrail:** no outreach before the core action is completed.

## Metrics and Experiments

- **Acquisition:** trial signups by channel.
- **Activation:** share action within 7 days.
- **Conversion:** trial-to-paid rate.
- **Retention / expansion:** team seats and expansion after month 3.
- **Payback:** [calculate after cost data is available].
- **Experiments:** test trial length and invite prompts.

## Assumptions and Open Questions

- **Assumptions:** users can reach value without sales; ops managers will pay for team features.
- **Open questions:** support cost per free user; pricing floor.

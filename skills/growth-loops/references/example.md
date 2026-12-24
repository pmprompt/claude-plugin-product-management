# Growth Loop Design Example

Synthetic example; all names, numbers, dates, and claims are placeholders.

**Input:** "We sell a placeholder team planning tool. Paid ads are getting expensive. Design viral and content loops we could test."

**Output:**

## Linear Alternative Being Replaced

- Current funnel: paid ads → signup → trial → paid plan.
- Why it does not compound: traffic stops when spend stops (assumption).

## Loop Diagram

Template: Shared plan → Teammate invited → Teammate views plan → Teammate creates account and invites others
- Input: a new team starting a plan.
- Action: owner shares a plan link.
- Output: a viewable plan with an invite prompt.
- Re-entry: invited teammate signs up and shares their own plan.

## Candidate Loops

| Loop type | Input | Action | Output | Re-entry | Fit | Bottleneck |
|---|---|---|---|---|---|---|
| Collaboration | New team | Share plan link | Shared plan view | Invitee signs up | Strong | Viewer-to-signup step (assumed) |
| Content/SEO | Templates | Publish template page | Public page | Search visitor starts plan | Medium | Template creation |
| Viral (invite incentive) | Existing user | Send invite | Invite landing page | Invitee joins | Weak/untested | Incentive appeal |
| UGC | Teams | Publish public planning examples | Public gallery | Visitor opens example | Weak | Moderation |

## Loop Metrics

- Cycle time: share → invitee signup — [measure; unknown]
- Amplification: invites sent per active team — [measure; unknown]
- Participant retention: invitee activation rate — [measure; unknown]
- Bottleneck: invitee signup step (assumed; verify with funnel data)

## Fit Check

- Matches existing behavior: teams already share plan links in chat (assumption to verify).
- Matches business model: per-seat pricing rewards more teammates.
- Rejected: invite incentive — users may not want to spam coworkers.

## First Investment Recommendation

- Invest first in: collaboration loop — aligns with per-seat model and existing sharing behavior.
- Experiment: add invite prompt on shared plan view; measure invite-sent and invitee-signup rates.
- Instrument: share_plan, invite_sent, invitee_viewed, invitee_signed_up events.

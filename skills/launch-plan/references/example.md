# Launch Plan — Synthetic Example

Synthetic example; all names, numbers, and dates are placeholders.

**Input:** "Launch SSO for enterprise customers next month. We have 12 accounts waiting. Support has no docs yet. Marketing wants a blog post."

## Summary
Launch SSO in a limited beta for the 12 waiting enterprise accounts, then move to general availability after identity-provider edge cases are verified. Marketing and support readiness are not complete, so external announcement timing is still open.

## Goals and audience
- Primary goal: enable SSO for the 12 at-risk enterprise accounts and confirm setup works.
- Primary audience: enterprise admins and IT.
- Out of scope: self-serve SSO for smaller plans, SCIM provisioning.

## Positioning and message
- Problem solved: enterprise IT requires centralized authentication before rollout.
- Differentiated value: verified with enterprise security teams (placeholder claim; needs customer evidence before external use).
- Primary message: "Give enterprise teams centralized sign-in without changing their workflow."
- Open positioning questions: Is SCIM required for the target accounts?

## Rollout phases
| Phase | Audience | Entry criteria | Exit criteria | Status |
|---|---|---|---|---|
| Internal dogfood | Internal workspace | SSO configured in staging | 5 successful logins | Ready |
| Limited beta | 12 waiting accounts | Docs draft; support path defined | 10 accounts configured; no P1 bugs | Blocked on docs/support |
| GA | All eligible enterprise plans | Beta exit criteria; pricing approved | Support volume stable | Not scheduled |

## Readiness checklist
| Area | Item | Status | Owner | Notes |
|---|---|---|---|---|
| Product / QA | SSO role mapping verified | Ready | Eng (supplied) | |
| Docs | Setup guide and troubleshooting | Blocked | Unassigned | No docs yet (supplied) |
| Support | Macros and escalation path | Blocked | Support | Needs training |
| Billing / pricing | SSO included in Enterprise plan | Unknown | Unassigned | Confirm entitlement |
| Analytics | SSO setup success rate | Unknown | Unassigned | Instrument events |
| Communications | Blog post and customer email | Draft needed | Marketing | Don't publish until GA criteria met |

## Metrics and instrumentation
- Leading: invites sent, SSO configurations completed, time to first successful login.
- Lagging: enterprise activation and retention; targets not supplied.
- Stop criteria: any account locked out due to SSO configuration error.

## Risks and blockers
- Docs and support readiness block beta expansion.
- Billing entitlement unclear; could cause access errors.

## Decisions needed and open questions
- Confirm whether pricing includes SSO for all Enterprise plans.
- Decide beta expansion criteria and owner.

## Post-launch review
- Review setup success and support tickets after each beta cohort; collect admin feedback.

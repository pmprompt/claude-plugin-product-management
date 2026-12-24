# Roadmap Update — Synthetic Example

Synthetic example; all names, numbers, and dates are placeholders.

**Input:** "Add SSO to the roadmap next quarter. We have 12 enterprise deals waiting and one engineer on auth."

**Output:**

## Summary
SSO moves to Now based on 12 at-risk enterprise deals and one available auth engineer. Mobile offline mode moves from Now to Next to protect SSO; the Q3 launch date is still an unconfirmed proposal.

## Now
| Item | Outcome / why now | Status | Timeframe | Owner | Dependencies |
|---|---|---|---|---|---|
| SSO for enterprise | Unblock 12 at-risk deals | In progress | Current quarter | Auth team (supplied) | Billing role mapping |
| Audit log export | Enterprise security review | In progress | Current quarter | Platform | Log schema |

## Next
| Item | Outcome / why now | Status | Timeframe | Owner | Dependencies |
|---|---|---|---|---|---|
| Mobile offline mode | Retention for field users | Not started | Next quarter | Unassigned | Sync conflict design |

## Later
| Item | Outcome / why now | Status | Timeframe | Owner | Dependencies |
|---|---|---|---|---|---|
| Usage-based billing | Expansion revenue | Idea | No date | Unassigned | Pricing validation |

## Change log
| Item | Change | Reason | Displaced or affected work |
|---|---|---|---|
| SSO | Moved from Next to Now | 12 at-risk deals | Mobile offline mode moves to Next |
| Mobile offline mode | Moved from Now to Next | One auth engineer limit | None named yet |

## Risks and dependencies
- Billing role mapping blocks SSO provisioning until resolved.
- Moving offline mode may disappoint field users; validate impact before announcing.

## Decisions needed
- Confirm whether audit log export stays in Now given the capacity limit.

## Proposed tracker updates
- Move SSO project to "Now"; move Mobile offline mode to "Next". Not applied until confirmed.

## Assumptions and missing data
- Capacity is one engineer on auth; no sprint velocity supplied.
- "Next quarter" is relative; no calendar dates invented.

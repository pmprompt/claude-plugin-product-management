# Sprint Planning — Synthetic Example

Synthetic example; all names, numbers, and dates are placeholders.

**Input:** Two-week sprint. Team of three: one engineer on PTO for three days. Backlog has SSO role mapping (8 pts, ready), audit log export (5 pts, needs acceptance criteria), and dashboard redesign (13 pts, no estimate). Carryover: two points of SSO tests.

## Sprint goal
Ship SSO role mapping to staging and finish SSO test coverage so enterprise validation can start.

## Capacity
| Person | Available days | Allocation / notes | Source |
|---|---|---|---|
| Engineer A | 7 of 10 | 3 days PTO | Supplied |
| Engineer B | 10 of 10 | | Supplied |
| Engineer C | 10 of 10 | | Supplied |
| **Total** | **27 person-days** | No velocity supplied | |

## Sprint backlog
| Priority | Item | Estimate | Owner | Dependencies | Ready? |
|---|---|---|---|---|---|
| P0 | SSO role mapping | 8 pts | Engineer A | Billing role map | Yes |
| P0 | SSO test coverage | 2 pts | Engineer B | Role mapping | Carryover |
| P1 | Audit log export | 5 pts | Engineer C | None | Needs acceptance criteria |

Planned load: 15 pts across the team; buffer not calculable because no velocity was supplied.

## Carryover
| Item | Remaining work | Reason it carried over | In this sprint? |
|---|---|---|---|
| SSO tests | 2 pts | Scope cut last sprint | Yes |

## Risks and dependencies
- Billing role map is an external dependency; if it slips, SSO role mapping slips too.
- Audit log export should not be committed until acceptance criteria are written.

## Definition of done
- [ ] Acceptance criteria met
- [ ] Code reviewed and merged
- [ ] Tests passing
- [ ] PM sign-off

## Decisions needed and open questions
- Write acceptance criteria for audit log export before committing it.
- Confirm whether Engineer C can pick up audit log export after that.

## Proposed tracker updates
- Create sprint; move SSO role mapping, SSO tests, and audit log export (pending criteria) into the sprint. Not applied.

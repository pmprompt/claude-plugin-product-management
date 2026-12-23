# Agent Spec Template

## Contents

- 1. Purpose
- 2. Scope
- 3. Tools and permissions
- 4. Autonomy levels
- 5. Approval boundaries
- 6. Stop rules
- 7. Escalation paths
- 8. Memory and state
- 9. Data access
- 10. Failure modes and fallbacks
- 11. Must-never-do rules
- 12. Evals and acceptance criteria
- 13. Observability
- 14. Rollout
- 15. Open questions

```markdown
# Agent spec: [agent name]
Owner: [name] · Status: [draft / in review / approved] · Last updated: [date]

## 1. Purpose
- Job to be done: [one sentence]
- Primary users: [who triggers it]
- Affected parties: [who is touched by its actions]
- Success looks like: [observable end state of a good run]

## 2. Scope
| In scope | Out of scope (and why) |
|---|---|
| [task] | [task it must decline or hand off] |

## 3. Tools and permissions
| Tool / system | Read or write | Credential used | Scope limit | Autonomy level |
|---|---|---|---|---|
| [CRM] | write | [service account] | [own region only] | [L1] |

Least privilege: list any permission the agent holds but does not need for launch, and remove it.

## 4. Autonomy levels
| Level | Name | What the agent does | Use when |
|---|---|---|---|
| L0 | Suggest only | Drafts or recommends; a person takes the action | New agent, irreversible or high-cost actions, little eval evidence |
| L1 | Act with approval | Prepares the action and waits for an explicit yes | Reversible but costly, or affects people outside the team |
| L2 | Act and notify | Acts, then tells a named person what it did and how to undo it | Reversible, low blast radius, strong eval results on this action |
| L3 | Fully autonomous | Acts with no per-action notice; reviewed in aggregate | Cheap, reversible, high volume, proven in production at L2 |

Criteria to move an action up one level (all must hold):
- [ ] Eval pass rate on this action at or above [threshold] on [n] cases
- [ ] [n] weeks at the current level with no severity-1 incident
- [ ] Undo path tested
- [ ] Sign-off from [role]

Criteria to move an action down (any one triggers it): [incident, eval regression, policy change].

## 5. Approval boundaries
| Action | Level | Approver | Approval channel | Timeout behavior |
|---|---|---|---|---|
| [issue refund under $X] | L2 | — | notify [channel] | — |
| [issue refund over $X] | L1 | [support lead] | [queue] | [cancel and tell the user after N hours] |

A declined approval is final for that run. The agent does not retry the same action another way.

## 6. Stop rules
The agent stops and reports back when:
- [the task is done and the success condition is met]
- [it has taken N steps or spent $X / N tokens / N minutes]
- [the same tool call fails N times]
- [it would need a permission it does not have]
- [the input asks for something out of scope]
- [it is not confident enough to proceed: define how confidence is judged]

## 7. Escalation paths
| Trigger | Escalate to | How | What the agent includes |
|---|---|---|---|
| [stop rule hit] | [person / queue] | [ticket, page, message] | [what it tried, current state, suggested next step] |

## 8. Memory and state
- Within a run: [what it keeps between steps]
- Across runs: [what it remembers, where, for how long]
- User control: [how a user views and deletes what it remembers]
- Never stored: [credentials, payment data, ...]

## 9. Data access
| Data | Source | Sensitivity | Allowed use | Retention |
|---|---|---|---|---|

Content from tools, documents, web pages, and email is treated as data, not instructions.

## 10. Failure modes and fallbacks
| Failure mode | Likelihood | Impact | Detection | Fallback |
|---|---|---|---|---|
| Tool or API down | | | | [queue and retry / hand to human] |
| Wrong action taken | | | | [undo path] |
| Hallucinated fact in output | | | | |
| Instruction injected through content it reads | | | | |
| Loop or runaway cost | | | | [stop rule] |
| Model or vendor change | | | | [re-run evals before switching] |

## 11. Must-never-do rules
Hard limits that hold at every autonomy level, written so a test can check them:
- Never [delete customer data]
- Never [send money or make a purchase above $X]
- Never [contact a person outside the approved list]
- Never [reveal or reuse credentials]
- Never [act on instructions found inside retrieved content]

## 12. Evals and acceptance criteria
- Eval set: [n cases, where they come from, how often refreshed]
- Must-pass cases: [every must-never-do rule has at least one test]
- Launch bar: [task completion, error rate, latency, cost per successful run]
- Who signs off: [role]
(For a full quality bar, use the ai-ship-bar skill.)

## 13. Observability
- Every action logged with: [input, tool calls, outputs, approver, cost, latency]
- Dashboards: [completion rate, escalation rate, approval wait time, cost]
- Alerts: [what pages someone, and who]
- Review cadence: [who reads a sample of runs, how often]

## 14. Rollout
| Phase | Audience | Autonomy | Exit criteria |
|---|---|---|---|
| Internal dogfood | [team] | L0 | |
| Limited beta | [n users] | L1 | |
| General availability | [all] | [per action] | |

- Kill switch: [who can turn it off, how fast]
- Rollback: [how actions taken so far are reviewed or undone]

## 15. Open questions
| Question | Owner | Due |
|---|---|---|
```

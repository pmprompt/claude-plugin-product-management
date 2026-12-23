# Ship Bar Template

```markdown
# Ship bar: [feature name]
Owner: [PM] · Sign-off: [roles] · Status: [draft / agreed / passed / failed] · Date: [date]

## 1. Feature and risk
- What it does: [one sentence]
- Cost of a wrong result: [low / medium / high, and why]
- Worse error: [false positive / false negative, and why]

## 2. Definition of success (per request)
- Success: [...]
- Partial: [... counts / does not count]
- Failure: [...]
- Grading: [exact match / rubric / human / LLM grader validated on N human-graded cases]

## 3. Metrics and thresholds
EXAMPLE THRESHOLDS ONLY. Replace with numbers your team agrees on.

| Metric | Threshold (example) | Measured on | Blocks launch? | Owner |
|---|---|---|---|---|
| Task completion rate | ≥ 85% | golden set | yes | [PM] |
| Precision | ≥ 0.90 | items the feature flagged | yes | [DS] |
| Recall | ≥ 0.75 | all labeled positives in the golden set | no, needs exception | [DS] |
| Must-pass cases | 100% | must-pass set | yes | [PM + legal] |
| Refusal accuracy | ≥ 95% | adversarial set | yes | [PM] |
| p95 latency | ≤ 4 s end to end | load test | yes | [Eng] |
| Cost per successful request | ≤ $0.03 | golden set run | no, needs exception | [PM] |

## 4. Eval set
| Slice | Cases | Source | Labeled by | Last refreshed |
|---|---|---|---|---|
| Golden | [n] | [production sample, dates] | [2 reviewers] | |
| Adversarial | [n] | [written, red team] | | |
| Must-pass | [n] | [policy cases] | | |
| Hold-out | [n] | [held back from tuning] | | |

One case in the golden set = [x] percentage points.

## 5. Sign-off
| Role | Signs off on | Name | Date |
|---|---|---|---|
| PM | overall bar | | |
| Eng lead | latency, cost, reliability | | |
| [Legal / Trust] | must-pass set | | |

A missed blocking threshold ships only with a written exception from [role], with an expiry date. This exception rule does not apply to the must-pass set: a single safety, privacy, legal, or money must-pass failure blocks launch, with no exception.

## 6. Regression gates
- Re-run the full eval on: [model change, prompt change, retrieval change, tool change]
- Block the change if: [completion drops more than X points, any must-pass case fails, p95 rises more than Y%]
- Where results live: [link]

## 7. Post-launch monitoring
| Signal | Alert when (example) | Who is alerted | Action |
|---|---|---|---|
| Live completion or acceptance rate | drops [X] points week over week | [owner] | investigate, add cases |
| Human edit or undo rate | above [X]% | | |
| p95 latency | above [X] s for 15 min | [on-call] | |
| Cost per successful request | above [X] | | |
| User reports of harmful output | any | [owner + trust] | review within [N] hours |

- Human review sample: [n] live requests per [week], graded with the same rubric
- Rollback trigger: [condition], decided by [role]

## 8. Result
| Metric | Threshold | Result | Pass? |
|---|---|---|---|
Decision: [ship / ship with exception / do not ship] · Decided by: [name] · Date: [date]
```

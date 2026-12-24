# Breadboard Example

Synthetic example; all names, numbers, dates, and claims are placeholders.

**Input:** "Shape: let finance admins approve expense reports from Slack. User: a finance admin. Workflow: request arrives, admin reviews, approves or rejects, submitter is notified."

**Output:**

## Candidate Solution and Primary User

- Solution shape: approve expense reports inside a Slack message with an Approve/Reject action.
- Primary user: finance admin at a mid-size company.
- Primary workflow: review a flagged expense and record a decision without opening the finance tool.

## 1. Journey

1. Submitter files expense → admin receives Slack card → card shows amount and category
2. Admin opens card → views receipt summary and policy flag → sees context
3. Admin taps Approve → system records decision → card updates to "Approved"
4. Admin taps Reject → system prompts for reason → card updates to "Rejected"
5. System notifies submitter → submitter sees decision → loop closes

## 2. UI Affordances

| UI Affordance | What it lets the user do | Notes |
|---|---|---|
| Slack modal/card | View expense summary and receipt | Shows policy flag and amount |
| Approve button | Record approval | Disabled after use; audit logged |
| Reject button + reason field | Record rejection with reason | Reason required |
| Status notification | Inform submitter | Sent by DM |

## 3. System Responsibilities

| System responsibility | Owner (service/module) | Notes |
|---|---|---|
| Read expense record | Expense API | Source of truth is the expense table |
| Record decision | Approval service | Writes status and approver ID |
| Check admin permission | Auth module | Only assigned finance admins can act |
| Audit log | Audit service | Logs decision, time, and actor |
| Slack signature verification | Integration module | Reject unsigned requests |

## 4. Wiring Notes

- Slack action → signed webhook → Approval service → permission check → expense write → audit log → Slack card update → submitter DM
- Key record: ExpenseDecision — source of truth: Approval service database
- External dependency: Slack API — failure behavior: retry card update, keep decision

## 5. Slice Plan

| Slice | Demo | Includes | Excludes | Risks |
|---|---|---|---|---|
| 1 | Approve a hardcoded expense from Slack | Card + Approve button + write | Real expense data | Slack permissions |
| 2 | Reject with reason and notify submitter | Reject flow, reason field, DM | Policy flags | Notification wording |
| 3 | Real expense read + policy flag | Expense API read, flag display | Bulk actions | API latency |

## Guardrail Notes

- Fakeable in early slices: hardcoded expense payload and a stubbed submitter DM.
- Open questions: which roles may approve? Owner: [finance ops].

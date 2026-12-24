# PRD Writer — Example

Synthetic example; all names, numbers, dates, and claims are placeholders.

**Input:** "Draft a PRD for letting workspace admins export audit logs. We agreed on a CSV export from the settings page, but the retention period is still undecided."

**Output:**

**Status:** Draft

## Problem and Outcome

- **Target user:** workspace admins [placeholder]
- **Problem:** admins cannot pull a record of workspace activity for reviews
- **Desired outcome:** admins can download an audit log export without contacting support
- **Evidence:** discovery notes supplied by user (synthetic)
- **Constraints:** export available to workspace admins only

## Scope

- **In scope:** CSV export of audit log events from the settings page
- **Out of scope:** scheduled exports; third-party SIEM integrations

## Requirements and Acceptance Criteria

### Requirement 1: Export audit logs
- **Requirement:** An admin can request a CSV export of audit log events.
- **Acceptance criteria:**
  - [ ] Given an admin on the settings page, when they select export, then they receive a CSV containing [supplied fields]
  - [ ] Given a non-admin user, when they open settings, then the export control is not shown
  - [ ] Given an export failure, then the admin sees an error and can retry
- **Implementation suggestion (optional):** background job is one option, not a requirement

## Measurement

- **Success measure:** successful audit log exports
- **Baseline:** TBD — missing input; pull from product analytics
- **Target:** TBD — confirm with requester
- **Rollout date:** TBD

## Risks and Rollout

| Risk | Mitigation |
| --- | --- |
| Export includes sensitive fields | Confirm field list with security [placeholder] |
| Large exports time out | Define row limit or async delivery [open] |

- **Dependencies:** audit log storage; permissions model
- **Rollout / verification:** confirm permission checks before release

## Open Decisions

- **Decision needed:** retention period for exported events — **Owner:** [TBD]
- **Assumption:** CSV is sufficient for the initial release

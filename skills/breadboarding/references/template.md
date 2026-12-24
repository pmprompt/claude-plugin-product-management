# Breadboard Template

> Replace every [bracket]. Keep the whole map on one page so it stays sliceable.

## Candidate Solution and Primary User

- Solution shape (1–2 sentences): [chosen shape]
- Primary user: [role or persona]
- Primary workflow: [what the user is trying to accomplish]

## 1. Journey

1. [User intent] → [action] → [feedback]
2. [User intent] → [action] → [feedback]
3. [User intent] → [action] → [feedback]
4. [User intent] → [action] → [feedback]
5. [User intent] → [action] → [feedback]

## 2. UI Affordances

| UI Affordance | What it lets the user do | Notes |
|---|---|---|
| [button / page / modal / setting / notification] | [action] | [states, copy, edge cases] |
| [affordance] | [action] | [notes] |

## 3. System Responsibilities

| System responsibility | Owner (service/module) | Notes |
|---|---|---|
| [data read or write] | [service/module] | [what is stored, where truth lives] |
| [permission check] | [service/module] | [roles, scopes] |
| [audit log / integration] | [service/module] | [events, retries] |

## 4. Wiring Notes

- [UI event] → [API call] → [domain logic] → [persistence] → [side effect]
- Key record: [object name] — source of truth: [service or table]
- External dependency: [integration] — failure behavior: [fallback]

## 5. Slice Plan

| Slice | Demo | Includes | Excludes | Risks |
|---|---|---|---|---|
| [slice 1] | [what the demo shows] | [UI path, data changes] | [deferred work] | [risk] |
| [slice 2] | [demo] | [includes] | [excludes] | [risk] |
| [slice 3] | [demo] | [includes] | [excludes] | [risk] |

## Guardrail Notes

- Fakeable in early slices: [stub / hardcoded data / manual step]
- Open questions: [question and owner]

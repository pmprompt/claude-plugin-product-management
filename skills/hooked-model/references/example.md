# Hooked Model — Example

Synthetic example; all names, numbers, dates, and claims are placeholders.

**Input:** "Design a habit loop for a personal budgeting app. Users say they forget to check it after the first week."

**Output:**

## Target User and Problem

- **User:** [placeholder] people who want to track spending without spreadsheets
- **Core value:** know where money went without manual effort
- **Habit suitability check:** appropriate for routine tracking, but avoid pressure tactics around financial anxiety
- **Internal trigger to target:** uncertainty about whether a purchase fits the budget

## Hooked Loop

| Stage | Design |
| --- | --- |
| Trigger (external) | [optional] weekly summary prompt and one-time setup reminder |
| Trigger (internal) | uncertainty before a purchase |
| Action | glance at remaining category budget before paying |
| Variable reward | tribe (compare progress with a partner), self (streak of on-budget weeks), hunt (insight about an unusual spend pattern) |
| Investment | categorize or annotate a transaction, which improves future insights |

## Loop Notes

- **Trigger transition:** reduce prompts as users check before purchases on their own
- **Friction removed from action:** show remaining budget on the lock screen widget
- **Reward variety:** surface a different insight each visit rather than the same chart
- **Assumption:** users want pre-purchase certainty more than post-purchase reporting
- **Evidence:** not yet gathered; validate with interviews

## Measures

- **Habit metric:** weekly active users who check budget before a purchase (synthetic target TBD)
- **Leading indicator:** widget views per active user
- **Guardrail metric:** notification opt-out rate
- **Open question:** baseline for pre-purchase checks is unknown

## Ethics Guardrails

- [ ] Habit design is appropriate for this decision type
- [ ] Notifications are reduced or capped rather than increased
- [ ] Users can understand and control the loop
- [ ] No guilt-based messaging around spending

## Experiment Ideas

1. **Hypothesis:** A budget widget reduces friction before purchases.
   - **Test:** prototype test with five recruited users
   - **Success signal:** users complete the pre-purchase check without prompting
2. **Hypothesis:** A weekly insight reward increases return visits.
   - **Test:** waitlist or prototype concept test
   - **Success signal:** users can recall the insight they saw

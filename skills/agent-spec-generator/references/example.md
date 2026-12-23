# Agent Spec — Example

Synthetic example with placeholder numbers; replace all thresholds with team decisions.

**Input:** A support agent that answers billing questions and can issue refunds in our billing system
**Output:** Spec with scope (billing questions in, account deletion and legal threats out), tools table (billing system read at L3, refunds under $50 at L2, refunds over $50 at L1 with the support lead approving within 4 business hours), stop rules (10 steps, 2 failed tool calls, any request to change payment details), escalation to the billing queue with a run summary, must-never-do rules (never change payment methods, never refund twice on one invoice), 150-case eval set with every never-rule covered, rollout from internal dogfood at L0 to beta at L1, and open questions on refund limits for enterprise accounts. All numbers in the example are placeholders for the team to set.

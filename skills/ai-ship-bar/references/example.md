# AI Ship Bar — Example

Synthetic example with placeholder numbers; replace thresholds with team decisions.

**Input:** An AI feature that drafts replies to support tickets; agents can send, edit, or discard each draft
**Output:** Ship bar defining success as "sent with no edits or only minor edits", precision protected over recall for the auto-tagging step, a 300-case golden set sampled from last quarter's tickets plus 60 adversarial and 25 must-pass cases, example thresholds (≥ 80% task completion, 100% must-pass, p95 ≤ 3 s, cost per sent draft ≤ $0.02) clearly marked as placeholders, sign-off from the support lead and eng lead, a regression gate on any model or prompt change, and live monitoring of edit and discard rates with a weekly 50-ticket human review. All numbers in the example are placeholders for the team to set.

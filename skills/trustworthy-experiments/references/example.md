# Trustworthy Experiments — Example

Synthetic example with placeholder numbers.

**Input:** "Our test shows a 12% lift, p = 0.04, after checking daily and stopping on day 5. Control had 10,000 users; treatment had 9,400 on a 50/50 split. Can we ship?"

**Output sketch:**
- Do not ship on this result.
- Sample ratio mismatch: 10,000 vs 9,400 is far from a 50/50 split; investigate assignment or logging before reading the metric.
- Peeking/early stopping inflates false positives; p = 0.04 is not valid after repeated looks and an unplanned stop.
- A large lift (12%) triggers Twyman's Law: verify instrumentation, bots, and outliers before trusting it.
- Check for multiple comparisons and segment fishing.
- Rerun with a pre-registered OEC, guardrails, sample size from baseline and MDE, and a full weekly cycle (consider an A/A test or holdout if platform data is suspect).
- Decision: no-ship; rerun after fixing SRM.

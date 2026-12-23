---
name: ai-ship-bar
description: "Defines a measurable quality bar for shipping an AI feature: task completion, precision and recall, p95 latency, cost per successful request, eval set, thresholds, sign-off, regression gates, and monitoring. Use when deciding whether an AI feature is ready to ship."
argument-hint: "[AI feature name]"
---

# AI Ship Bar

AI features fail quietly. A demo with five hand-picked prompts tells you almost nothing about the thousandth real request. A ship bar is the written agreement, made before launch, on which numbers the feature has to hit, on which test set, and who decides. It replaces "it feels good" with "it passed."

## When to Use

- An AI feature is close to launch and the go/no-go conversation is based on demos
- You are changing the model, prompt, or retrieval behind a feature that is already live
- Leadership asks "how do we know it's good enough?"
- Engineering and product disagree on whether quality is there
- You need a regression gate so later changes can't quietly make it worse

## When Not to Use

- Defining what an agent may do or which actions need approval — use `agent-spec-generator`
- The feature is not yet testable and the success definition is unclear — use `shaping` or `trustworthy-experiments` first

## Related Skills

- `agent-spec-generator` — when the feature is an agent that takes actions, define its scope and autonomy first
- `trustworthy-experiments` — validate live impact with a controlled experiment after the offline bar passes
- `ab-test-designer` — design the post-launch A/B test

## Process

### Step 1 — Interview first
Ask these before writing the doc:
1. What does the feature do, and what does a correct result look like for one request?
2. Who judges correctness: an exact answer, a rubric, a human reviewer, a downstream signal (accepted, edited, undone)?
3. What does a wrong result cost: a mild annoyance, a support ticket, lost money, a safety or legal problem?
4. Which is worse here, a false positive or a false negative?
5. How fast does it need to feel? Is it interactive, background, or batch?
6. What can you afford to spend per request, and what does a successful request earn or save?
7. Do you have real inputs to test with (logs, tickets, documents)? Can they be used for testing under your data policy?
8. Who has the authority to say "ship" and "roll back"?

### Step 2 — Define success for one request
Write down, in a sentence each:
- **Success:** what the output must do to count as a completed task
- **Partial:** what counts as partially useful, and whether it counts toward the bar
- **Failure:** wrong, harmful, refused when it should have answered, or answered when it should have refused

If correctness needs judgment, write the rubric (3–5 criteria, each pass/fail) and decide who grades: people, an LLM grader checked against people, or both.

### Step 3 — Pick the metrics that fit this feature
Not every metric applies. Keep the ones that do and say why the others don't.
- **Task completion rate**: share of eval cases graded as success
- **Precision and recall**: for anything that classifies, flags, retrieves, or extracts. Precision is measured on the items the feature flagged; recall is measured against every labeled positive in the eval set, including the ones the feature missed. Choose which one to protect based on Step 1, question 4
- **Harmful or must-never output rate**: target is usually zero on the must-pass set
- **Refusal accuracy**: answers what it should, declines what it should
- **p95 latency** (and p50): measured end to end, as the user experiences it
- **Cost per successful request**: total model, tool, and infra cost divided by successful requests, not by all requests
- **Human edit or override rate**: once live, how often people change or undo the output

### Step 4 — Design the eval set
- **Size:** big enough that one case flipping doesn't swing the decision. Write down the size and what one case is worth in percentage points
- **Sourcing:** real inputs first (sampled from logs or the manual process), then written cases to cover gaps. Record where each case came from
- **Golden cases:** a reviewed set with agreed correct answers. Two people agree on each label; disagreements get resolved or dropped
- **Adversarial cases:** malformed input, prompt injection, out-of-scope requests, sensitive data, edge-of-policy asks, and inputs in other languages if users send them
- **Must-pass set:** cases that block launch on a single failure (safety, privacy, legal, money)
- **Hold-out:** keep part of the set away from whoever tunes prompts, so the bar is not tuned to the test
- **Refresh:** add every production failure as a new case

### Step 5 — Set thresholds and owners
For each metric: the threshold, the eval slice it is measured on, the owner, and whether missing it blocks launch or needs a written exception. Must-pass cases (safety, privacy, legal, money) always block launch and can never be waived by an exception.

### Step 6 — Set regression gates
Decide which changes re-run the evals (model version, prompt, retrieval, tools, settings) and how much a metric may drop before the change is blocked.

### Step 7 — Plan post-launch monitoring
Choose the live signals, the alert thresholds, the sampling plan for human review, and the rollback trigger.

## Output Format

Produce a filled ship-bar document using the full template in [references/template.md](references/template.md). Include all 8 sections: Feature and risk, Definition of success (per request), Metrics and thresholds, Eval set, Sign-off, Regression gates, Post-launch monitoring, and Result. Label every threshold as an EXAMPLE until the team sets it.

## Guardrails

- Agree on the bar before you see the results. A threshold set after the run is a description, not a bar.
- Measure cost per successful request, not per request. A cheap model that fails half the time is not cheap.
- Report latency as p95 from the user's side, including retrieval and tool calls.
- Grow the eval set from production. Every incident and every bad review becomes a test case.
- Keep the must-pass set small and absolute: one failure blocks.
- If an LLM grades outputs, check it against human grades on a sample and record the agreement rate.
- Small eval sets swing a lot. Say how many points one case is worth so nobody celebrates noise.
- An offline pass is the entry ticket, not the finish line. Confirm with a controlled rollout or experiment once it is live.
- Do not invent baselines, eval results, thresholds, or owners; mark placeholders explicitly.
- Must-pass failures always block launch and cannot be waived by an exception.

## Example

See [references/example.md](references/example.md) for a synthetic worked example.

## Checklist
- [ ] Every section in Output Format is complete
- [ ] Facts, assumptions, and open questions are labeled
- [ ] No metrics, quotes, dates, or customer data were invented
- [ ] Next step or handoff is clear

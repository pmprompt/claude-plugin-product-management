---
name: pmf-survey
description: "Designs and interprets a Sean Ellis product-market fit survey with the 40% benchmark and Rahul Vohra's segmentation method. Use when measuring PMF, running the survey, or asking how disappointed users would be."
---

# PMF Survey (Product-Market Fit Survey)

## When to Use

Use the PMF Survey when you need to:

- **Quantify product-market fit** before making major investment decisions
- **Decide whether to pivot** or double down
- **Prioritize your roadmap** based on what will actually move the needle
- **Identify your best customer segment** (who loves you most)
- **Track PMF over time** as you iterate
- **Make the case to investors** with data, not gut feeling

## When Not to Use

- You have fewer than 30 active users (sample too small)
- Users haven't had enough time to experience value (survey too early)
- The product is employer-mandated (users had no choice)
- You want to validate a hypothesis without building (use JTBD instead)

## Related Skills

Use `product-led-growth` to design activation after measuring fit, and `jobs-to-be-done` to understand why users value the product.

## Process

1. **Check timing and audience.** Survey users who have experienced the core value (recently active users, and recently churned users where relevant), not new signups or people who never reached value. Flag if the sample is under about 30 users or the product is too early.
2. **Field the core question.** "How would you feel if you could no longer use [product]?" with options Very disappointed / Somewhat disappointed / Not disappointed. Add the Sean Ellis and Superhuman follow-ups: What would you use instead? Who would benefit most from [product]? What is the main benefit you receive? How would you improve [product]?
3. **Analyze the score.** Calculate the percentage of "very disappointed" responses (40%+ is a benchmark, not a guarantee). Slice by persona, use case, acquisition source, tenure, and plan to find the segment with the strongest fit.
4. **Run the Vohra improvement loop.** Focus on the high-expectation customers ("very disappointed"). Build a roadmap from what "somewhat disappointed" users who share the same main benefit want, using their improvement answers to segment. Double down on what the "very disappointed" group loves and ignore the "not disappointed" group. Re-survey after major changes to track movement.
5. **Decide next steps.** State whether the product is at, below, or above the benchmark, which segment to target, and the top experiments to raise fit.

## Output Format

Survey design (audience, screener, questions), sample plan, scoring method, segmentation table, and roadmap recommendations. Use [references/template.md](references/template.md) as the default structure.

## Guardrails

- Do not fabricate responses or percentages; show calculations only from supplied data.
- The 40% benchmark is a guideline, not a pass/fail law.

## Example

See [references/example.md](references/example.md) for a synthetic worked example.

## Checklist
- [ ] Every section in Output Format is complete
- [ ] Facts, assumptions, and open questions are labeled
- [ ] No metrics, quotes, dates, or customer data were invented
- [ ] Next step or handoff is clear

## Background and Further Reading

See [references/background.md](references/background.md) for the framework overview, attribution sources, and further reading.

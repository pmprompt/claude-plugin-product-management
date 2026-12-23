---
name: pmf-survey
description: Use when asked to "PMF survey", "measure product-market fit", "40% rule", "Sean Ellis test", "Rahul Vohra method", or "how disappointed would you be". Helps quantify product-market fit and systematically improve it. The PMF Survey framework (created by Sean Ellis, popularized by Rahul Vohra at Superhuman) measures how disappointed users would be without your product and turns that data into a roadmap.
---

# PMF Survey (Product-Market Fit Survey)

## What It Is

The PMF Survey is a method to **measure and systematically improve product-market fit**. The core insight: you can put a number on product-market fit, and you can use that number to write your roadmap.

The key question: "How would you feel if you could no longer use this product?"

- **Very disappointed** - "I'd be devastated. I need this."
- **Somewhat disappointed** - "I'd be bummed but I'd find something else."
- **Not disappointed** - "I wouldn't really care."

Sean Ellis discovered that companies with **40% or more "very disappointed" responses** almost always grew successfully, while those under 40% struggled. This benchmark has held across thousands of companies.

Rahul Vohra at Superhuman took this further: he built an engine that uses survey responses to algorithmically generate a roadmap guaranteed to increase PMF score.

## When to Use It

Use the PMF Survey when you need to:

- **Quantify product-market fit** before making major investment decisions
- **Decide whether to pivot** or double down
- **Prioritize your roadmap** based on what will actually move the needle
- **Identify your best customer segment** (who loves you most)
- **Track PMF over time** as you iterate
- **Make the case to investors** with data, not gut feeling

## When Not to Use It

- You have fewer than 30 active users (sample too small)
- Users haven't had enough time to experience value (survey too early)
- The product is employer-mandated (users had no choice)
- You want to validate a hypothesis without building (use JTBD instead)

## Process

1. **Check timing and audience.** Survey users who have experienced the core value (recently active users, and recently churned users where relevant), not new signups or people who never reached value. Flag if the sample is under about 30 users or the product is too early.
2. **Field the core question.** "How would you feel if you could no longer use [product]?" with options Very disappointed / Somewhat disappointed / Not disappointed. Add the Sean Ellis and Superhuman follow-ups: What would you use instead? Who would benefit most from [product]? What is the main benefit you receive? How would you improve [product]?
3. **Analyze the score.** Calculate the percentage of "very disappointed" responses (40%+ is a benchmark, not a guarantee). Slice by persona, use case, acquisition source, tenure, and plan to find the segment with the strongest fit.
4. **Run the Vohra improvement loop.** Focus on the high-expectation customers ("very disappointed"). Build a roadmap from what "somewhat disappointed" users who share the same main benefit want, using their improvement answers to segment. Double down on what the "very disappointed" group loves and ignore the "not disappointed" group. Re-survey after major changes to track movement.
5. **Decide next steps.** State whether the product is at, below, or above the benchmark, which segment to target, and the top experiments to raise fit.

## Output Format

Survey design (audience, screener, questions), sample plan, scoring method, segmentation table, and roadmap recommendations.

## Guardrails

- Do not fabricate responses or percentages; show calculations only from supplied data.
- The 40% benchmark is a guideline, not a pass/fail law.

## Resources

**Articles:**
- *How Superhuman Built an Engine to Find Product-Market Fit* by Rahul Vohra

**Books:**
- *Hacking Growth* by Sean Ellis
- *The Lean Startup* by Eric Ries


## Further Reading

- [Pm Ai Evals](https://pmprompt.com/blog/pm-ai-evals)
- [Pmf Survey](https://www.productcompass.pm/p/pmf-survey)

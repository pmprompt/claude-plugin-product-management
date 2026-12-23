---
name: user-feedback-synthesizer
description: "Analyze collections of user feedback to identify patterns and themes. Use when you have user feedback from multiple sources that needs synthesis."
argument-hint: "[feedback data]"
---

# User Feedback Synthesizer

## When to Use
- After conducting user interviews or surveys
- When you have a backlog of support tickets to analyze
- To identify common pain points from feedback across multiple sources
- Before planning your product roadmap to understand user needs

## What This Skill Does
Clusters feedback into themes with counts and sources, assigns severity, prioritizes by impact and frequency, separates praise from problems, and recommends solutions and quick wins.

## Process

1. **Inventory the inputs.** Note each feedback source (support, NPS, interview, sales call, review), counts where supplied, and what segment or timeframe it covers. Note sampling bias across sources.
2. **Cluster into themes.** Group related items and count occurrences per theme and per source. Preserve supplied counts exactly; do not extrapolate them.
3. **Assign severity.** Rate each theme's impact on users (blocker, major, minor, praise) and explain why.
4. **Prioritize by impact and frequency.** Use both, not volume alone. Highlight themes that are high impact but lower frequency.
5. **Separate praise from problems** and identify what is working so it is not lost.
6. **Recommend actions.** For each priority theme suggest a potential solution, whether it is a quick win, and what additional evidence or follow-up would validate it.

## Output Format

A theme table: Theme | Count/sources | Severity | Impact x frequency priority | Evidence sample (only from supplied text). Then praise, recommended solutions, quick wins, and sampling-bias / evidence gaps.

## Best Practices
- Include context about your product and target users
- Mix feedback from multiple sources (interviews, support tickets, surveys, reviews)
- Look for patterns across different user segments
- Note the frequency of each pain point
- Validate insights with follow-up questions to users

## Guardrails
- Do not invent quotes, counts, or themes beyond the supplied data.
- Do not treat raw volume as priority without considering severity and sampling bias.
- Do not claim statistical representativeness from anecdotal feedback.

## Example
**Input:** 50 support tickets about onboarding + 20 user interview transcripts
**Output:** Main themes identified (for example unclear value proposition, confusing UI, missing integrations), counted and prioritized by impact and frequency, with specific solution recommendations, quick wins, and identified evidence gaps.

## Further Reading

- [Research Synthesis Guide](https://pmprompt.com/blog/research-synthesis-guide)

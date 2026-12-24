# User Feedback Synthesizer — Synthetic Example

Synthetic example; all names, numbers, dates, quotes, and claims are placeholders.

**Input:** "[20] onboarding support tickets and [8] interview summaries about the first-run setup. Some mention unclear setup steps; a few praise the import wizard."

**Output:**

# Feedback synthesis: [first-run setup]
Date: [placeholder] · Sources reviewed: support tickets, interview summaries · Segment: [new admins]

## Inputs and sources
| Source | Items supplied | Timeframe | Segment | Connected tool or pasted text |
|---|---|---|---|---|
| Support tickets | [20] (placeholder) | [placeholder] | [new admins] | Supplied text |
| Interview summaries | [8] (placeholder) | [placeholder] | [new admins] | Supplied text |

- Sources not checked: [survey], [product analytics] — not connected or not supplied

## Themes
| Theme | Count / sources | Severity | Impact x frequency priority | Evidence sample (only from supplied text) |
|---|---|---|---|---|
| Unclear setup steps | [placeholder count] from [tickets + interviews] | major | high | "[placeholder quote from supplied text]" |
| Import wizard works well | [placeholder count] | praise | — | "[placeholder quote from supplied text]" |
| Missing integration setup help | [placeholder count] | minor | medium | "[placeholder quote from supplied text]" |

Severity rationale:
- Unclear setup steps: users cannot finish first-run setup without help — major.
- Missing integration help: workaround exists via support — minor.

## Praise
- [Import wizard reduced confusion for some users — per supplied interviews]

## Recommended solutions
| Priority theme | Potential solution | Quick win? | Evidence needed to validate |
|---|---|---|---|
| Unclear setup steps | Clarify the step labels and add inline examples | yes | [test with 5 new users] |
| Missing integration help | Add a short setup help article | yes | [support ticket volume after publish] |

## Quick wins
- Rewrite the help text on the setup step that generated the most ticket mentions.

## Sampling bias and evidence gaps
- Sampling bias: ticket authors are likely users who got stuck; satisfied users are under-represented.
- Evidence gaps: enterprise admins and self-serve signups not represented in the supplied sample.
- Confidence: medium for the top theme; low for frequency comparisons.
- Not claimed: statistical representativeness from anecdotal feedback.

## Follow-up validation
- Ask [new admins] in the next [5] onboardings whether the revised steps were clear — [PM]

All counts and quotes above are placeholders for the team to fill from supplied material.

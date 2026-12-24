---
name: working-backwards
description: "Applies Amazon's Working Backwards process by writing a PR/FAQ with press release, external FAQ, and internal FAQ before building. Use for PR/FAQ, customer-focused PRDs, or defining a new product."
---

# Working Backwards

## When to Use

Use Working Backwards when you need to:

- **Define a new product or major feature** before committing resources
- **Evaluate competing product ideas** and choose which to build
- **Align stakeholders** on what you're building and why
- **Force clarity** on vague product concepts
- **Prevent building solutions in search of problems**
- **Create a shared vision** that engineering, design, and leadership can rally around
- **Decide whether an idea is worth pursuing** at all

## When Not to Use

- The work is incremental optimization (A/B tests, bug fixes)
- You're executing on an already-defined product
- The scope is too small to warrant the overhead

## Related Skills

Use `prd-writer` for implementation-focused requirements after the PR/FAQ, and `positioning-canvas` to clarify category.

## Process

1. **Start from the customer.** Define the customer, the problem, and the benefit before discussing features or technology.
2. **Write the press release first.** Use Amazon's format: headline (customer benefit), subheading (who it is for and what it does), summary, problem, solution, a customer quote (hypothetical; label it as illustrative), how to get started, and a call to action. Date it to the future launch date.
3. **Write the external FAQ.** Questions customers would ask: pricing, availability, compatibility, data/privacy, support.
4. **Write the internal FAQ.** Questions leadership and engineering would ask: cost, risks, fraud or workarounds, dependencies, go-to-market, what is out of scope, and what would make us stop.
5. **Iterate and prune.** If the PR/FAQ is boring, vague, or hard to write, the idea may be weak; revise the idea before building. Identify the riskiest assumptions and how to test them.
6. **Keep language customer-centric.** Avoid jargon and internal acronyms.

## Output Format

A future-dated press release, external FAQ, internal FAQ, and a short list of risky assumptions to validate. If the user wants another format such as a customer-focused PRD, adapt the sections. Use [references/template.md](references/template.md) as the default structure.

## Guardrails

- Do not present hypothetical quotes or dates as real; label them as draft.
- Do not invent customer evidence or numbers; ask or mark placeholders.

## Example

See [references/example.md](references/example.md) for a synthetic worked example.

## Checklist
- [ ] Every section in Output Format is complete
- [ ] Facts, assumptions, and open questions are labeled
- [ ] No metrics, quotes, dates, or customer data were invented
- [ ] Next step or handoff is clear

## Background and Further Reading

See [references/background.md](references/background.md) for the framework overview, attribution sources, and further reading.

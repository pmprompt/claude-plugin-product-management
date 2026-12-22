---
name: stakeholder-update-generator
description: "Prepare or review a stakeholder, customer, release, or executive progress update from project notes, tickets, prior updates, or supplied facts. Use when communicating shipped work, current status, risks, decisions, or next steps."
argument-hint: "[project, audience, and update period]"
---

# Stakeholder update generator

Turn scattered project evidence into an accurate, audience-fitting update. Compare current evidence with the previous update when available; distinguish what happened from what it might mean and what is still undecided. Produce a draft for human review, never publish or send it.

## Workflow

1. **Set the frame.** Identify the project, time period or milestone, audience, channel/format, and requested level of detail. Use supplied preferences; otherwise ask only for details that materially change the update. If details are unavailable, state reasonable assumptions briefly.

2. **Gather available evidence.** Use only material present in the conversation or files/tools already accessible in the environment: for example, project notes, tickets, release records, metrics, and prior updates. Do not assume access to a tracker, repository, or other system. Note the sources and dates when known. A prior update is a comparison point, not proof that its claims remain true.

3. **Build an evidence ledger before drafting.** Classify each candidate item:
   - **Published fact:** directly supported by a source, with status and time boundary clear (for example, “ticket X is marked released on May 4”). Attribute or qualify it if the source is partial or stale.
   - **Inference:** a reasoned interpretation, implication, or likely benefit not directly established. Label it as an implication or hypothesis; do not present it as a measured outcome.
   - **Unresolved decision:** an open question, dependency, risk, or disputed/unclear status. Say what is unknown and, when evidenced, who or what can resolve it.
   - **Commitment:** an explicit, owned future action or date stated in evidence. Preserve its owner and conditions. Treat estimates and proposals as estimates/proposals, not promises.

   Keep these categories distinct in the draft. If a claim cannot be supported or responsibly qualified, omit it or ask for confirmation. Never invent numbers, outcomes, owners, dates, customer reactions, or reasons.

4. **Compare with the previous update, if available.** Identify what is newly completed, changed, still in progress, newly at risk, or no longer relevant. Check whether old commitments were fulfilled, moved, or remain unverified. Avoid repeating unchanged background unless the audience needs it.

5. **Select and shape the message for the audience.** Lead with the most consequential verified change. Include only details useful to this audience:
   - **Leadership:** outcomes/status, material risks, decisions needed, and explicit commitments.
   - **Engineering/product:** scope, dependencies, technical changes, unresolved work, and owners where evidenced.
   - **Customers/users:** released capabilities and practical user impact; omit internal speculation and unapproved promises.
   - **Broad team:** progress, coordination needs, and the next meaningful milestone.

   Translate technical work into impact only when the connection is supported; otherwise label it as an expected benefit. Keep the requested tone and format without padding.

6. **Draft and verify.** Use a clear structure suited to the channel, such as:
   - Headline / period
   - What changed (verified facts)
   - Why it matters (supported impact or explicitly marked inference)
   - Risks, open decisions, or help needed
   - Next steps (explicit commitments only)

   Before returning, trace every factual statement, metric, date, owner, and commitment to evidence; check status and time period; remove duplication and generic filler; and make unresolved uncertainty visible. If no meaningful progress is evidenced, say so plainly rather than manufacture a positive update.

## Output

Return the draft and, when the evidence is incomplete or consequential ambiguity remains, a short **Needs confirmation** list. Cite source names/identifiers inline where practical, especially for metrics, dates, and commitments. Do not include a source appendix when it would add no value.

Deliver a reviewable draft only. Do not publish, send, create tickets, or alter source records.

## Synthetic example

**Evidence:** Release record says “CSV export enabled for workspace admins” on June 3. A note says “should reduce manual reporting.” Prior update said export was planned for June. No usage or time-saved data is available.

**Good:** “CSV export is now available to workspace admins (release record, June 3), completing the feature planned for June. It may reduce manual reporting, but we do not yet have usage or time-saved data.”

**Avoid:** “CSV export saves every customer hours each week and has transformed reporting.” Neither the quantified result nor universal impact is established.

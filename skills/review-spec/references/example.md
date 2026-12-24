# Spec Review — Example

Synthetic example; all names, numbers, dates, and claims are placeholders.

**Input:** "Is this PRD for 'bulk invite users' ready for engineering? [attached draft]"

**Output:**

## Verdict

- **Verdict:** Ready with caveats
- **One-line reason:** Core flow is clear, but permission behavior for non-admin inviters is undecided.

## What Can Proceed

- Single-invite flow changes and the CSV upload parser, which do not depend on the open permission question.

## Findings

### Finding 1: Non-admin invite permissions

- **Evidence:** Draft section "Permissions" says "admins and members can invite"; existing role table in the knowledge base says members cannot invite.
- **Consequence:** Engineers could build either an admin-only or member-allowed flow, changing tests and UI states.
- **Question or next action:** Product owner to confirm which role can bulk invite and whether existing role rules change.

### Finding 2: Duplicate handling unstated

- **Evidence:** Draft section "Upload errors" lists invalid emails but not existing users; ticket comments are silent.
- **Consequence:** Duplicate rows may error the whole file or be skipped — materially different behavior.
- **Question or next action:** Decide skip-with-summary vs. fail-all; propose skip-with-summary as a default pending confirmation.

## Conflicts and Unavailable Sources

- **Conflicts:** Draft permissions section conflicts with the existing role table; both cited above.
- **Unavailable sources:** Prototype link returned access denied; reviewed the draft text only.

## Proposed Defaults and Inferences

- **Inference:** Error summary UI likely reuses the existing import results component (based on naming in the draft).
- **Proposed default:** Skip duplicate emails and show a summary count.

## Connected Sources Used

- **Sources:** PRD draft (attached); role table (knowledge base, accessed [date]); ticket [ID] comments.
- **Unchecked sources:** Prototype file (inaccessible).

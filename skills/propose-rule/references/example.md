# Proposed Rule — Example

Synthetic example; all names, ticket IDs, and dates are placeholders.

**Input:** "You wrote that any workspace member can invite teammates, but we decided only workspace admins can invite teammates (per ticket AUTH-142). Turn that into a team rule so other agents stop getting it wrong."

**Output:**

## Proposed Rule: Workspace invite permissions are admin-only

- **Type:** Team rule
- **Scope:** Workspace member management, invite flows, PRDs, and user stories touching team invitations
- **Not in scope:** External guest sharing links for read-only documents
- **Rule:** Only workspace admins may send teammate invitations. Standard members must not see invite actions or trigger invite endpoints.
- **Why / Rationale:** Prevents specs and prototypes from drifting into member-level invites after product and security locked down workspace access.
- **Source / Evidence:** Ticket `AUTH-142` (owner: needs confirmation if not listed on ticket)
- **Suggested target:** `.claude/rules/permissions.md` (or `AGENTS.md` under Product Rules)

## Ready-to-Paste Snippet

```markdown
- **Workspace invites are admin-only:** Only workspace admins may invite teammates; standard members must not see invite actions or call invite endpoints. *(Scope: member management; Source: AUTH-142)*
```

Reply to confirm if you want this snippet added to `.claude/rules/permissions.md`.

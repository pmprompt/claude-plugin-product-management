# Shape Up — Example

Synthetic example.

**Input:** "We want to add team-level permissions. Run this the Shape Up way."

**Output sketch:**
- Problem: Growing teams share one workspace, so admins cannot separate access by team without breaking existing workflows.
- Appetite: 2-week small batch.
- Solution: Add team roles on existing projects; keep the current project permission model; reuse the existing invitation flow.
- Rabbit holes: custom role builder, nested team hierarchies, migrating historical permissions.
- No-gos: SSO role sync, per-document permissions, audit-log redesign.
- If it does not ship in the two weeks: stop, return to the betting table with what was learned; do not extend automatically.
- Next step: breadboard the chosen shape and slice it.

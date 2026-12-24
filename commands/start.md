---
description: "Route a PM situation to the right skill and first prompt."
argument-hint: "[what you are working on or stuck on]"
---

Route the user's situation in `$ARGUMENTS` using the `pm-navigator` skill.

If `$ARGUMENTS` is empty, ask what the user is working on or share the deliverable they need. Check connected tools only when the route needs live data. Return the situation summary, the recommended next skill, why it fits, a ready-to-paste first prompt, the expected output, and the next step after that. Do not do the whole task unless the user asks to proceed.

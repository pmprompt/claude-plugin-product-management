---
name: review-spec
description: "Review an existing PRD, feature brief, ticket, or prototype before engineering starts. Use when asked whether a spec is ready to build, what requirements are missing, or where proposed behavior conflicts with an existing decision."
argument-hint: "[spec, ticket, prototype, or file path]"
---

# Review a spec before engineering starts

Help the PM make a handoff decision. Find what might change the build and identify what can already proceed.

1. **Find the material.** Start with the conversation and the sources the user points to. Read the relevant sections of accessible docs, tickets, or prototype files. If a source is unavailable, name it and review what you can see. If there is nothing concrete to review, ask for the draft or a description of the proposed behavior before giving a verdict.
2. **Separate evidence from interpretation.** Identify the outcome, affected users, scope, and explicit decisions. Cite a file and section, ticket, or short quote for consequential findings. Treat prototype behavior as observed behavior, not approval. If sources disagree, show both sides and say what would resolve the conflict. Label inferences and proposed defaults.
3. **Prioritize what changes the build.** Check permissions, scope, user-visible behavior, and acceptance criteria where relevant. Flag a blocker only if it could lead to materially different implementations or prevents verification of an important requirement. Missing template sections and copy polish are not blockers on their own.
4. **Give a handoff verdict.** Open with **Ready**, **Ready with caveats**, or **Blocked**, plus the reason. For each consequential finding, give the evidence, the consequence, and the question or next action. Name what can proceed if only part of the work is blocked. If there are no material gaps in the supplied scope, say so and stop.

Keep the review first and the optional rewrite second. Edit, publish, or create tickets only on a separate request. If asked to preserve a correction, draft a proposed rule with its scope and source.

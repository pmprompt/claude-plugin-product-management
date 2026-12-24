---
description: "Draft a PRD from a feature idea or existing evidence."
argument-hint: "[feature idea, brief, or file path]"
---

Use the `prd-writer` skill to draft or revise the PRD from the supplied material and current conversation.

$ARGUMENTS

Follow the skill's Output Format and Guardrails. If `$ARGUMENTS` is empty and no brief is in the conversation, ask for the feature idea, sources, and constraints before drafting. After the PRD, suggest the `review-spec` skill (or `/pmprompt:review-spec`) to check readiness, `user-stories` to prepare backlog-ready stories, or `/pmprompt:plan-launch` to create a go-to-market plan. For the full journey from discovery, use `/pmprompt:feature-kickoff`.

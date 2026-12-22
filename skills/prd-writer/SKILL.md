---
name: prd-writer
description: "Draft or revise a product requirements document from a feature idea, discovery notes, or agreed scope. Use when asked to write a PRD or turn source material into requirements and acceptance criteria."
argument-hint: "[feature idea, brief, or source files]"
---

# Write a PRD

Turn the available evidence and decisions into a spec someone can build from.

1. **Establish the brief.** Use the conversation and supplied sources. Identify the target user, problem, desired outcome, and constraints. Ask questions whose answers would change scope or behavior. When the user wants a draft now, proceed with a clearly labeled draft and put unresolved choices under **Open decisions**.
2. **Define behavior.** State what is in and out of scope. Describe the main flows and the relevant failure, permission, or lifecycle cases. Write observable acceptance criteria for the proposed behavior. Keep requirements, implementation suggestions, and undecided questions distinct.
3. **State how to learn.** Include a success measure and measurement approach. Record a baseline, target, rollout date, estimate, or owner only when supplied or confirmed. Where one is missing, name the missing input or propose how to establish it.
4. **Prepare the handoff.** List material dependencies, risks and mitigations, and rollout or verification needs. Link important claims to supplied evidence. Identify the smallest set of unresolved decisions that would prevent engineering from proceeding.

With only a feature name, return a short skeleton and the questions that would define the scope. Offer a possible direction only if it helps the user answer one of those questions. Wait for enough context before proposing an MVP, acceptance criteria, or a rollout.

Default outline: **Problem and outcome**, **Scope**, **Requirements and acceptance criteria**, **Measurement**, **Risks and rollout**, and **Open decisions**. Keep it proportionate to the work and use the team's format if provided. If asked to review a spec rather than write one, use `review-spec`.

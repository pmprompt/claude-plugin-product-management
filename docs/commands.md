# PMPrompt Commands

Commands are workflow orchestrators that chain multiple skills together into end-to-end PM processes.

## Available Commands

| Command | Purpose | Skills Used |
|---------|---------|-------------|
| `/pmprompt:start` | Route a situation to the right skill and first prompt | pm-navigator |
| `/pmprompt:feature-kickoff` | Core journey: discover → shape → spec → review → launch | opportunity-solution-trees, shaping, prd-writer, review-spec, launch-plan |
| `/pmprompt:discover` | Product discovery (OST → experiments) | opportunity-solution-trees, trustworthy-experiments |
| `/pmprompt:strategy` | Product strategy (positioning → narrative) | positioning-canvas, seven-powers, strategic-narrative |
| `/pmprompt:write-prd` | PRD creation | prd-writer |
| `/pmprompt:review-spec` | Handoff readiness review (also available as the `review-spec` skill) | review-spec |
| `/pmprompt:red-team` | Adversarial review of a finished artifact | red-team agent, review-spec, thinking-in-bets |
| `/pmprompt:plan-launch` | Launch planning (positioning → readiness → metrics) | launch-plan, positioning-canvas, pmf-survey, metrics-review |
| `/pmprompt:validate-idea` | Idea validation (JTBD → experiments → PMF) | jobs-to-be-done, trustworthy-experiments, pmf-survey |
| `/pmprompt:growth` | Growth strategy (loops → retention) | growth-loops, hooked-model, product-led-growth, hierarchy-of-engagement |
| `/pmprompt:pricing` | Pricing strategy (value metric → validation) | monetizing-innovation |
| `/pmprompt:competitive-intel` | Competitive analysis (landscape → differentiation) | competitive-analysis-framework, seven-powers, positioning-canvas |
| `/pmprompt:okr-planning` | OKR creation | okrs |

Skills are also invocable by name in Claude Code (for example `/pmprompt:review-spec` or `/pmprompt:roadmap-update`). The table lists the 12 workflow commands plus the `review-spec` skill shortcut used in the README.

## How Commands Work

1. **User invokes command** with `/pmprompt:command-name [context]`
2. **Command chains skills** in a specific sequence
3. **Output suggests next steps** (other commands or skills to run)

## Design Pattern

Each command file is a concise orchestrator:
- Frontmatter with `description` and `argument-hint`
- A short workflow that names the skills to use and their order
- `$ARGUMENTS` passed from the user's invocation
- A clear output summary and suggested next commands

Skills own the detailed process, output format, and guardrails; commands chain them and do not duplicate framework instructions.

## Invoking Commands

### In Claude Code/Cowork
```
/pmprompt:start activation is flat after our new onboarding flow
```

### In natural conversation
```
"Help me with product discovery for an AI meeting summarizer"
```
(Claude will recognize the intent and suggest `/pmprompt:discover`)

### Chaining commands
```
/pmprompt:feature-kickoff Smart transcription with action items
# Or step through:
/pmprompt:discover AI meeting summarizer
# After reviewing output:
/pmprompt:strategy AI meeting tools market
/pmprompt:write-prd Smart transcription with action items
/pmprompt:plan-launch AI meeting assistant
```

### In Codex and ChatGPT
Codex and ChatGPT plugin surfaces do not run Claude-style slash commands. Ask for the workflow or skill by name, for example: "Use `pm-navigator` to route this", "Use `launch-plan` for this feature", or "Use the `feature-kickoff` workflow steps."

## Creating New Commands

See [`CONTRIBUTING.md`](../CONTRIBUTING.md) for command creation guidelines. Key principles:
- Commands orchestrate, skills execute
- Clear handoffs between steps
- Suggest next commands at the end
- Map to real PM workflows

# PMPrompt Commands

Commands are workflow orchestrators that chain multiple skills together into end-to-end PM processes.

## Available Commands

| Command | Purpose | Skills Used |
|---------|---------|-------------|
| `/pmprompt:discover` | Product discovery (OST → experiments) | opportunity-solution-trees, trustworthy-experiments |
| `/pmprompt:strategy` | Product strategy (positioning → narrative) | positioning-canvas, seven-powers, strategic-narrative |
| `/pmprompt:write-prd` | PRD creation | prd-writer |
| `/pmprompt:plan-launch` | Launch planning (positioning → metrics) | positioning-canvas, pmf-survey, okrs |
| `/pmprompt:validate-idea` | Idea validation (JTBD → experiments) | jobs-to-be-done, trustworthy-experiments, pmf-survey |
| `/pmprompt:growth` | Growth strategy (loops → retention) | growth-loops, hooked-model, product-led-growth, hierarchy-of-engagement |
| `/pmprompt:pricing` | Pricing strategy (value metric → validation) | monetizing-innovation |
| `/pmprompt:competitive-intel` | Competitive analysis (landscape → differentiation) | competitive-analysis-framework, seven-powers, positioning-canvas |
| `/pmprompt:okr-planning` | OKR creation | okrs |

## How Commands Work

1. **User invokes command** with `/pmprompt:command-name [context]`
2. **Command chains skills** in a specific sequence
3. **Output suggests next steps** (other commands to run)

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
/pmprompt:discover AI meeting summarizer
```

### In natural conversation
```
"Help me with product discovery for an AI meeting summarizer"
```
(Claude will recognize the intent and suggest `/pmprompt:discover`)

### Chaining commands
```
/pmprompt:discover AI meeting summarizer
# After reviewing output:
/pmprompt:strategy AI meeting tools market
/pmprompt:write-prd Smart transcription with action items
/pmprompt:plan-launch AI meeting assistant
```

## Creating New Commands

See [`CONTRIBUTING.md`](../CONTRIBUTING.md) for command creation guidelines. Key principles:
- Commands orchestrate, skills execute
- Clear handoffs between steps
- Suggest next commands at the end
- Map to real PM workflows

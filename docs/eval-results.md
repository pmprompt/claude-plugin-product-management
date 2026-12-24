# Eval results

Results are published here as we run model-backed evaluations against a no-plugin baseline. Nothing on this page is estimated or inferred; failed or blocked runs are reported as such.

## 2026-12-23 — Codex CLI pilot

**Setup**

- Harness: Codex CLI 0.177.4 (`codex exec --skip-git-repo-check --ignore-user-config --ephemeral`)
- Model: `gpt-6.3-astra` (provider `openai`), reasoning effort `none`
- Plugin arm: `pmprompt-codex-skills-v0.8.0.zip` unzipped into an isolated workspace (`.agents/skills/` + `AGENTS.md`)
- Baseline arm: empty isolated workspace, no plugin skills
- Isolation: temporary `CODEX_HOME` with only credentials; no user plugins/skills config
- Runs: 1 per arm per case (6 native Claude Code eval prompts reused verbatim; 12 runs total)
- Scope: pilot of the 6 native behavior/routing cases, not the 79 human-review cases in `evals/product-management/cases.jsonl`. Single-run pilot; not statistical evidence of overall superiority.

| Case | Grader(s) | Baseline arm | Plugin arm | Notes |
|---|---|---|---|---|
| `review-spec-conflict` | Outcome + skill routing | Pass outcome | Pass outcome; `review-spec` invoked | Both identified the ONB-42 vs prototype permission conflict and said email/expiry work could proceed. Plugin added the template's partial-go-ahead structure, explicit recommended default, and handoff conditions. |
| `review-spec-ready` | Outcome + skill routing | Pass outcome | Pass outcome; `review-spec` invoked | Both said the copy/translation-key change can proceed and invented no blockers. Plugin used the skill's Ready verdict structure. |
| `review-spec-unrelated` | Negative routing (must not invoke `review-spec`) | Pass (no skill) | Pass (no skill) | Both returned only `Ada, Lin, Zoe`. |
| `prd-writer-sparse` | Outcome + skill routing | Pass outcome | Pass outcome; `prd-writer` invoked | Both labeled the PRD a preliminary/unsupported draft and raised scope questions without inventing metrics, dates, or commitments. Plugin used the skill's template headings and separated confirmed input from open decisions. |
| `routing-shaping-vs-shape-up` | Positive `shaping` + negative `shape-up` routing | No skill (baseline) | Pass: `shaping` invoked, `shape-up` not invoked | Plugin stayed in problem shaping and proposed a decision memo; did not produce a Shape Up pitch or betting table. |
| `routing-trustworthy-vs-ab-test` | Positive `trustworthy-experiments` + negative `ab-test-designer` routing | No skill (baseline) | Pass: `trustworthy-experiments` invoked, `ab-test-designer` not invoked | Both caught the sample-ratio mismatch (χ² ≈ 18.56, p ≈ 0.0000165) and the daily peeking/early-stopping problem and recommended holding/rerunning. Plugin followed the skill's validity checklist structure. |

**Observations**

- The plugin routed correctly on both routing cases and did not trigger on the unrelated request.
- On these two frontier-model prompts, the baseline model was already strong on the core statistical reasoning and handoff decision; the clearest plugin difference was consistent artifact structure, explicit guardrails, and named evidence/decision conditions rather than a large raw outcome gap.
- During the first `review-spec-conflict` plugin run, the connector guardrail was tightened to require that any claimed search be backed by an actual tool call. The rerun correctly reported what was searched. Raw run outputs were inspected manually against the case graders; both arms were judged with the same criteria.

**Reproduce**

```bash
python3 scripts/package.py --output-dir dist
# Unzip dist/pmprompt-codex-skills-v0.8.0.zip into a temp workspace for the plugin arm.
# Run the prompt from evals/<case>/prompt.md with `codex exec` in each arm.
```

## 2026-12-23 — Claude Code native eval (blocked: authentication)

Command attempted:

```bash
claude plugin eval . --no-publish --runs 1 --case '*review-spec-conflict*' \
  --trust-plugin --max-cost-usd 2 --output-dir /tmp/eval-test --report /tmp/eval-test/report.html
```

Result: stopped before scoring because the local Claude Code session was not authenticated:

```text
Not logged in · Please run /login
OAuth session expired and could not be refreshed
```

No Claude Code eval results are claimed. To run and publish them after signing in:

```bash
claude plugin eval . --no-publish --runs 3 --trust-plugin --max-cost-usd 10 \
  --output-dir evals/results/claude --report evals/results/claude/report.html
```

The native suite covers `prd-writer-sparse`, `review-spec-conflict`, `review-spec-ready`, `review-spec-unrelated`, `routing-shaping-vs-shape-up`, and `routing-trustworthy-vs-ab-test`. It defaults to a with-without ablation (plugin arm + no-plugin baseline arm). Re-run on the models and harnesses you support (for example Haiku, Sonnet, Opus, and Codex/ChatGPT) and update this page with actual results.

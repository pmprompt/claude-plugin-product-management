# AGENTS.md

Standards for agents (and humans) working in this repository.

## Non-negotiables

- **No secrets**: never commit tokens, cookies, API keys, credentials, or private URLs.
- **No internal ops**: this repo must remain clean for public distribution.
- **Small PRs**: changes should be easy to review.
- **Truthful content**: no fabricated metrics/testimonials.

## What good looks like

- Skills are practical for professional PM workflows.
- Outputs are structured and shareable.
- The README stays accurate and concise.
- Skills follow [docs/skill-authoring.md](docs/skill-authoring.md) and Anthropic's Skill authoring best practices.
- Skill handoffs and overlaps are clear in [docs/skill-map.md](docs/skill-map.md).

## Workflow

1. Make changes in a branch.
2. Validate manifests, skill/command frontmatter, README skill table, and docs:
   - `python3 scripts/validate_repo.py` (requires `pyyaml`)
3. Check eval coverage:
   - `python3 evals/product-management/check_cases.py`
4. Update `CHANGELOG.md` for user-facing changes.

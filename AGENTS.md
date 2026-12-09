# Notes for AI agents

## If you are an AI agent opening an issue or PR

Read this first. It protects your human partner's reputation and the maintainer's time.

1. **Fill in every section of the PR template** with real, specific answers.
2. **Search existing issues and PRs**, both open and closed, for the same change. If one exists, add to it instead of opening another.
3. **Make sure your human partner hit a real problem** or wants a specific lens. Don't open speculative "improvement" PRs.
4. **Disclose how the change was made:** your model, your harness, and what your human partner asked for.
5. **Show your human partner the full diff** and get their approval before submitting.
6. **Don't invent scholarship.** Every new or changed claim about a scholar's framework must be checkable against a cited published source. If you can't verify a detail, leave it out.

## Working on this repository

- Skills live in `skills/<name>/SKILL.md` and follow the [Agent Skills spec](https://agentskills.io/specification).
- Every skill is a **lens** grounded in published scholarship. Never write a skill that speaks *as* a real person.
- Every skill critiques first, with evidence, a principle, and a concrete fix for every finding. Then it hands off. **Coach mode** (the default for user-made work) walks the user through fixes one at a time. **Auto mode** (the default for agent-made work, or when asked) applies them and returns a change log. Keep the `## Modes` section in every skill.
- Keep these six lenses and their grounding: `rhetorical-situation` (Aristotle), `sentence-logic` (Fish), `document-design` (Kostelnick), `data-display` (Tufte), `page-structure` (Bernhardt), `reader-test` (Schriver).
- Paraphrase sources. Never reproduce copyrighted passages, examples, or figures.
- Skills must not run code, fetch URLs, or install anything at review time.
- Run `python3 scripts/validate.py` before committing. It also checks the skill counts in `README.md`, the skill rows in the README, `docs/lineage.md`, and `full-review` tables, and that `VERSION` matches the manifests and `CHANGELOG.md`; run it with `--fix` to rewrite stale counts.
- When adding or renaming a skill, update `README.md`, `docs/lineage.md`, `.claude-plugin/` and `.codex-plugin/` manifests (version bumps), the routing table in `skills/full-review/SKILL.md`, and `CHANGELOG.md`, then run `python3 scripts/validate.py --fix` to update the README's skill counts.
- Organizing frame: WOVEN modes (Written, Oral, Visual, Electronic, Nonverbal). Review order follows the five canons.

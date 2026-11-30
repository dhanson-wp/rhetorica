# Changelog

All notable changes to Rhetorica are recorded here. This project follows [Semantic Versioning](https://semver.org/).

## [0.1.0] — Unreleased

### Added
- 15 lens skills: `rhetorical-situation`, `canons-review`, `delivery`, `identification`, `genre-fit`, `ethics-check`, `sentence-logic`, `clarity-revision`, `page-structure`, `document-design`, `data-display`, `image-composition`, `digital-literacies`, `reader-test`, `full-review`.
- WOVEN organization and canon-ordered `full-review` orchestrator.
- Claude Code plugin marketplace manifest and Codex plugin manifest.
- Self-check list in every skill.
- Coach and Auto modes in every skill. Every finding carries a concrete fix. Coach (the default for user-made work) walks through fixes one at a time. Auto (the default for agent-made work) applies them, re-checks, and returns a change log. `full-review` runs lenses as parallel subagents in Auto where supported.
- SCOPE.md, `.out-of-scope/` decisions, and PRIVACY.md.
- Docs: lineage, naming and attribution policy, curricula reading list, skill template, examples.
- Governance: NOTICE, SECURITY, CODE_OF_CONDUCT, CONTRIBUTING, AGENTS, issue and PR templates.
- `scripts/validate.py` and a GitHub Actions validation workflow.

# Contributing to Rhetorica

Thanks for helping bring the rhetoric and communication canon to AI agents. This guide covers what makes a good Rhetorica lens and how to propose one.

Read [SCOPE.md](SCOPE.md) first. It sets the bar, and [`.out-of-scope/`](.out-of-scope/) lists ideas already declined.

## What belongs here

A Rhetorica skill is a **lens**: one framework from published rhetoric, writing, technical communication, or design scholarship, turned into a review an agent can run.

Good candidates:
- appear in graduate curricula or are widely cited in the field (see [docs/reading-list.md](docs/reading-list.md))
- produce concrete, checkable findings
- fill a gap in the WOVEN modes (Written, Oral, Visual, Electronic, Nonverbal)

Not a fit:
- general writing tips with no scholarly grounding
- frameworks whose research base is weak or widely disputed
- skills that impersonate a living or historical person

## The rules

1. **Lens names, not scholar names.** Skill names describe what the lens does (`data-display`, not `tufte`). Credit goes in the description, the `grounded-in` metadata, and the Sources section. See [docs/naming-and-attribution.md](docs/naming-and-attribution.md).
2. **Paraphrase; don't reproduce.** Explain frameworks in your own words. Keep any direct quotation short and cited. Never paste passages, figures, or exercises from books.
3. **Cite real work.** Full citation with year. If you're unsure of a detail, leave it out.
4. **Follow the template.** Use [docs/skill-template.md](docs/skill-template.md): When to use → What this lens looks for → Modes → Procedure → Output format → Self-check → Guardrails → Sources.
5. **Stay within the spec.** Frontmatter must follow the [Agent Skills specification](https://agentskills.io/specification): `name` is lowercase-hyphenated, matches its folder, and is 64 characters or fewer; `description` is 1024 characters or fewer and says what the skill does and when to use it.
6. **Critique, then Coach or Auto.** Every finding needs evidence, a principle, and a concrete fix. Include the standard `## Modes` section: Coach for user-made work, Auto for agent-made work, and the user can switch.
7. **Hand off, don't sprawl.** If a concern belongs to another lens, route to it by name.
8. **Update the index.** Add your lens to the README table, `docs/lineage.md`, and the `full-review` routing table.

## Proposing a lens

Open an issue with:
- the framework and its primary source(s)
- which WOVEN mode(s) and canon(s) it serves
- what an agent would *check* and *output*
- one example input and the expected review

## Issues written with AI

Agents are welcome to help, but you post the issue, so you own it. Report one problem per issue, keep it short enough to fit on one screen, and put the reproduction first. Don't paste rewritten `SKILL.md` files; describe the problem.

## Pull requests

- Follow the [code of conduct](CODE_OF_CONDUCT.md). If an AI agent helped, disclose it in the PR template (see [AGENTS.md](AGENTS.md)).

- One lens per PR.
- Include at least one worked example in `examples/` if you can.
- Run the check: `python3 scripts/validate.py`. It checks skill frontmatter, the skill counts in `README.md`, that every skill has a row in the README, `docs/lineage.md`, and `full-review` tables, and that `VERSION` matches the plugin manifests and the latest `CHANGELOG.md` release. If you added or removed a skill, run it with `--fix` to update the counts. `--fix` does not add table rows; write those by hand.

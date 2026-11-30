# Skill template

Copy into `skills/<lens-name>/SKILL.md` and fill in. Keep the body under ~500 lines (the Agent Skills spec recommends under 5,000 tokens).

```markdown
---
name: <lens-name>            # lowercase-hyphenated, matches folder, ≤ 64 chars
description: <What it does>. Use when <triggers>. Grounded in <Scholar, Work>.   # ≤ 1024 chars
license: MIT
metadata:
  woven-mode: <written | oral | visual | electronic | nonverbal | all>
  canon: <invention | arrangement | style | memory | delivery | all>
  grounded-in: "<Scholar, Title (year)>"
---

# <Lens Title>

<2–3 sentences: the framework's core idea, paraphrased, and what this lens checks.>

## When to use
- ...

## What this lens looks for
1. **<Concept>:** <what to check>

## Modes

Every finding: evidence, principle, **concrete recommended fix**. Name what's working.

**Coach mode (step by step).** One finding at a time, most important first; the user chooses *apply it / I'll do it / skip / explain more*.

**Auto mode (deliver the result).** Apply the fixes yourself: <what this lens changes>. Re-run the self-check, and return the result plus a change log.

**Choosing the mode:** user-made → Coach. Agent-made → Auto. Unclear → Coach, and ask once. The user can switch with "coach me" or "just fix it."

## Procedure
1. ...

## Output format
```
<a fixed, scannable structure>
```

## Self-check
- [ ] Every finding has evidence, a principle, and a concrete fix; strengths are named.
- [ ] The right mode was used (Coach: changes only on "apply it"; Auto: fixes applied, self-check re-run, change log returned).
- [ ] <3–5 pass/fail checks the agent runs before returning>

## Guardrails
- Lens, not impersonation: "Applying <Scholar>'s <framework>…"
- <Limits, accessibility, honesty, hand-offs to other lenses>

## Sources
- <Full citation>
```

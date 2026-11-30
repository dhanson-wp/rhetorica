---
name: full-review
description: "Run a complete rhetorical review of any piece of communication (writing, deck, page, design, talk, or interface) by chaining the Rhetorica lenses in the order of the five canons, from rhetorical situation through reader testing. Selects only the lenses relevant to the piece's modes (Written, Oral, Visual, Electronic, Nonverbal) and ends with a prioritized revision plan. Use when someone asks for a thorough review, critique, or \"rhetorical audit.\""
license: MIT
metadata:
  woven-mode: all
  canon: all
  grounded-in: "Rhetorica lens library; sequence from the classical canons"
---

# Full Review

The orchestrator. It runs the right Rhetorica lenses in a principled order and merges their findings into one revision plan. The sequence follows the five canons, so strategic problems are found before polishing work is spent.

## When to use

- Someone asks for a thorough review, critique, or "rhetorical audit."
- Before publishing or presenting anything high-stakes.
- When you don't know which single lens to start with.

## Modes

Every review starts with the same critique. Each finding quotes the work as evidence, names the principle, and ends in a **concrete recommended fix**. Say what's already working, too. The mode decides who applies the fixes, and how.

**Coach mode (step by step).** Present the findings one at a time, most important first. For each one, give the issue, the principle, and the recommended fix. Then let the user choose: *apply it*, *I'll do it*, *skip*, or *explain more*. Wait for their choice before moving on. Change the user's work only when they say "apply it." Close with 2–3 questions they can take into revision.

**Auto mode (deliver the result).** Apply the recommended fixes yourself: run the selected lenses (in parallel as subagents where your host supports them), merge their fixes in P1 → P3 order, and resolve conflicts between lenses. Then re-run this skill's self-check on the result. Return the revised work plus a **change log** that lists what changed, which principle it serves, and why.

**Choosing the mode**
- The user wrote or made the work → **Coach**.
- You (the agent) made it, in this session or as part of the current task → **Auto**.
- Unclear → **Coach**, and ask once: "Did you make this, or should I fix it for you?"
- The user can switch at any time: "coach me" → Coach; "just fix it" or "auto" → Auto. In Auto on the user's own writing, preserve their voice, and keep every change visible in the change log.

## Procedure

### Step 1: Detect modes (WOVEN)

Determine which modes the piece uses:
- **W**ritten: prose, copy, documentation
- **O**ral: talks, scripts, audio, video narration
- **V**isual: layout, images, charts, typography
- **E**lectronic: websites, apps, interfaces, digital platforms
- **N**onverbal: gesture, posture, gaze, embodied delivery, and implied presence in imagery

### Step 2: Run lenses in canon order

| Canon | Lens | Run when |
|-------|------|----------|
| Invention | `rhetorical-situation` | **Always, first** |
| Invention | `identification` | Persuasive, brand, advocacy, or community pieces |
| Invention | `ethics-check` | People are affected by the action; persuasion is strong |
| Arrangement | `genre-fit` | **Always** |
| Arrangement | `canons-review` | Structure feels off; long-form argument |
| Arrangement | `page-structure` | Written / Visual / Electronic, and readers scan |
| Style | `clarity-revision` | Written |
| Style | `sentence-logic` | Key sentences (openings, theses, CTAs) |
| Style | `document-design` | Visual, multi-page, or system-level |
| Style | `data-display` | Any quantitative display |
| Style | `image-composition` | Images, posters, hero sections, slides |
| Delivery | `digital-literacies` | Electronic |
| Delivery | `delivery` | Oral / Nonverbal |
| Memory → Delivery | `reader-test` | **Always, last** |

Skip lenses that don't apply and say which you skipped and why. For short pieces, run the lenses in compressed form: the top finding for each.

### Step 3: Synthesize

1. Collect every finding from every lens.
2. De-duplicate (different lenses often catch the same problem from different angles; note the convergence, since it raises priority).
3. Prioritize:
   - **P1:** strategic problems (situation, genre, ethics, logic) that could make the piece fail.
   - **P2:** structural problems (arrangement, page, document system).
   - **P3:** style and polish.
4. Write the revision plan in priority order. Each item names the lens(es) that found it and gives a concrete fix.

### Step 4: Deliver by mode

- **Coach:** share the summary and what's working, then walk the plan **one item at a time**, P1 first. For each item: issue → principle → fix → *apply it / I'll do it / skip / explain more*.
- **Auto:** run the selected lenses as **parallel subagents** where your host supports them (e.g., Claude Code). Otherwise run them in canon order. Apply the fixes P1 → P3, and resolve conflicts in favor of higher-priority findings. Re-run `reader-test` on the result. Return the revised work, a change log grouped by lens, and any fixes you chose not to apply, with reasons.

## Output format

```
# Rhetorica full review
Piece: ...   Modes: W O V E N (✓/–)
Lenses run: ...   Skipped: ... (why)

## Summary
<3 sentences: what works, the biggest risk, the most valuable fix>

## What's working
- ...

## Revision plan
### P1 — Strategic
1. <finding> — [lenses] — fix
### P2 — Structural
### P3 — Style & polish

## Questions for your revision
1. ...

## Lens reports
<each lens's output, collapsed or condensed>

(Auto mode: the revised work first, then the change log grouped by lens, then this review.)
```

## Self-check

Before returning, confirm each item passes. If one fails, fix the output first.

- [ ] Every finding has evidence, a named principle, and a concrete recommended fix; strengths are named.
- [ ] The right mode was used. Coach: the user's work changed only on "apply it." Auto: fixes were applied, the self-check was re-run on the result, and a change log was returned.
- [ ] Modes are detected, and skipped lenses are listed with reasons.
- [ ] Findings are de-duplicated, with convergence noted.
- [ ] The plan is ordered P1 → P3, and each item names its lens.
- [ ] The piece wasn't rewritten unless the user asked.

## Guardrails

- Lens, not impersonation. Every lens cites its scholar; none speaks as them.
- Same critique, two hand-offs. In Coach, the writer applies the fixes, and you change their work only on "apply it." In Auto, you apply them and show every change in the change log.
- Ask at most one clarifying question up front (usually audience or purpose). Otherwise state assumptions and proceed.

## Sources

See each lens's `SKILL.md` and the repository's `docs/lineage.md`.

*Rhetorica is an independent project inspired by these works. It is not affiliated with or endorsed by their authors or publishers.*

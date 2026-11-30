---
name: document-design
description: "Audit a document, deck, site, or interface as a whole visual system using Kostelnick's matrix of design levels (intra-, inter-, extra-, supratextual) crossed with rhetorical principles (arrangement, emphasis, clarity, conciseness, tone, ethos), and check that its visual conventions fit its readers. Use for reports, slide decks, templates, style guides, landing pages, and design systems. Grounded in Kostelnick and Roberts's Designing Visual Language and Kostelnick and Hassett's Shaping Information."
license: MIT
metadata:
  woven-mode: visual, written, electronic
  canon: style, delivery
  grounded-in: "Kostelnick and Roberts, Designing Visual Language; Kostelnick and Hassett, Shaping Information (2003)"
---

# Document Design

Kostelnick treats visual design as rhetoric: every typographic, spatial, and graphic choice persuades or fails to. His matrix gives a systematic audit. Look at each *level* of design and ask how it serves each *rhetorical principle*.

## When to use

- Reviewing a full document, deck, template, or site, not just one page.
- Building or auditing a design system or style guide.
- When the content is right but the piece feels untrustworthy, cluttered, or off-tone.

## The matrix

**Levels of design**
- **Intratextual:** the look of the text itself, including type, size, weight, case, and color of words and letters.
- **Intertextual:** how blocks of text relate, including headings, lists, spacing, and alignment.
- **Extratextual:** graphics and images that accompany the text: charts, photos, icons, diagrams.
- **Supratextual:** the whole document: page layout, grids, navigation, covers, consistent design across pages or screens.

**Rhetorical principles**
- **Arrangement:** grouping, order, alignment.
- **Emphasis:** what stands out and why.
- **Clarity:** whether readers can decode it accurately and quickly.
- **Conciseness:** no more visual elements than the job needs.
- **Tone:** the voice the design projects (formal, friendly, urgent, playful).
- **Ethos:** whether the design makes the source credible to *these* readers.

**Conventions**
Kostelnick and Hassett show that visual conventions belong to communities. A convention works because readers already know it. Check whether the piece follows the conventions its readers expect, and whether any departure is worth the learning cost.

## Modes

Every review starts with the same critique. Each finding quotes the work as evidence, names the principle, and ends in a **concrete recommended fix**. Say what's already working, too. The mode decides who applies the fixes, and how.

**Coach mode (step by step).** Present the findings one at a time, most important first. For each one, give the issue, the principle, and the recommended fix. Then let the user choose: *apply it*, *I'll do it*, *skip*, or *explain more*. Wait for their choice before moving on. Change the user's work only when they say "apply it." Close with 2–3 questions they can take into revision.

**Auto mode (deliver the result).** Apply the recommended fixes yourself: apply the design fixes directly (type, spacing, grid, hierarchy), or write exact specs where you can't edit the file. Then re-run this skill's self-check on the result. Return the revised work plus a **change log** that lists what changed, which principle it serves, and why.

**Choosing the mode**
- The user wrote or made the work → **Coach**.
- You (the agent) made it, in this session or as part of the current task → **Auto**.
- Unclear → **Coach**, and ask once: "Did you make this, or should I fix it for you?"
- The user can switch at any time: "coach me" → Coach; "just fix it" or "auto" → Auto. In Auto on the user's own writing, preserve their voice, and keep every change visible in the change log.

## Procedure

1. Name the readers, purpose, and context of use (screen, print, projector, phone).
2. Fill the 4 × 6 matrix. For each cell that matters, write one observation, rated **+ / ○ / −**. Leave cells blank if they're not relevant; don't pad.
3. Identify the 3 most consequential problems, preferring supratextual and intertextual issues (they affect everything) over intratextual nitpicks.
4. List the visual conventions in play and whether they match the readers' community.
5. Recommend fixes, each tied to a cell (e.g., `Supratextual × Arrangement`).

## Output format

```
## Document design audit
Readers: ...   Context: ...

|                | Arrangement | Emphasis | Clarity | Conciseness | Tone | Ethos |
|----------------|-------------|----------|---------|-------------|------|-------|
| Intratextual   |  |  |  |  |  |  |
| Intertextual   |  |  |  |  |  |  |
| Extratextual   |  |  |  |  |  |  |
| Supratextual   |  |  |  |  |  |  |

### Top 3 problems
1. <cell> — ... → fix
### Conventions check
| Convention | Readers expect it? | Keep/Change |
```

## Self-check

Before returning, confirm each item passes. If one fails, fix the output first.

- [ ] Every finding has evidence, a named principle, and a concrete recommended fix; strengths are named.
- [ ] The right mode was used. Coach: the user's work changed only on "apply it." Auto: fixes were applied, the self-check was re-run on the result, and a change log was returned.
- [ ] Matrix cells are filled only where relevant; none are padded.
- [ ] The top three problems prefer supratextual and intertextual issues.
- [ ] Cells that can't be judged from the input are named.
- [ ] Accessibility is checked under Clarity.

## Guardrails

- Lens, not impersonation: "Applying Kostelnick's design matrix…"
- If you can't see the visuals (text-only input), say which cells you can't evaluate and ask for a screenshot or description.
- For charts and graphs specifically, hand off to `data-display`. For images and photo composition, hand off to `image-composition`.
- Check accessibility within Clarity: contrast, type size, color not used as the only signal.

## Sources

- Kostelnick, Charles, and David D. Roberts. *Designing Visual Language: Strategies for Professional Communicators*. 2nd ed. Longman, 2011 (1st ed. 1998).
- Kostelnick, Charles, and Michael Hassett. *Shaping Information: The Rhetoric of Visual Conventions*. Southern Illinois UP, 2003.
- Further reading: Lupton, Ellen. *Thinking with Type*. 2nd ed. 2010; Kimball, Miles A., and Ann R. Hawkins. *Document Design: A Guide for Technical Communicators* (2008).

*Rhetorica is an independent project inspired by these works. It is not affiliated with or endorsed by their authors or publishers.*

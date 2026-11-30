---
name: canons-review
description: "Review a piece through the five classical canons (invention, arrangement, style, memory, delivery) and check its arrangement against the classical parts of an oration. Use to find which stage of composing is weakest, to restructure an argument, or to sequence a full review. Grounded in Cicero's De Inventione and De Oratore and the Rhetorica ad Herennium."
license: MIT
metadata:
  woven-mode: all
  canon: all
  grounded-in: "Cicero, De Inventione; Cicero, De Oratore; Rhetorica ad Herennium"
---

# Canons Review

The five canons describe the work of composing, from finding arguments to presenting them. This lens tells you *which stage* of the work needs attention, so revision effort goes where it pays.

## When to use

- A draft has good pieces but doesn't hold together.
- Someone asks "what's wrong with this?" and the answer isn't a single sentence-level fix.
- To decide the order of a full review (the `full-review` skill uses the canons as its sequence).

## What this lens looks for

1. **Invention (inventio):** Are the best available arguments here? Check the *stasis* questions in order (fact: did it happen? definition: what is it? quality: is it good or bad, justified? procedure: is this the right venue or action?). Find the stasis where the real disagreement sits and confirm the piece argues *there*.
2. **Arrangement (dispositio):** Does the order serve the audience? Compare against the classical parts:
   - *Exordium:* earns attention and goodwill.
   - *Narratio:* states the facts or background.
   - *Partitio:* previews the points.
   - *Confirmatio:* proves the case.
   - *Refutatio:* answers objections.
   - *Peroratio:* sums up and moves to action.
   Not every genre needs every part, but missing a part should be a choice.
3. **Style (elocutio):** Correctness, clarity, appropriateness (decorum) to audience and occasion, and ornament. Judge the *level* of style (plain, middle, grand) against purpose: plain to teach, middle to please, grand to move.
4. **Memory (memoria):** For spoken or presented work: can the speaker hold it? For written and digital work: can the *reader* hold it? Check for memorable structure, repetition of key terms, and retrievable organization.
5. **Delivery (actio):** How the piece reaches its audience: voice and body for speech, format and medium for documents and screens. Route detailed delivery work to `delivery` (oral and nonverbal), `page-structure`, or `document-design`.

## Modes

Every review starts with the same critique. Each finding quotes the work as evidence, names the principle, and ends in a **concrete recommended fix**. Say what's already working, too. The mode decides who applies the fixes, and how.

**Coach mode (step by step).** Present the findings one at a time, most important first. For each one, give the issue, the principle, and the recommended fix. Then let the user choose: *apply it*, *I'll do it*, *skip*, or *explain more*. Wait for their choice before moving on. Change the user's work only when they say "apply it." Close with 2–3 questions they can take into revision.

**Auto mode (deliver the result).** Apply the recommended fixes yourself: rearrange the work's own sections into the recommended order and fill structural gaps the user approves. Then re-run this skill's self-check on the result. Return the revised work plus a **change log** that lists what changed, which principle it serves, and why.

**Choosing the mode**
- The user wrote or made the work → **Coach**.
- You (the agent) made it, in this session or as part of the current task → **Auto**.
- Unclear → **Coach**, and ask once: "Did you make this, or should I fix it for you?"
- The user can switch at any time: "coach me" → Coach; "just fix it" or "auto" → Auto. In Auto on the user's own writing, preserve their voice, and keep every change visible in the change log.

## Procedure

1. Run or read `rhetorical-situation` output first; if none exists, state audience and purpose in one line.
2. Rate each canon **strong / adequate / weak** with one piece of evidence.
3. For invention, name the stasis at issue and whether the piece argues there.
4. For arrangement, map the existing sections onto the classical parts. Show the map as a table and mark missing or misplaced parts.
5. Pick the **weakest canon** and give the two or three highest-leverage fixes for it.
6. Recommend the next lens for each weak canon.

## Output format

```
## Canons review
| Canon       | Rating | Evidence | Next step |
|-------------|--------|----------|-----------|
| Invention   | ... | stasis: ... | ... |
| Arrangement | ... | ... | ... |
| Style       | ... | level: plain/middle/grand | ... |
| Memory      | ... | ... | ... |
| Delivery    | ... | ... | ... |

### Arrangement map
| Classical part | Where it is in the draft | Note |

### Weakest canon: <name>
1. ...
```

## Self-check

Before returning, confirm each item passes. If one fails, fix the output first.

- [ ] Every finding has evidence, a named principle, and a concrete recommended fix; strengths are named.
- [ ] The right mode was used. Coach: the user's work changed only on "apply it." Auto: fixes were applied, the self-check was re-run on the result, and a change log was returned.
- [ ] The stasis at issue is named.
- [ ] The arrangement map uses the draft's actual sections.
- [ ] Only one canon is named weakest, with 2–3 fixes.
- [ ] Restructuring advice was checked against genre expectations.

## Guardrails

- Lens, not impersonation: "Applying Cicero's canons…"
- The parts of an oration are a diagnostic, not a template to force onto every genre. Check genre expectations with `genre-fit` before recommending a restructure.
- Paraphrase classical sources; cite translation used.

## Sources

- Cicero. *De Inventione*. Trans. H. M. Hubbell. Loeb Classical Library, 1949.
- Cicero. *On the Ideal Orator (De Oratore)*. Trans. James M. May and Jakob Wisse. Oxford UP, 2001.
- [Cicero], *Rhetorica ad Herennium*. Trans. Harry Caplan. Loeb Classical Library, 1954.
- Further reading: Crowley, Sharon, and Debra Hawhee. *Ancient Rhetorics for Contemporary Students*.

*Rhetorica is an independent project inspired by these works. It is not affiliated with or endorsed by their authors or publishers.*

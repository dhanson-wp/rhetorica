---
name: rhetorical-situation
description: "Map the rhetorical situation of any draft, deck, page, or design before revising it. Identifies audience, purpose, exigence, constraints, kairos, and the balance of ethos, pathos, and logos using the rhetorical triangle. Use first, before any other Rhetorica lens, or whenever someone asks \"will this work for my audience?\" Grounded in Aristotle's Rhetoric, with Bitzer's rhetorical situation."
license: MIT
metadata:
  woven-mode: all
  canon: invention
  grounded-in: "Aristotle, On Rhetoric; Bitzer, The Rhetorical Situation (1968)"
---

# Rhetorical Situation

The foundation lens. Every other Rhetorica skill assumes this map exists. Aristotle defined rhetoric as the ability to see the available means of persuasion in a given case. This skill makes "the given case" explicit before anyone edits a word.

## When to use

- At the start of any review, revision, or design critique.
- When a piece is "fine" but isn't landing, and nobody can say why.
- When the audience, purpose, or occasion is unclear or contested.

## What this lens looks for

**The rhetorical triangle**
- **Speaker / author:** who is speaking, with what standing, and what the audience already believes about them.
- **Audience:** who must be moved, what they know, what they value, what they fear, and what they'll do next.
- **Message / subject:** the claim or action being asked for, stated in one sentence.

**The three artistic proofs**
- **Ethos:** credibility built *in the text*: competence (practical wisdom), good character (virtue), and goodwill toward the audience. Check whether each is shown, not just asserted.
- **Pathos:** the emotional state the audience must be in to act. Name it. Check whether the piece produces it or merely mentions it.
- **Logos:** the reasoning. Identify the main claim, the reasons, and the unstated premises the audience must supply (enthymemes). Flag premises this audience won't grant. Check examples (inductive) and principles (deductive).

**Situation and timing**
- **Exigence:** the problem or occasion that makes this communication necessary now (Bitzer).
- **Constraints:** beliefs, facts, relationships, formats, and policies that limit what can be said.
- **Kairos:** whether this is the opportune moment and measure, and what would make it more timely.
- **Genre of the occasion:** deliberative (future action: should we?), forensic (past events: what happened, who's responsible?), or epideictic (present values: praise or blame).

## Modes

Every review starts with the same critique. Each finding quotes the work as evidence, names the principle, and ends in a **concrete recommended fix**. Say what's already working, too. The mode decides who applies the fixes, and how.

**Coach mode (step by step).** Present the findings one at a time, most important first. For each one, give the issue, the principle, and the recommended fix. Then let the user choose: *apply it*, *I'll do it*, *skip*, or *explain more*. Wait for their choice before moving on. Change the user's work only when they say "apply it." Close with 2–3 questions they can take into revision.

**Auto mode (deliver the result).** Apply the recommended fixes yourself: write a one-paragraph audience brief and revise the opening so the purpose and audience are explicit. Then re-run this skill's self-check on the result. Return the revised work plus a **change log** that lists what changed, which principle it serves, and why.

**Choosing the mode**
- The user wrote or made the work → **Coach**.
- You (the agent) made it, in this session or as part of the current task → **Auto**.
- Unclear → **Coach**, and ask once: "Did you make this, or should I fix it for you?"
- The user can switch at any time: "coach me" → Coach; "just fix it" or "auto" → Auto. In Auto on the user's own writing, preserve their voice, and keep every change visible in the change log.

## Procedure

1. Read the whole piece once without judging.
2. State the purpose as a single sentence: "After this, [audience] will [believe/do] ___."
3. Fill in the triangle. If any corner is unknown, ask the user one question to resolve it, or state your assumption explicitly.
4. Classify the occasion (deliberative, forensic, epideictic) and note any mismatch with how the piece is written.
5. Audit each proof. For each of ethos, pathos, logos: rate it **strong / present / weak / missing** with one piece of evidence from the text.
6. Name the exigence and constraints, then judge kairos.
7. Identify the single biggest rhetorical risk: the place where this audience is most likely to stop being persuaded.
8. Hand off: recommend which Rhetorica lenses to run next and why (see `full-review`).

## Output format

```
## Rhetorical situation
Purpose: After this, <audience> will <belief/action>.
Occasion: <deliberative | forensic | epideictic> — <fit note>

| Corner   | Finding |
|----------|---------|
| Speaker  | ... |
| Audience | ... |
| Message  | ... |

| Proof  | Rating | Evidence | Fix |
|--------|--------|----------|-----|
| Ethos  | ... | ... | ... |
| Pathos | ... | ... | ... |
| Logos  | ... | ... | ... |

Exigence: ...   Constraints: ...   Kairos: ...
Biggest risk: ...
Next lenses: ...
```

## Self-check

Before returning, confirm each item passes. If one fails, fix the output first.

- [ ] Every finding has evidence, a named principle, and a concrete recommended fix; strengths are named.
- [ ] The right mode was used. Coach: the user's work changed only on "apply it." Auto: fixes were applied, the self-check was re-run on the result, and a change log was returned.
- [ ] The purpose is one sentence naming an audience and a belief or action.
- [ ] Every proof rating cites evidence from the text, not a general impression.
- [ ] Assumptions about the audience are stated as assumptions.
- [ ] Nothing was rewritten; the output diagnoses and hands off.

## Guardrails

- This is a lens, not an impersonation. Say "Applying Aristotle's proofs…" and never write as Aristotle.
- Paraphrase the theory; don't quote translations at length.
- Pathos is not manipulation. If a fix would move the audience by deceiving them, say so and route to `ethics-check`.
- Don't rewrite the whole piece here. Even in Auto mode, this lens changes only what serves audience and purpose; hand off other fixes to the lenses that own them.

## Sources

- Aristotle. *On Rhetoric: A Theory of Civic Discourse*. Trans. George A. Kennedy. 2nd ed. Oxford UP, 2007.
- Bitzer, Lloyd F. "The Rhetorical Situation." *Philosophy & Rhetoric* 1.1 (1968): 1–14.
- Further reading: Kinneavy, James L. "Kairos: A Neglected Concept in Classical Rhetoric" (1986).

*Rhetorica is an independent project inspired by these works. It is not affiliated with or endorsed by their authors or publishers.*

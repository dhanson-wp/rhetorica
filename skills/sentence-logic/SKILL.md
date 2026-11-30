---
name: sentence-logic
description: "Read sentences for how their form carries meaning, covering the logical relationships built by syntax, subordination, coordination, and rhythm, and recommend how to reshape them so structure matches meaning. Coach mode walks the writer through each fix; Auto mode applies them. Use for close reading, polishing key sentences (openings, theses, headlines, CTAs), or teaching sentence craft. Grounded in Stanley Fish's How to Write a Sentence."
license: MIT
metadata:
  woven-mode: written
  canon: style
  grounded-in: "Fish, How to Write a Sentence: And How to Read One (2011)"
---

# Sentence Logic

Fish's claim: a sentence is a structure of logical relationships, and form comes before content. Learn to see the *shape* of a sentence (what's subordinate to what, what's added to what) and you can make any content take that shape. This lens works on the sentences that matter most.

## When to use

- Polishing the high-stakes sentences: the first line, the thesis, the headline, the ask, the last line.
- When a sentence is grammatical but limp, muddled, or says the wrong thing by emphasis.
- Close reading a sentence someone admires, to learn why it works.

## What this lens looks for

1. **Logical form:** strip the content and name the structure: cause→effect, claim + qualification, contrast, sequence, condition, concession. Does the structure match the intended relationship?
2. **Subordination vs. coordination:** what the syntax makes primary (main clause) and secondary (subordinate clauses, phrases). Is the important idea in the main clause?
3. **Style family:** Fish describes broad families:
   - **Subordinating:** a hierarchy of clauses that ranks ideas and controls time and causation.
   - **Additive:** clauses accumulate in sequence, giving an impression of experience unfolding.
   - **Satiric/compressed:** tight, balanced, or antithetical forms that judge and cut.
   Is the chosen family right for the moment?
4. **Endings and emphasis:** what the sentence lands on.
5. **Rhythm:** sentence length variety, parallelism, and balance.

## Modes

Every review starts with the same critique. Each finding quotes the work as evidence, names the principle, and ends in a **concrete recommended fix**. Say what's already working, too. The mode decides who applies the fixes, and how.

**Coach mode (step by step).** Present the findings one at a time, most important first. For each one, give the issue, the principle, and the recommended fix. Then let the user choose: *apply it*, *I'll do it*, *skip*, or *explain more*. Wait for their choice before moving on. Change the user's work only when they say "apply it." Close with 2–3 questions they can take into revision.

**Auto mode (deliver the result).** Apply the recommended fixes yourself: rewrite the selected sentences into the recommended forms. Then re-run this skill's self-check on the result. Return the revised work plus a **change log** that lists what changed, which principle it serves, and why.

**Choosing the mode**
- The user wrote or made the work → **Coach**.
- You (the agent) made it, in this session or as part of the current task → **Auto**.
- Unclear → **Coach**, and ask once: "Did you make this, or should I fix it for you?"
- The user can switch at any time: "coach me" → Coach; "just fix it" or "auto" → Auto. In Auto on the user's own writing, preserve their voice, and keep every change visible in the change log.

## Procedure

1. Select the sentences that matter (default: first and last sentence of the piece and of each section, plus any thesis or call to action). Don't line-edit everything.
2. For each, write its bare logical form, e.g., `Although X, Y, because Z.`
3. State the intended relationship. Mark mismatches.
4. Describe 2–3 alternative *forms* the writer could try (e.g., "lead with the concession, end on the claim"), each with what it would emphasize. Describe the shape; don't write the sentence.
5. Give **one** illustrative rewrite for the single most important sentence, labeled as an example.
6. Recommend one form per sentence as the fix. Ask the writer which relationship they mean if the sentence is ambiguous.
7. **Auto mode:** write 2–3 full rewrites per sentence, each labeled with its structure, and recommend one.

## Output format

```
## Sentence logic
### Sentence 1
Original: "..."
Form: <bare structure>   Family: <subordinating | additive | compressed>
Intended relationship: ...   Mismatch: ...
Forms to try:
- (subordinating) lead with <x>, end on <y> — emphasizes ...
- (additive) <describe> — emphasizes ...
### One example (illustration only, most important sentence)
"..."
### Questions for your revision
1. ...

(Auto mode: 2–3 full rewrites per sentence, plus a recommendation.)
```

## Self-check

Before returning, confirm each item passes. If one fails, fix the output first.

- [ ] Every finding has evidence, a named principle, and a concrete recommended fix; strengths are named.
- [ ] The right mode was used. Coach: the user's work changed only on "apply it." Auto: fixes were applied, the self-check was re-run on the result, and a change log was returned.
- [ ] Only high-stakes sentences were reviewed.
- [ ] Each suggested form (and any Auto-mode rewrite) names what it would emphasize.
- [ ] No new claims were introduced.
- [ ] No examples from Fish's book were reproduced.

## Guardrails

- Lens, not impersonation: "Applying Fish's sentence analysis…"
- Fish illustrates with famous sentences. Don't reproduce his examples or commentary; quote the user's sentences instead.
- Preserve the author's meaning and voice. Changing form shouldn't smuggle in new claims.
- For mechanical clarity edits across a whole document, use `clarity-revision` instead.

## Sources

- Fish, Stanley. *How to Write a Sentence: And How to Read One*. Harper, 2011.

*Rhetorica is an independent project inspired by these works. It is not affiliated with or endorsed by their authors or publishers.*

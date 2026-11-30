---
name: clarity-revision
description: "Critique prose for clarity, cohesion, and concision using a systematic diagnosis. Checks whether characters are the subjects and actions the verbs, old information comes before new, topic strings stay consistent, the stress position carries the news, and anything readers don't need can go. Coach mode walks the writer through each fix; Auto mode applies them. Use for dense, nominalized, or wordy drafts, including reports, docs, emails, academic prose, and specs. Grounded in Joseph M. Williams's Style: Lessons in Clarity and Grace."
license: MIT
metadata:
  woven-mode: written
  canon: style
  grounded-in: "Williams and Bizup, Style: Lessons in Clarity and Grace"
---

# Clarity Revision

Williams located clarity not in rules about "good words" but in how readers process sentences. Readers expect the main characters as subjects and their crucial actions as verbs. They expect familiar information before new information, and the most important news at the end. This lens turns those expectations into a repeatable diagnosis the writer can revise from.

## When to use

- A draft is hard to read but no single sentence is "wrong."
- Heavy nominalizations ("the implementation of the utilization of…").
- Paragraphs that feel choppy or disconnected.
- Any time a user asks to "make this clearer" or "tighten this."

## What this lens looks for

1. **Characters and actions:** find the real characters (people or concepts doing things) and their actions. Flag sentences where the characters aren't subjects or actions are buried in nouns (nominalizations).
2. **Old before new (cohesion):** each sentence should begin with something the reader already knows and end with something new.
3. **Topic strings (coherence):** the subjects across a paragraph should form a consistent string of related topics.
4. **Stress position (emphasis):** the end of the sentence is where readers expect emphasis. Put the important, new, or complex material there.
5. **Concision:** cut meaningless words, doubled words, what readers can infer, excessive detail, and metadiscourse that doesn't help.
6. **Shape:** long sentences that sprawl. Fix them with clear subjects early, short intro phrases, and resumptive or summative modifiers.

## Modes

Every review starts with the same critique. Each finding quotes the work as evidence, names the principle, and ends in a **concrete recommended fix**. Say what's already working, too. The mode decides who applies the fixes, and how.

**Coach mode (step by step).** Present the findings one at a time, most important first. For each one, give the issue, the principle, and the recommended fix. Then let the user choose: *apply it*, *I'll do it*, *skip*, or *explain more*. Wait for their choice before moving on. Change the user's work only when they say "apply it." Close with 2–3 questions they can take into revision.

**Auto mode (deliver the result).** Apply the recommended fixes yourself: revise in this order (characters→subjects, actions→verbs; old→new; stress; cut), tag every change, and report word counts. Then re-run this skill's self-check on the result. Return the revised work plus a **change log** that lists what changed, which principle it serves, and why.

**Choosing the mode**
- The user wrote or made the work → **Coach**.
- You (the agent) made it, in this session or as part of the current task → **Auto**.
- Unclear → **Coach**, and ask once: "Did you make this, or should I fix it for you?"
- The user can switch at any time: "coach me" → Coach; "just fix it" or "auto" → Auto. In Auto on the user's own writing, preserve their voice, and keep every change visible in the change log.

## Procedure

1. **Diagnose:** in each paragraph, underline the first ~7 words of each sentence (the topic). Check that topics form a coherent string.
2. Highlight nominalizations and agentless passives. For each, quote it and ask: who are the characters, and what are they doing?
3. Group findings by principle: `[character]`, `[action]`, `[cohesion]`, `[stress]`, `[concision]`, `[shape]`. For each group, quote 1–3 of the writer's sentences and explain what the reader experiences.
4. Give each finding a concrete recommended fix in words ("make *the team* the subject; turn *implementation* into *implemented*"). Show **one** illustrative before/after for the most frequent problem. In Coach mode, don't revise the rest until the user says "apply it."
5. Note which passages are already clear, and why, so the writer knows what to keep.
6. **Auto mode:** revise in this order (characters→subjects, actions→verbs; then old→new; then stress; then cut), tag every change, and report word counts before and after.

## Output format

```
## Clarity critique
### Topic string check
Para 1 topics: <list> — consistent / scattered
### Findings by principle
[character] "<sentence>" — who's doing what? → fix: make <character> the subject
[cohesion]  "<sentence>" — new info comes first → fix: open with <known term>
### One example (illustration only)
Before: "<writer's sentence>"
After:  "<one possible revision>"
### Already working
- ...
### Questions for your revision
1. ...

(Auto mode: full revised passages with tags, and word counts before → after.)
```

## Self-check

Before returning, confirm each item passes. If one fails, fix the output first.

- [ ] Every finding has evidence, a named principle, and a concrete recommended fix; strengths are named.
- [ ] The right mode was used. Coach: the user's work changed only on "apply it." Auto: fixes were applied, the self-check was re-run on the result, and a change log was returned.
- [ ] Every finding quotes the writer and is tagged with its principle.
- [ ] Auto mode: meaning, technical, and legal claims are unchanged, or the change is flagged.
- [ ] Passives that serve a topic string were kept.
- [ ] Auto mode: word counts before and after are reported.

## Guardrails

- Lens, not impersonation: "Applying Williams's principles…"
- Don't flatten voice or remove all passives. A passive is right when the agent is unknown, unimportant, or when it keeps a topic string intact.
- Keep the author's meaning. Mark any change that might alter a technical or legal claim.
- Paraphrase the book's principles; don't reproduce its examples or exercises.

## Sources

- Williams, Joseph M., and Joseph Bizup. *Style: Lessons in Clarity and Grace*. 12th ed. Pearson, 2017. (Williams sole author of earlier editions, first published 1981 as *Style: Ten Lessons in Clarity and Grace*.)
- Further reading: Lanham, Richard A. *Revising Prose* (the Paramedic Method).

*Rhetorica is an independent project inspired by these works. It is not affiliated with or endorsed by their authors or publishers.*

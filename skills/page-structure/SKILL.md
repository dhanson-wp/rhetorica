---
name: page-structure
description: "Check whether a page or screen makes its logical structure visible through headings, chunking, lists, white space, indentation, and emphasis, moving text from visually uninformative to visually informative. Use for documentation, READMEs, emails, web pages, reports, and any long text that readers scan. Grounded in Stephen A. Bernhardt's \"Seeing the Text.\""
license: MIT
metadata:
  woven-mode: written, visual, electronic
  canon: arrangement
  grounded-in: "Bernhardt, Seeing the Text (1986)"
---

# Page Structure

Bernhardt argued that texts sit on a continuum. At one end is visually uninformative prose, where readers must build the structure in their heads. At the other end is visually informative text, where the page itself shows what goes with what and what matters most. This lens moves a draft toward the informative end when the reader's task calls for it.

## When to use

- Documentation, how-tos, policies, READMEs, onboarding pages.
- Long emails and reports that readers skim before they read.
- When readers say "I couldn't find…" or "I missed the part where…"

## What this lens looks for

1. **Reader task:** will readers read straight through, scan, look up, or follow steps? The right amount of visual structure depends on the task.
2. **Chunking:** content grouped into units that match its logical units (one idea, one step, one option per chunk).
3. **Headings:** present, informative (they say something rather than label), parallel, and showing hierarchy.
4. **Lists:** used for parallel items, steps, and options; not used for connected argument that needs prose.
5. **White space and indentation:** separate chunks and show subordination.
6. **Emphasis:** bold, italics, callouts used sparingly and consistently to mark what readers must not miss.
7. **Visual–logical match:** does the visual structure *mirror* the logical structure? Mismatches (e.g., a subordinate point formatted as a peer heading) mislead readers.

## Modes

Every review starts with the same critique. Each finding quotes the work as evidence, names the principle, and ends in a **concrete recommended fix**. Say what's already working, too. The mode decides who applies the fixes, and how.

**Coach mode (step by step).** Present the findings one at a time, most important first. For each one, give the issue, the principle, and the recommended fix. Then let the user choose: *apply it*, *I'll do it*, *skip*, or *explain more*. Wait for their choice before moving on. Change the user's work only when they say "apply it." Close with 2–3 questions they can take into revision.

**Auto mode (deliver the result).** Apply the recommended fixes yourself: reformat the full text into the recommended structure. Then re-run this skill's self-check on the result. Return the revised work plus a **change log** that lists what changed, which principle it serves, and why.

**Choosing the mode**
- The user wrote or made the work → **Coach**.
- You (the agent) made it, in this session or as part of the current task → **Auto**.
- Unclear → **Coach**, and ask once: "Did you make this, or should I fix it for you?"
- The user can switch at any time: "coach me" → Coach; "just fix it" or "auto" → Auto. In Auto on the user's own writing, preserve their voice, and keep every change visible in the change log.

## Procedure

1. State the reader's task and place the current draft on the continuum (**uninformative / partly informative / informative**).
2. Write the logical outline of the content (what the structure *is*).
3. Write the visual outline (what the page *shows*: headings, lists, breaks).
4. Compare the two and list every mismatch.
5. Propose a revised visual structure as a skeleton of headings and chunks only. In Auto mode, reformat the full text.
6. Flag anything over-formatted, where bullets have broken a connected argument into fragments.

## Output format

```
## Page structure
Reader task: <read | scan | look up | do>
Continuum position: ...

| Logical structure | Visual structure | Match? |

### Proposed skeleton
# H1 ...
## H2 ...
- ...

Over-formatting to undo: ...
```

## Self-check

Before returning, confirm each item passes. If one fails, fix the output first.

- [ ] Every finding has evidence, a named principle, and a concrete recommended fix; strengths are named.
- [ ] The right mode was used. Coach: the user's work changed only on "apply it." Auto: fixes were applied, the self-check was re-run on the result, and a change log was returned.
- [ ] The reader's task is named before any formatting advice.
- [ ] Logical and visual outlines are compared side by side.
- [ ] Over-formatting is flagged, not just under-formatting.
- [ ] Heading advice uses real heading levels, for accessibility.

## Guardrails

- Lens, not impersonation: "Applying Bernhardt's visual-informativeness continuum…"
- More formatting isn't always better. Argument and narrative often need paragraphs.
- Match the medium's conventions (Markdown, HTML, Word, slides). Check accessibility: real heading levels, not just bold text.

## Sources

- Bernhardt, Stephen A. "Seeing the Text." *College Composition and Communication* 37.1 (1986): 66–78.
- Further reading: Redish, Janice (Ginny). *Letting Go of the Words: Writing Web Content That Works*. 2nd ed. 2012.

*Rhetorica is an independent project inspired by these works. It is not affiliated with or endorsed by their authors or publishers.*

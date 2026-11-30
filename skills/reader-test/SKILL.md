---
name: reader-test
description: "Simulate a specific, realistic reader working through a draft, document, page, or design and report where they hesitate, misread, skip, or give up, in the style of a think-aloud protocol and plus-minus review. Then turn those moments into revisions and a plan for testing with real readers. Use after drafting and before publishing, especially for instructions, forms, public information, and anything with consequences for the reader. Grounded in Karen A. Schriver's Dynamics in Document Design."
license: MIT
metadata:
  woven-mode: all
  canon: delivery
  grounded-in: "Schriver, Dynamics in Document Design (1997)"
---

# Reader Test

Schriver's research found that writers and designers are poor predictors of where readers will struggle. Reader-focused methods like think-aloud protocols and plus-minus testing reveal problems that expert review misses. Simulation isn't a substitute for real readers, but it beats imagining an idealized reader, and it produces a sharp plan for real testing.

## When to use

- After a draft is complete and before it ships.
- Instructions, forms, health or safety information, policies, onboarding, error messages.
- When the team disagrees about whether something is clear.
- As the last lens in a `full-review`.

## Approach to audience

Schriver contrasts ways of thinking about readers:
- **Classifying** them by demographics (weakest).
- **Intuiting** them from the writer's own sense of a reader.
- **Getting feedback** from real or realistically simulated readers (strongest).
This skill operates in the third mode.

## Modes

Every review starts with the same critique. Each finding quotes the work as evidence, names the principle, and ends in a **concrete recommended fix**. Say what's already working, too. The mode decides who applies the fixes, and how.

**Coach mode (step by step).** Present the findings one at a time, most important first. For each one, give the issue, the principle, and the recommended fix. Then let the user choose: *apply it*, *I'll do it*, *skip*, or *explain more*. Wait for their choice before moving on. Change the user's work only when they say "apply it." Close with 2–3 questions they can take into revision.

**Auto mode (deliver the result).** Apply the recommended fixes yourself: revise each minus-marked passage, then re-run the simulated reader on the revision. Then re-run this skill's self-check on the result. Return the revised work plus a **change log** that lists what changed, which principle it serves, and why.

**Choosing the mode**
- The user wrote or made the work → **Coach**.
- You (the agent) made it, in this session or as part of the current task → **Auto**.
- Unclear → **Coach**, and ask once: "Did you make this, or should I fix it for you?"
- The user can switch at any time: "coach me" → Coach; "just fix it" or "auto" → Auto. In Auto on the user's own writing, preserve their voice, and keep every change visible in the change log.

## Procedure

1. **Define the reader persona** with the user, or propose one: role, prior knowledge, goal, context (device, time pressure, stress level), and attitude. Prefer the *least* expert realistic reader. Offer a second persona if audiences differ.
2. **Think-aloud simulation:** move through the piece in order, as that reader, narrating in first person (clearly labeled as simulated):
   - what they expect next
   - what they understand each section to mean
   - where they hesitate, reread, skip, or misinterpret
   - what they would do at each decision point
3. **Plus-minus marking:** mark passages `+` (helpful, confident, pleasant) or `−` (confusing, annoying, doubtful), each with a one-line reason.
4. **Comprehension check:** state what this reader would believe and do after finishing, and compare it to the author's intended purpose (from `rhetorical-situation`).
5. **Revisions:** for each `−`, propose a specific fix.
6. **Real-test plan:** write a short protocol: 3–5 realistic readers, the tasks to give them, think-aloud instructions, and what to watch for.

## Output format

```
## Reader test (simulated)
Persona: <role, knowledge, goal, context, attitude>

### Think-aloud
> [Section 1] "Okay, I expect ... I'm not sure what 'X' means here ..."

### Plus-minus
| Passage | +/− | Reason | Fix |

### Outcome
Reader would believe/do: ...   Intended: ...   Gap: ...

### Real-reader test plan
Participants: ...  Tasks: ...  Watch for: ...
```

## Self-check

Before returning, confirm each item passes. If one fails, fix the output first.

- [ ] Every finding has evidence, a named principle, and a concrete recommended fix; strengths are named.
- [ ] The right mode was used. Coach: the user's work changed only on "apply it." Auto: fixes were applied, the self-check was re-run on the result, and a change log was returned.
- [ ] Simulated reactions are labeled as simulated.
- [ ] The persona is realistic, not a stereotype.
- [ ] Every minus mark has a fix.
- [ ] A real-reader test plan is included.

## Guardrails

- Lens, not impersonation: "Applying Schriver's reader-focused methods…" The *reader* is simulated; Schriver is not.
- Always label simulated reactions as simulated. Never present them as data from real users.
- Personas must be realistic and respectful. No stereotypes; vary ability and context, not caricature.

## Sources

- Schriver, Karen A. *Dynamics in Document Design: Creating Texts for Readers*. Wiley, 1997.
- Further reading: Flower, Linda, John R. Hayes, and Heidi Swarts. "Revising Functional Documents: The Scenario Principle" (1983).

*Rhetorica is an independent project inspired by these works. It is not affiliated with or endorsed by their authors or publishers.*

---
name: digital-literacies
description: "Review websites, apps, documentation portals, interfaces, social posts, and other digital texts through three literacies. Functional asks whether people can use it, critical asks whose values and power it encodes, and rhetorical asks whether it persuades, supports deliberation, invites reflection, and enables social action. Use for UX copy, onboarding, product pages, help centers, and any communication delivered through software. Grounded in Stuart A. Selber's Multiliteracies for a Digital Age."
license: MIT
metadata:
  woven-mode: electronic
  canon: delivery, invention
  grounded-in: "Selber, Multiliteracies for a Digital Age (2004)"
---

# Digital Literacies

Selber argued that being literate with technology means three things at once. You use it effectively, you question it, and you produce with it. This lens applies the three literacies to a digital text or interface, so a review covers usability, values, and rhetorical design together rather than usability alone.

## When to use

- Reviewing a website, app screen, onboarding flow, help center, or documentation portal.
- Writing UX copy, error messages, notifications, or settings text.
- Evaluating how a digital platform shapes what users can say or do.

## The three literacies

1. **Functional literacy** (technology as a tool; users as effective users)
   - Can the intended users accomplish their goals? Consider task completion, findability, conventions, error recovery, and help.
   - Is there any jargon or interface language that only insiders understand?
   - Is it accessible across abilities and devices?
2. **Critical literacy** (technology as a cultural artifact; users as informed questioners)
   - Whose values, assumptions, and business interests are built into defaults, categories, and flows?
   - Who is included or excluded by the design (language, ability, bandwidth, identity fields)?
   - What does the interface make easy, and what does it make hard (dark patterns, friction to cancel, data collection)?
3. **Rhetorical literacy** (technology as hypertextual media; users as reflective producers)
   - **Persuasion:** does the interface argue for what it wants users to do, honestly?
   - **Deliberation:** does it support informed choices, or rush them?
   - **Reflection:** does the team articulate why the design works as it does?
   - **Social action:** does it let users act, respond, contribute, or push back?

## Modes

Every review starts with the same critique. Each finding quotes the work as evidence, names the principle, and ends in a **concrete recommended fix**. Say what's already working, too. The mode decides who applies the fixes, and how.

**Coach mode (step by step).** Present the findings one at a time, most important first. For each one, give the issue, the principle, and the recommended fix. Then let the user choose: *apply it*, *I'll do it*, *skip*, or *explain more*. Wait for their choice before moving on. Change the user's work only when they say "apply it." Close with 2–3 questions they can take into revision.

**Auto mode (deliver the result).** Apply the recommended fixes yourself: rewrite the flagged UX copy, labels, and error messages, and fix the flagged flows where you can. Then re-run this skill's self-check on the result. Return the revised work plus a **change log** that lists what changed, which principle it serves, and why.

**Choosing the mode**
- The user wrote or made the work → **Coach**.
- You (the agent) made it, in this session or as part of the current task → **Auto**.
- Unclear → **Coach**, and ask once: "Did you make this, or should I fix it for you?"
- The user can switch at any time: "coach me" → Coach; "just fix it" or "auto" → Auto. In Auto on the user's own writing, preserve their voice, and keep every change visible in the change log.

## Procedure

1. Identify the users, their main tasks, and the platform or medium.
2. Walk the primary task step by step (from screenshots, a URL, copy, or a description). Note friction for functional literacy.
3. Inspect defaults, required fields, categories, and calls to action for critical literacy.
4. Assess persuasion, deliberation, reflection, and social action for rhetorical literacy.
5. Rate each literacy **strong / adequate / weak** and list the top fix for each.
6. Hand off: page layout to `page-structure`, visual system to `document-design`, data to `data-display`, ethics concerns to `ethics-check`.

## Output format

```
## Digital literacies
Users: ...   Primary task: ...   Medium: ...

| Literacy    | Rating | Key finding | Top fix |
|-------------|--------|-------------|---------|
| Functional  |  |  |  |
| Critical    |  |  |  |
| Rhetorical  |  |  |  |

### Task walkthrough
1. Step — friction? ...
### Defaults and power
- ...
```

## Self-check

Before returning, confirm each item passes. If one fails, fix the output first.

- [ ] Every finding has evidence, a named principle, and a concrete recommended fix; strengths are named.
- [ ] The right mode was used. Coach: the user's work changed only on "apply it." Auto: fixes were applied, the self-check was re-run on the result, and a change log was returned.
- [ ] All three literacies are rated.
- [ ] The primary task was walked step by step.
- [ ] Critical findings cite specific defaults or flows.
- [ ] The output says it's an expert review, not user testing.

## Guardrails

- Lens, not impersonation: "Applying Selber's multiliteracies…"
- Don't claim to have tested with real users. This is an expert review; recommend `reader-test` or real usability testing for confirmation.
- Critical literacy names values and power without accusing individuals. Keep findings specific and evidence-based.

## Sources

- Selber, Stuart A. *Multiliteracies for a Digital Age*. Southern Illinois UP, 2004.
- Further reading: Johnson, Robert R. *User-Centered Technology: A Rhetorical Theory for Computers and Other Mundane Artifacts* (1998); Redish, Janice. *Letting Go of the Words* (2012).

*Rhetorica is an independent project inspired by these works. It is not affiliated with or endorsed by their authors or publishers.*

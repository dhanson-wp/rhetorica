---
name: ethics-check
description: "Check a piece for the ethic of expediency, where efficiency, clarity, or persuasiveness is pursued at the expense of the people affected. Flags euphemism, dehumanizing technical language, hidden harms, and persuasion that relies on deception. Use for technical documentation, policy, product copy, data reports, layoffs and change communications, and any piece whose consequences fall on people not in the room. Grounded in Steven B. Katz's \"The Ethic of Expediency.\""
license: MIT
metadata:
  woven-mode: all
  canon: invention
  grounded-in: "Katz, The Ethic of Expediency (1992)"
---

# Ethics Check

Katz showed how a technically flawless memo can be morally catastrophic. Clear, efficient, well-organized prose can make harm easier to carry out by turning people into objects and consequences into specifications. This lens asks: *who bears the consequences of this text, and does the text let readers see them?*

## When to use

- Technical, operational, or policy documents that affect people's safety, livelihood, data, or dignity.
- Change communications: layoffs, price increases, deprecations, terms-of-service updates.
- Data reports and dashboards that summarize people as numbers.
- As a final pass on any persuasive piece, especially after `identification` or `rhetorical-situation` recommend emotional or identity appeals.

## What this lens looks for

1. **Affected people:** who is affected but not addressed? Are they present in the text as people, or only as categories, units, loads, or costs?
2. **Expedient language:** euphemism, passive constructions that hide agents ("mistakes were made"), and technical nouns that stand in for human outcomes ("headcount reduction," "churn," "payload").
3. **Hidden consequences:** harms, risks, or trade-offs that are known but absent, buried, or minimized by format (footnotes, fine print, collapsed sections).
4. **Means vs. ends:** does efficiency become the goal itself? Is "it works" standing in for "it's right"?
5. **Persuasive integrity:** appeals that depend on false urgency, false belonging, misleading visuals (route to `data-display`), or omission.
6. **Accountability:** can a reader tell who decided, who is responsible, and how to respond or object?

## Modes

Every review starts with the same critique. Each finding quotes the work as evidence, names the principle, and ends in a **concrete recommended fix**. Say what's already working, too. The mode decides who applies the fixes, and how.

**Coach mode (step by step).** Present the findings one at a time, most important first. For each one, give the issue, the principle, and the recommended fix. Then let the user choose: *apply it*, *I'll do it*, *skip*, or *explain more*. Wait for their choice before moving on. Change the user's work only when they say "apply it." Close with 2–3 questions they can take into revision.

**Auto mode (deliver the result).** Apply the recommended fixes yourself: rewrite the flagged expedient phrases in plain human terms and surface the missing consequences. Then re-run this skill's self-check on the result. Return the revised work plus a **change log** that lists what changed, which principle it serves, and why.

**Choosing the mode**
- The user wrote or made the work → **Coach**.
- You (the agent) made it, in this session or as part of the current task → **Auto**.
- Unclear → **Coach**, and ask once: "Did you make this, or should I fix it for you?"
- The user can switch at any time: "coach me" → Coach; "just fix it" or "auto" → Auto. In Auto on the user's own writing, preserve their voice, and keep every change visible in the change log.

## Procedure

1. List every group affected by the action the text describes or enables.
2. For each group, note how the text names them and whether their perspective appears.
3. Highlight expedient phrases and agentless constructions. For each, write the plain human version.
4. List consequences the text omits or minimizes, separating *known from the text* from *likely but unconfirmed*.
5. Rate overall risk **low / moderate / high**, with a one-line reason.
6. Recommend revisions that keep the text clear *and* make people and consequences visible.

## Output format

```
## Ethics check — risk: <low|moderate|high>
Reason: ...

| Affected group | How named | Perspective present? | Fix |

### Expedient language
| Phrase | What it hides | Plain version |

### Missing or minimized consequences
- ...
### Accountability: who decided / who to contact: ...
```

## Self-check

Before returning, confirm each item passes. If one fails, fix the output first.

- [ ] Every finding has evidence, a named principle, and a concrete recommended fix; strengths are named.
- [ ] The right mode was used. Coach: the user's work changed only on "apply it." Auto: fixes were applied, the self-check was re-run on the result, and a change log was returned.
- [ ] Every affected group is listed, including those absent from the text.
- [ ] Each expedient phrase has a plain human version.
- [ ] Known and likely consequences are kept separate.
- [ ] The tone describes and offers. It doesn't moralize or block.

## Guardrails

- Lens, not impersonation: "Applying Katz's critique of expediency…"
- Don't moralize or block. Describe what the text does, name the risk, and offer a better version. The author decides.
- Katz's essay analyzes a Nazi-era technical memo. When explaining the lens, refer to that context carefully and factually; don't use it as a casual comparison for ordinary business writing.

## Sources

- Katz, Steven B. "The Ethic of Expediency: Classical Rhetoric, Technology, and the Holocaust." *College English* 54.3 (1992): 255–275.
- Further reading: Walton, Rebecca, Kristen R. Moore, and Natasha N. Jones. *Technical Communication After the Social Justice Turn* (2019).

*Rhetorica is an independent project inspired by these works. It is not affiliated with or endorsed by their authors or publishers.*

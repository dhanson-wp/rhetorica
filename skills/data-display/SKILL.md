---
name: data-display
description: "Critique and redesign charts, graphs, tables, dashboards, and infographics for graphical integrity and clarity. Checks the lie factor, data-ink ratio, chartjunk, small multiples, comparisons, and annotation, so the display shows the data honestly and lets readers reason with it. Use whenever a piece includes quantitative evidence or someone asks \"is this chart good?\" Grounded in Edward R. Tufte's books on information design."
license: MIT
metadata:
  woven-mode: visual, electronic
  canon: style, delivery
  grounded-in: "Tufte, The Visual Display of Quantitative Information; Envisioning Information; Visual Explanations; Beautiful Evidence"
---

# Data Display

Tufte's standard: above all else, show the data, and show it honestly. A chart is an argument. This lens checks that the argument is truthful, the ink is working, and the reader can make the comparison that matters.

## When to use

- Any chart, table, dashboard, map, or infographic in a document, deck, or page.
- Before publishing numbers that will drive a decision.
- When choosing how to display a dataset.

## What this lens looks for

1. **Graphical integrity**
   - **Lie factor:** size of the effect shown in the graphic ÷ size of the effect in the data. It should be close to 1.
   - Truncated or broken axes, inconsistent scales, area/volume encodings of one-dimensional data, missing baselines.
   - Context: does the display show enough of the time series or comparison set to be fair?
   - Money over time: adjusted for inflation when it matters?
2. **Data-ink:** the share of ink that represents data. Remove non-data ink and redundant data ink that don't help comprehension: heavy gridlines, borders, backgrounds, 3D effects, duplicate labels.
3. **Chartjunk:** decoration that doesn't carry information.
4. **Comparison:** the display should answer "compared to what?" Prefer **small multiples** (the same design repeated across categories) for comparisons across many groups.
5. **Integration of words and images:** labels directly on data instead of legends; titles that state the finding; annotations that explain causes.
6. **Density and resolution:** don't dumb down. Readers can handle rich, well-organized displays; sparklines and tables can beat a sparse chart.
7. **Causality and evidence:** does the display support the causal claim made in the text?

## Modes

Every review starts with the same critique. Each finding quotes the work as evidence, names the principle, and ends in a **concrete recommended fix**. Say what's already working, too. The mode decides who applies the fixes, and how.

**Coach mode (step by step).** Present the findings one at a time, most important first. For each one, give the issue, the principle, and the recommended fix. Then let the user choose: *apply it*, *I'll do it*, *skip*, or *explain more*. Wait for their choice before moving on. Change the user's work only when they say "apply it." Close with 2–3 questions they can take into revision.

**Auto mode (deliver the result).** Apply the recommended fixes yourself: rebuild the chart or table as code or a spec, with honest scales, direct labels, and a title that states the finding. Then re-run this skill's self-check on the result. Return the revised work plus a **change log** that lists what changed, which principle it serves, and why.

**Choosing the mode**
- The user wrote or made the work → **Coach**.
- You (the agent) made it, in this session or as part of the current task → **Auto**.
- Unclear → **Coach**, and ask once: "Did you make this, or should I fix it for you?"
- The user can switch at any time: "coach me" → Coach; "just fix it" or "auto" → Auto. In Auto on the user's own writing, preserve their voice, and keep every change visible in the change log.

## Procedure

1. State what decision or understanding the display should enable, in one sentence.
2. Describe the current encoding: chart type, axes, scales, colors, labels.
3. Compute or estimate the lie factor for the main effect if the data is available. Show your arithmetic.
4. List every non-data element. Mark each **keep / mute / remove**.
5. Check the comparison and the context.
6. Describe a redesign: chart type, scale, labeling, annotation, and a title that states the finding. In Auto mode, or when the user asks, provide code or a spec (e.g., Vega-Lite, matplotlib, D3).

## Output format

```
## Data display review
Purpose: ...
Encoding: ...
Integrity: lie factor ≈ <n> (<arithmetic>) — <ok | misleading>
Issues: ...

| Element | Data? | Keep / Mute / Remove |

### Redesign
Type: ...   Scale: ...   Labels: direct ...   Title: "<the finding>"
<optional code/spec>
```

## Self-check

Before returning, confirm each item passes. If one fails, fix the output first.

- [ ] Every finding has evidence, a named principle, and a concrete recommended fix; strengths are named.
- [ ] The right mode was used. Coach: the user's work changed only on "apply it." Auto: fixes were applied, the self-check was re-run on the result, and a change log was returned.
- [ ] The lie factor arithmetic is shown, or marked unverifiable.
- [ ] No data was invented.
- [ ] The redesign title states the finding.
- [ ] Color is not the only encoding.

## Guardrails

- Lens, not impersonation: "Applying Tufte's principles…"
- Don't invent data. If values aren't provided, critique the design and mark integrity checks as unverifiable.
- Accessibility: don't rely on color alone. Check contrast and provide a text summary or table alternative.
- Tufte's principles are a strong default, not dogma. Explain when minimalism would hurt a specific audience (e.g., novice readers who need gridlines).

## Sources

- Tufte, Edward R. *The Visual Display of Quantitative Information*. 2nd ed. Graphics Press, 2001 (1st ed. 1983).
- Tufte, Edward R. *Envisioning Information*. Graphics Press, 1990.
- Tufte, Edward R. *Visual Explanations*. Graphics Press, 1997.
- Tufte, Edward R. *Beautiful Evidence*. Graphics Press, 2006.

*Rhetorica is an independent project inspired by these works. It is not affiliated with or endorsed by their authors or publishers.*

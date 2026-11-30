# Try it in five minutes

Paste any of these into an agent with Rhetorica installed. Every skill critiques first and recommends concrete fixes. On your own work, it coaches you through them one at a time. On work the agent made, it applies them (Auto mode). Say "coach me" or "just fix it" to switch.

## 1. A quick situation map
> Use rhetorical-situation on this email. I'm asking my manager to approve a conference trip.
>
> *Hi Sam, I wanted to see if it might be possible to maybe attend WordCamp US this year. I think it could be good. Let me know. Thanks!*

Expect: weak ethos (no stated benefit to the team), missing logos (no reasons or cost), a deliberative occasion written as a casual note, and a clear "biggest risk."

## 2. A clarity pass
> Run clarity-revision on: "The implementation of the new review process by the team resulted in a reduction in the number of errors that were reported by users."

Expect: a diagnosis that the real characters (the team, users) are buried and the actions (implement, reduce, report) are hidden in nouns, with a recommended fix for each, walked through one at a time. Say "just fix it" to get the full revision, which drops the word count by about half.

## 3. An honest chart
> Use data-display. Our bar chart shows Q1 revenue at $9.8M and Q2 at $10.1M, with the y-axis starting at $9.7M.

Expect: a lie factor well above 1 (the bars imply Q2 is ~4× Q1 when it is ~3% higher), plus a described redesign: start at zero or switch to a dot plot, with a title stating the finding. If the agent built the chart, Auto mode rebuilds it and returns a change log.

## 4. The whole thing
> Run full-review on the attached slide deck. Audience: our board. Goal: approve a pricing change.

Expect: modes detected (Visual, Oral, Written), lenses selected and skipped, and a P1/P2/P3 revision plan.

## 5. Your own essay
> I wrote this op-ed without AI. Be my rhetorical critic: run rhetorical-situation and reader-test. Don't rewrite anything.

Expect: an audience and purpose map, where a skeptical reader would stop, what's already working, and questions to guide your revision, with none of your sentences rewritten.

## 6. Let the agent fix its own work
> Build a bar chart of our monthly signups from this CSV. Then run data-display on it in Auto mode before you show me.

Expect: the chart, a self-review that catches its own problems (a truncated axis, a legend instead of direct labels, a title that doesn't state the finding), a rebuilt version, and a change log.

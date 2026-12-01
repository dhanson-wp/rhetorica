<div align="center">

# Rhetorica

### A rhetorical critic for your work, and a quality bar for your agent's.

**2,400 years of rhetoric, as skills for your AI agent. It tells you whether a piece will work and why, then helps fix it: with you, step by step, or for you.**

Most AI writing skills tell your agent what not to do. Rhetorica teaches it what to do.

[![MIT license](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)
[![Validate](https://github.com/dhanson-wp/rhetorica/actions/workflows/validate.yml/badge.svg)](https://github.com/dhanson-wp/rhetorica/actions/workflows/validate.yml)
[![Agent Skills](https://img.shields.io/github/directory-file-count/dhanson-wp/rhetorica/skills?type=dir&label=Agent%20Skills&color=8a2be2&style=flat-square)](https://agentskills.io)
[![skills.sh](https://skills.sh/b/dhanson-wp/rhetorica)](https://skills.sh/dhanson-wp/rhetorica)
[![GitHub stars](https://img.shields.io/github/stars/dhanson-wp/rhetorica?style=flat-square&logo=github)](https://github.com/dhanson-wp/rhetorica/stargazers)

[Quick start](#quick-start) · [Coach or Auto](#two-modes-coach-or-auto) · [Install](#install) · [The lenses](#the-lenses) · [How it works](#how-it-works) · [What it doesn't do](#what-it-doesnt-do) · [Credits & disclaimer](#credits--disclaimer)

</div>

> [!NOTE]
> **Rhetorica is an independent project.** It is *inspired by* the published work of the scholars named below. It was not written, reviewed, or endorsed by them or their publishers. See [Credits & disclaimer](#credits--disclaimer).

Rhetorica is a library of 15 open [Agent Skills](https://agentskills.io). Each one applies a framework from the rhetoric, technical communication, and design canon to critique a piece of work and recommend concrete fixes.

- **Writers and communicators:** write the essay, build the deck, design the page, or draft the talk yourself. Then get feedback the way you would from a writing-center consultant or a design critic.
- **Builders:** have your agent check the charts, pages, slides, and copy it makes before it hands them to you.

The lenses, in brief:

- **Aristotle** maps the audience before anyone touches a word.
- **Cicero** puts the work in order.
- **Tufte** catches the lying chart.
- **Schriver** shows you where a real reader gives up.
- And **ten more**, one lens each.

Built by [Derek Hanson](https://derekhanson.blog), who studied and taught rhetoric and professional communication at Iowa State.

---

## Quick start

Install (see [all options](#install)), then try one of these:

```text
I wrote this essay myself. Run a full rhetorical review and tell me where it won't land with my readers.
```

```text
Map the rhetorical situation for this email before I send it to my VP.
```

```text
You built this dashboard. Run data-display and document-design in Auto mode and fix it.
```

```text
Coach me through clarity-revision on my grant narrative, one fix at a time.
```

```text
Run a full rhetorical review of this landing page. Audience: first-time founders. Goal: book a demo.
```

Stop there. You'll know in one review whether it's for you. More prompts are in [examples/](examples/README.md).

## Two modes: Coach or Auto

Every Rhetorica skill produces the same critique: findings, the principle behind each, and a concrete recommended fix. The mode decides **who applies the fixes**.

| | **Coach** | **Auto** |
|---|---|---|
| **What happens** | Walks you through findings one at a time, most important first. You choose: *apply it*, *I'll do it*, *skip*, or *explain more*. | The agent applies the fixes, re-checks the result, and hands back the finished piece plus a change log. |
| **Default for** | Work **you** made | Work **the agent** made |
| **Best for** | Your own writing, learning, classrooms | Charts, pages, decks, and copy an AI built, or when you just want the result |
| **Switch with** | "coach me" | "just fix it" or "auto" |

`full-review` in Auto mode runs the lenses as parallel subagents where your agent supports them (e.g., Claude Code), then merges the fixes into one revision.

Coach mode makes Rhetorica a good fit for classrooms and writing programs: students write, Rhetorica critiques, and students revise. Auto mode on your own writing is opt-in, and the change log shows every edit, so your voice stays yours.

### For builders: let your agent check its own work

Add a line like this to your project's `CLAUDE.md` or `AGENTS.md`:

```text
Before showing me any chart, page, slide, or user-facing copy you created, run the matching Rhetorica lens in Auto mode (data-display, page-structure, document-design, image-composition, or digital-literacies) and include the change log.
```

## Install

The easiest way: paste this into Claude Code, Codex, ChatGPT, or your favorite agent:

```text
Install the Rhetorica skills globally from https://github.com/dhanson-wp/rhetorica
```

<details>
<summary><strong>Claude Code</strong> (plugin, updates itself)</summary>

```text
/plugin marketplace add dhanson-wp/rhetorica
/plugin install rhetorica@rhetorica
```

</details>

<details>
<summary><strong>Codex</strong> (plugin)</summary>

```bash
codex plugin marketplace add dhanson-wp/rhetorica
codex plugin add rhetorica@rhetorica
```

</details>

<details>
<summary><strong>Any Agent Skills host</strong> (Cursor, Copilot, Gemini CLI, and more, via <a href="https://skills.sh">skills.sh</a>)</summary>

```bash
npx skills add dhanson-wp/rhetorica --global
# or just one lens
npx skills add dhanson-wp/rhetorica --skill data-display --global
```

</details>

<details>
<summary><strong>claude.ai</strong></summary>

Download a skill folder (e.g. `skills/rhetorical-situation`), zip it, and upload it in claude.ai's Skills settings.

</details>

<details>
<summary><strong>Manual</strong></summary>

```bash
git clone https://github.com/dhanson-wp/rhetorica.git
cp -r rhetorica/skills/* ~/.claude/skills/      # or your agent's skills folder
```

</details>

Install with a plugin **or** with skills.sh, not both, or you'll get every skill twice.

Rhetorica is plain Markdown. It has no scripts that run at review time, no network calls, no telemetry, and no API keys. See [PRIVACY.md](PRIVACY.md).

## The lenses

Organized by **WOVEN** (Written, Oral, Visual, Electronic, Nonverbal), the multimodal framework from Iowa State's ISUComm program.

### Foundation: every mode

| Skill | What it does | Inspired by |
|---|---|---|
| [`rhetorical-situation`](skills/rhetorical-situation/SKILL.md) | Rhetorical triangle; ethos, pathos, logos; exigence; kairos. **Run first.** | Aristotle; Lloyd Bitzer |
| [`canons-review`](skills/canons-review/SKILL.md) | The five canons, stasis, and the parts of an oration | Cicero |
| [`identification`](skills/identification/SKILL.md) | Identification, the pentad, terministic screens | Kenneth Burke |
| [`genre-fit`](skills/genre-fit/SKILL.md) | What a genre *does* for its community; conventions; uptake | Carolyn R. Miller |
| [`ethics-check`](skills/ethics-check/SKILL.md) | The ethic of expediency: keeps people and consequences visible | Steven B. Katz |

### Written

| Skill | What it does | Inspired by |
|---|---|---|
| [`sentence-logic`](skills/sentence-logic/SKILL.md) | How a sentence's form carries its logic | Stanley Fish |
| [`clarity-revision`](skills/clarity-revision/SKILL.md) | Characters as subjects, actions as verbs; old→new; stress position | Joseph M. Williams |

### Visual

| Skill | What it does | Inspired by |
|---|---|---|
| [`page-structure`](skills/page-structure/SKILL.md) | Pages that show their structure: headings, chunks, lists, white space | Stephen A. Bernhardt |
| [`document-design`](skills/document-design/SKILL.md) | Whole-document audit: 4 design levels × 6 rhetorical principles | Charles Kostelnick |
| [`data-display`](skills/data-display/SKILL.md) | Graphical integrity, lie factor, data-ink, small multiples | Edward R. Tufte |
| [`image-composition`](skills/image-composition/SKILL.md) | Visual grammar: given/new, ideal/real, salience, gaze, modality | Gunther Kress & Theo van Leeuwen |

### Electronic

| Skill | What it does | Inspired by |
|---|---|---|
| [`digital-literacies`](skills/digital-literacies/SKILL.md) | Functional, critical, and rhetorical literacies for interfaces and digital texts | Stuart A. Selber |

### Oral & Nonverbal

| Skill | What it does | Inspired by |
|---|---|---|
| [`delivery`](skills/delivery/SKILL.md) | Voice, gesture, pacing, and writing for the ear | Cicero; Quintilian; Walter Ong |

### Reader & orchestration

| Skill | What it does | Inspired by |
|---|---|---|
| [`reader-test`](skills/reader-test/SKILL.md) | Simulated think-aloud and plus-minus test, plus a plan for testing with real readers. **Run last.** | Karen A. Schriver |
| [`full-review`](skills/full-review/SKILL.md) | Runs the right lenses in canon order and merges them into one prioritized plan | The five canons |

## How it works

1. **Situation first.** `rhetorical-situation` states who the audience is, what they must believe or do, and why now. Every other lens reads that map.
2. **Canon order.** `full-review` runs lenses in the order of the classical canons: invention → arrangement → style → delivery. That way, strategic problems surface before anyone polishes sentences.
3. **One lens, one job.** Each skill applies one published framework, follows a fixed procedure, checks its own work against a self-check list, and returns a fixed output format. Lenses hand off to each other instead of sprawling.
4. **Critique, then hand-off.** Reviews end in a P1/P2/P3 plan with concrete fixes. In Coach mode, you apply them one at a time. In Auto mode, the agent applies them and shows a change log.

## What it doesn't do

- **It isn't a substitute for real readers.** `reader-test` *simulates* a reader and says so. It also writes you a plan for testing with real people.
- **It doesn't speak for the scholars.** Skills apply frameworks ("Applying Kostelnick's matrix…"). They never write in a scholar's voice or claim a scholar would approve an edit.
- **It doesn't replace the books.** Skills paraphrase and cite. If a lens helps you, read the source. Full citations are in every skill and in [docs/lineage.md](docs/lineage.md).
- **It doesn't ghostwrite your work unasked.** On your own writing, Coach is the default, and Auto is opt-in.
- **It doesn't make your writing "sound human."** It makes it work for a specific audience, which is a different goal. For sentence-level AI patterns, it pairs well with Peter Yang's [no-ai-slop](https://github.com/petergyang/no-ai-slop): run Rhetorica to fix what the piece *does*, then no-ai-slop to fix how it *sounds*.

## Credits & disclaimer

Rhetorica stands on the work of these scholars and their collaborators: Aristotle, Cicero, Quintilian, Lloyd Bitzer, Kenneth Burke, Carolyn R. Miller, Steven B. Katz, Stanley Fish, Joseph M. Williams and Joseph Bizup, Stephen A. Bernhardt, Charles Kostelnick (with David D. Roberts and Michael Hassett), Edward R. Tufte, Gunther Kress and Theo van Leeuwen, Stuart A. Selber, Walter J. Ong, and Karen A. Schriver.

**Rhetorica is not affiliated with, sponsored by, or endorsed by any of these scholars, their estates, their publishers, or their institutions.** Names appear only to credit the ideas each lens applies. Frameworks are explained in our own words. Rhetorica doesn't reproduce passages, figures, or examples from the original works. If you are a cited author or rights holder and want something changed, [open an issue](https://github.com/dhanson-wp/rhetorica/issues) or email the maintainer, and we'll respond promptly.

How the canon was chosen: [docs/reading-list.md](docs/reading-list.md), built from public graduate reading lists in rhetoric and technical communication. Naming and attribution policy: [docs/naming-and-attribution.md](docs/naming-and-attribution.md).

## Contributing

New lenses, sharper procedures, citation corrections, and worked examples are welcome. Read [SCOPE.md](SCOPE.md) and [CONTRIBUTING.md](CONTRIBUTING.md) first. If you're an AI agent, read [AGENTS.md](AGENTS.md) first.

## License

[MIT](LICENSE) © 2026 Derek Hanson.

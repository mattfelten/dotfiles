---
name: learn-taste
description: Learn Matt's design taste from Claude Code transcripts, ai-brain and his own work, and keep his taste profile (ai-brain me/design-taste.md) current, the principles the critique skill judges by. Use when Matt runs /learn-taste, at the end of /cleanup when the session involved UI or design work, or when backfilling taste from past sessions or his portfolio.
metadata:
  version: "2.0.0"
---

# learn-taste

Keeps Matt's taste profile current, so the `critique` skill judges screens the way he would and he stops being the only evaluator.

Two files, both in ai-brain (follow its `CLAUDE.md` when editing):

- `~/Projects/personal/ai-brain/me/design-taste.md` is what the critic reads: principles, failure signs, Matt's defaults, a craft checklist, and how he judges. It's split by surface: shared principles, then **Product UI**, **Brand and marketing**, and **Portfolio and personal sites**.
- `~/Projects/personal/ai-brain/me/design-taste-evidence.md` records the quotes and observed work behind each principle. The critic never reads it, so it judges by meaning, not wording.

## Modes

- `/learn-taste` learns from this session. This is what `/cleanup` runs.
- `/learn-taste since <YYYY-MM-DD>` or `/learn-taste <session ids>` backfills from past transcripts.
- `/learn-taste brain` learns from ai-brain notes: `me/` and design decisions in the spheres, including `personal/`.
- `/learn-taste work <url or path>` learns from design work Matt made and stands behind, such as mattfelten.com, his portfolio, and personal projects.
- `/learn-taste loop <run folder>` learns from a design eval loop: a build → critique → fix run whose folder holds per-cycle critiques. See **Loop mode** below.
- `/learn-taste prune` merges overlapping principles, tightens vague ones, and moves anything that fails the bar out of the profile.

## The bar

Every principle has to pass this test: **a seasoned designer working on that surface would agree with it, and applying it to any project on that surface makes the outcome better.** Decide the surface first. A signal that holds everywhere goes in the shared principles, and one that holds only on product, brand or portfolio work goes in that surface's section. Most signals don't become principles. Each one lands at one of these altitudes:

| Altitude | What it is | Where it goes |
|---|---|---|
| **Principle** | A universal judgment | A principle in the profile, written only when no existing one covers it |
| **Failure sign** | What breaking a principle looks like on screen | A bullet under that principle |
| **Matt's default** | The side he picks among valid options | A bullet under the relevant principle's defaults |
| **Craft item** | A concrete detail that's universally right | The craft checklist |
| **Not taste** | A product or design-system decision (box-forward or open, button styles, a unit-symbol convention) or a one-feature call | Skip it. It belongs in that product's design system, if anywhere |

Write the meaning, not his wording. A quote is evidence; the profile states the idea in plain, general terms.

## Hard rules

1. **Only Matt's taste.** Everything traces to something he said, chose, rejected or confirmed, or a pattern that repeats in work he made. Never add your own preferences.
2. **Never invent a why.** If he didn't give the reason, mark it _(inferred)_ in the evidence file.
3. **Generalize up.** One instance never becomes a principle. Look for the principle it's evidence for.
4. **UI quality first.** Motion is low priority, and recorded only when he raised it.
5. **Evidence accumulates** in the evidence file under its principle. It never creates a near-duplicate principle.
6. **Conflicts are surfaced, never silently resolved.** If a signal contradicts a principle or default, ask Matt, and record his answer as evidence.

## Signals

- An explicit correction ("too many dividers", "that looks worse").
- A rejection or revert of something proposed.
- A repeated nudge. The same point raised twice is a strong signal.
- An `AskUserQuestion` answer, especially free-text notes and picks that weren't the recommended option.
- A confirmed non-obvious choice.
- A comparison between options ("A is better than B because …").
- **Work Matt made and stands behind.** A pattern counts only when it's deliberate and repeats across his work. Mark the evidence `observed`; its why is _(inferred)_. Patterns from his personal site and case studies go in **Portfolio and personal sites**. They're promoted to the shared principles only when they would also hold on product or brand work.

- **Saves in MyMind.** He leaves no notes on saves, so a save is curation, weaker than work he made. Count a pattern only when it repeats across separate save sessions, mark it `observed: saved`, and label any default it creates _(from saves, unconfirmed)_.

Skip functional bugs, task, scope and process instructions, tool, git and workflow preferences, one-off content edits, and anything he didn't actually react to.

## Steps

1. **Gather.**
   - Transcripts: `python3 ~/.claude/skills/learn-taste/extract_turns.py <file-or-dir> [--since YYYY-MM-DD]`. It prints each of Matt's turns with the tail of the message he was answering, and skips headless sessions and subagent reports.
     - Transcripts live in `~/.claude/projects/`. This session is the newest `.jsonl` in this project's folder.
     - For a backfill bigger than about 100KB of output, split it by session and fan out to subagents, then merge what they return.
   - `brain` mode: read the design notes, decisions and reasoning.
   - `work` mode: capture each page with a browser tool at desktop and 390px widths, open portfolio images at full size, and read the copy.
2. **Read both files** before writing.
3. **Place each signal** at one altitude from the table above. Run the bar on anything headed for a principle.
4. **Write.**
   - Edit the profile for new failure signs, defaults, craft items and, rarely, principles.
   - Add the evidence under its principle's heading in the evidence file, using the format below.
   - Bump `updated` on both files. Keep principles to about 15; if a new one would push past that, merge.
5. **Report.**

## Loop mode

A loop run tests the critic against Matt, so it teaches the profile in three ways. Read every cycle's `critique.md` in the run folder, the run's transcript (Matt's turns, via `extract_turns.py`), and any parent notes.

- **Matt's reactions are taste.** His direction between cycles, his Layer 0 answers, and anything he overrode or praised in a screen are signals like any other, so place them with the altitude table.
- **Churn is a gap in the profile.** If the critic reverses itself across cycles (wider, then narrower; muted, then dark), the profile has no stance there. Don't invent one: ask Matt, and record his answer as a default.
- **False positives are profile bugs.** If the critic flagged something that wasn't true or wasn't Matt's taste, find which principle or failure sign misled it and tighten the wording. Never special-case the critic.

Critic findings that Matt never reacted to are not evidence of his taste, however consistent they are. They go to the distill's rules and system streams, not here.

## Formats

A principle in the profile:

```markdown
### <Principle as a short imperative or statement>
<One or two sentences of the judgment.>
Why: <one line>
- **Failure signs:**
  - <Something visible on screen.>
- **Matt's defaults:**
  - <His usual pick, which a product's own design language can override.>
```

Evidence, under the principle's heading in the evidence file:

```markdown
- **<What the signal showed, in a few words>**
  <!-- 2026-12-03 · a86d0253 · "<Matt's words>" -->
  <!-- 2026-12-03 · mattfelten.com/work/atlas · observed: <the pattern> -->
```

## Report

```
TASTE — <mode>
Profile    +2 failure signs · +1 default · +1 craft item · 0 new principles
Evidence   +6 lines across 4 principles
Not taste  3 (product decisions)
Ask Matt   1 · <the conflict>
```

Inside `/cleanup`, fold this into the Memory line of its report.

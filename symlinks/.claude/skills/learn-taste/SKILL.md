---
name: learn-taste
description: Mine Matt's design taste from Claude Code transcripts and ai-brain into his taste profile (ai-brain me/design-taste.md), the knowledge behind the Matt-as-an-agent design critic. Use when Matt runs /learn-taste, at the end of /cleanup when the session involved UI or design work, or when backfilling taste from past sessions.
metadata:
  version: "1.0.0"
---

# learn-taste

Turns design reactions Matt has already given into durable taste entries. The profile is what a critic reads to judge UI the way Matt would, so he stops being the only evaluator. Every entry traces back to his own words.

Profile: `~/Projects/personal/ai-brain/me/design-taste.md`. Follow ai-brain's `CLAUDE.md` when editing it.

## Modes

- `/learn-taste` mines this session. This is what `/cleanup` runs.
- `/learn-taste since <YYYY-MM-DD>` or `/learn-taste <session ids>` backfills from past transcripts.
- `/learn-taste brain` mines ai-brain notes: `me/` and design decisions in the spheres.
- `/learn-taste work <url or path>` learns from design work Matt made and likes: his website (mattfelten.com), portfolio images, and personal projects.
- `/learn-taste prune` merges duplicates, tightens vague entries, and surfaces conflicts.

## Hard rules

1. **Only Matt's taste.** Every entry traces to something he said, chose, rejected, or confirmed. Never add your own preferences, and never promote something you proposed that he didn't react to.
2. **Never invent a why.** If he didn't give the reason, write your best reading and mark it _(inferred)_.
3. **Product-agnostic.** The critic works on any product. Generalize product specifics to the class of UI ("security analysts trust it at a glance" becomes "operational tools: …"). A reaction that only makes sense inside one codebase, like a component name or a token name, isn't taste. Skip it, because it belongs in that design system.
4. **UI quality first.** Layout, hierarchy, density, surfaces, copy, states. Record motion only when Matt raised it himself.
5. **Evidence accumulates.** A new signal for an existing entry adds an evidence line. It never creates a near-duplicate.
6. **Conflicts are surfaced, never silently resolved.** Keep both, mark the entry `⚠ conflict`, and report it. Matt decides.

## Signals

- An explicit correction ("too many dividers", "that looks worse").
- A rejection or revert of something proposed.
- A repeated nudge. The same point raised twice is a strong signal.
- An `AskUserQuestion` answer, especially free-text notes and picks that weren't the recommended option.
- A confirmed non-obvious choice ("keep the right sidebar").
- A comparison between options ("A is better than B because …").
- Work Matt made and stands behind. A pattern counts only when it's deliberate and repeats across his work, never from a single instance. The artifact shows what he chose, not why, so every why from this source is _(inferred)_. Cite the evidence as `observed` with the URL or file, for example `<!-- 2026-12-03 · mattfelten.com/work · observed: one accent color across every page -->`. A personal site isn't product UI: generalize only what would hold on a working tool, and note the rest as context.

Skip functional bugs, task, scope and process instructions, tool, git and workflow preferences, one-off content edits, and anything Matt didn't actually react to.

## Steps

1. **Gather.**
   - Transcripts: `python3 ~/.claude/skills/learn-taste/extract_turns.py <file-or-dir> [--since YYYY-MM-DD]`. It prints each of Matt's turns with the tail of the message he was answering, and skips headless sessions and subagent reports.
     - Transcripts live in `~/.claude/projects/`. This session is the newest `.jsonl` in this project's folder.
     - For a backfill bigger than about 100KB of output, split it by session and fan out to subagents. Each returns candidate entries in the format below, and you merge them.
   - `brain` mode: read ai-brain `me/` design notes, then walk the spheres (including `personal/`) for design projects and their decision notes.
   - `work` mode: capture each page with a browser tool at desktop and 390px widths, open portfolio images at full size, and read the copy. Look at it, don't just read the HTML.
2. **Read the profile** before writing, so you extend it instead of duplicating it.
3. **Match each signal.**
   - An existing entry covers it: add evidence.
   - It contradicts an entry: mark a conflict.
   - It's new: write it at the class level, narrow enough to act on and broad enough to apply to the next, different screen.
   - Self-test: would an agent reading only this entry judge a new screen the way Matt would?
4. **Write** to the profile directly. It's git-synced and recoverable. Bump `updated`. If a section passes about 25 entries, prune it.
5. **Report.**

## Entry format

```markdown
- **Separate page sections with generous spacing and a heading, not dividers.** About 40px between page-level blocks is normal.
  Why: dividers between sections add noise; a page reads better as a few clear chunks.
  <!-- 2026-12-02 · a86d0253 · "the with-rules options are using dividers way too much" -->
  <!-- 2026-12-03 · a86d0253 · "looks worse than the current design because of all the dividers" -->
```

- **Rule:** the rule in bold, then optional detail.
- **Why:** one line.
- **Evidence:** one HTML comment per piece of evidence, holding the date, the session ID (first 8 characters) or note slug, and Matt's words as a short quote.

The number of evidence lines is the entry's strength, and the critic weighs entries by it.

## Report

```
TASTE — <mode>
Added      3 · <rule titles>
Evidence   +5 on 4 entries
Conflicts  1 · <entry> vs "<new quote>"
Skipped    12 (not taste)
```

Inside `/cleanup`, fold this into the Memory line of its report.

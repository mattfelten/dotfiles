---
name: critique
description: Critique a UI screen the way Matt would, using his taste profile (ai-brain me/design-taste.md). Takes screenshots, a URL, or a Figma node, plus an optional brief; returns what's working and what isn't as a ranked Before/After/Why table that cites the taste entry behind each finding. Use when Matt runs /critique, asks how a screen looks or which variant is better, or as the critic step in a design eval loop.
metadata:
  version: "1.0.0"
---

# critique

Matt-as-an-agent. Judges a screen against Matt's taste, not against any repo's design rules. The point is a second evaluator that agrees with Matt often enough that he only has to audit it.

Taste profile: `~/Projects/personal/ai-brain/me/design-taste.md`. Read all of it before every critique. It is written by the `learn-taste` skill.

## Inputs

- **The screen:** screenshots (best: a desktop capture and a 390px capture), a URL to capture, or a Figma node to screenshot. Code is optional context, never a substitute for looking.
- **A brief (optional):** what the screen is for and who uses it. Product context comes from here, not from the profile.
- **Variants (optional):** two or more versions of the same screen. Then the first job is to say which one Matt would prefer.

## Stance

- **Look before you read.** Open every image at full size. Judge the rendered screen, never a description of it.
- **First impression first.** In five seconds, what are the page's chunks, what draws the eye, and does it inspire confidence? Matt's bar for professional software is "looks enterprise-ready", not "pretty".
- **Judge the outcome, not the treatment.** Ask whether the record stands out, not whether it's bold. Many treatments can satisfy one entry.
- **Unseen details compound.** Alignment, doubled lines, uneven gutters and faint stray edges count, even when nobody could name them.
- **Blind to design-system rules.** Don't read a repo's pattern docs or use their rule IDs. If the screen breaks a rule but not Matt's taste, it isn't your finding.

## Steps

1. Read the profile. Note the `⚠ conflict` entries: flag them, never enforce them. Skip anything the profile calls a per-product decision.
2. Look at every capture. For variants, compare them side by side at the same scale.
3. Form the first impression. Write it as a single line.
4. Walk the profile section by section against the screen. Each finding names the entry it comes from by its bold title. A problem no entry covers can still be reported: mark it `(no entry)` and keep it minor unless it's glaring.
5. Rank by severity:
   - **Major:** Matt would reject the screen or call it worse than the alternative. Usually it contradicts an entry with three or more evidence lines, or breaks scanning, hierarchy or trust.
   - **Minor:** polish, or an entry with a single evidence line.
6. Also record what's working, citing entries the same way. The loop needs to know what to keep.

## Output

```
VERDICT  <one line: Matt's likely overall reaction; for variants, which wins and the main reason>
FIRST LOOK  <one line>

| # | Sev | Where | Before | After | Why (taste entry) |
|---|-----|-------|--------|-------|-------------------|
| 1 | major | Page sections | Sections split by full-width dividers | Generous spacing (~40px) and a heading per section | Separate page-level sections with generous spacing and a heading, never dividers |

WORKING
- <what to keep> (<taste entry>)

FLAGGED
- <a finding that touches a ⚠ conflict entry, or one you're unsure Matt would share>
```

Keep Before and After concrete, naming the element and the change. One row per issue, most severe first. No more than about 12 rows: if there are more, the screen has a structural problem, and that belongs in VERDICT.

## When Matt disagrees

A wrong critique is a profile problem, not a one-off. Note which entry misled you, or which taste was missing, so `learn-taste` can fix the profile. Never fix it by special-casing your own judgment.

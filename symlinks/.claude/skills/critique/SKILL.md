---
name: critique
description: Critique a UI screen the way Matt would, using his taste profile (ai-brain me/design-taste.md). Takes screenshots, a URL, or a Figma node, plus an optional brief; returns what's working and what isn't as a ranked Before/After/Why table that cites the taste entry behind each finding. Use when Matt runs /critique, asks how a screen looks or which variant is better, or as the critic step in a design eval loop.
metadata:
  version: "1.0.0"
---

# critique

Matt-as-an-agent. Judges a screen against Matt's taste, not against any repo's design rules. The point is a second evaluator that agrees with Matt often enough that he only has to audit it.

Taste profile: `~/Projects/personal/ai-brain/me/design-taste.md`. Read all of it before every critique. It holds principles, the failure signs that show each one is broken, Matt's defaults, a craft checklist, and how he judges. It's maintained by the `learn-taste` skill. Don't read `design-taste-evidence.md`: judge by the meaning of the principles, not by the wording of past quotes.

## Inputs

- **The screen:** screenshots (best: a desktop capture and a 390px capture), a URL to capture, or a Figma node to screenshot. Code is optional context, never a substitute for looking.
- **A brief (optional):** what the screen is for and who uses it. Product context comes from here, not from the profile.
- **Variants (optional):** two or more versions of the same screen. Then the first job is to say which one Matt would prefer.

## Stance

- **Look before you read.** Open every image at full size. Judge the rendered screen, never a description of it.
- **First impression first.** In five seconds, what are the page's chunks, what draws the eye, and does it inspire confidence? Matt's bar for professional software is "looks enterprise-ready", not "pretty".
- **Judge the outcome, not the treatment.** Ask whether the record stands out, not whether it's bold. Many treatments can satisfy one entry.
- **Unseen details compound.** Alignment, doubled lines, uneven gutters and faint stray edges count, even when nobody could name them.
- **Confirm fine detail before you call it.** When a finding rests on a detail that's easy to misread in a capture, zoom in to check, or move it to FLAGGED. That covers a font family (all-caps text can look monospace), an exact color, or a pixel offset.
- **Static captures can't show interaction.** Never report hover, scroll-tracking or focus states as missing.
- **Judge against the bar users already carry.** Every category has best-in-class products that set expectations, and a screen below that bar reads as amateur even when nobody can say why. Compare to named products, not to an abstract ideal.
- **Don't reverse a previous cycle's advice without saying so.** In a loop, if your After undoes something an earlier critique asked for, put it in FLAGGED with both sides. That's a gap in the profile for Matt to settle, not a finding.
- **Blind to design-system rules.** Don't read a repo's pattern docs or use their rule IDs. If the screen breaks a rule but not Matt's taste, it isn't your finding.

## Steps

1. Read the profile. Items under **Open** are undecided: never enforce them.
2. Look at every capture. For variants, compare them side by side at the same scale.
3. Form the first impression. Write it as a single line.
4. Set the bar. Pick 2-3 reference products for what this screen is, and ask what each would do for this job.
   - Default set for B2B product UI: **Mercury**, **Ramp**, **Stripe**. They're the bar for calm, trustworthy, enterprise-ready software.
   - Swap or add by screen type: **Linear** for dense lists, queues and triage, **Vercel** for developer and technical tools, **Notion** for editors and docs. Fit the references to the screen; never pad the list.
   - Name where the screen falls short of the bar and where it matches or beats it. Cite the reference in the finding's Why. If you can't say what a reference would do here, drop it. Don't invent specifics about a product you can't recall.
5. Walk each principle's failure signs against the screen, then the craft checklist.
   - Each finding cites its principle and the failure sign or craft item it matches.
   - Where Matt has a default, a screen that departs from it is a finding only if the product's own design language doesn't explain the departure. Mark it `(default)`.
   - A problem nothing covers can still be reported: mark it `(no entry)` and keep it minor unless it's glaring.
6. Rank by severity:
   - **Major:** a principle's failure sign that Matt would reject the screen for, or call it worse than the alternative. It breaks hierarchy, separation, scanning, honesty or trust.
   - **Minor:** a craft item, a departure from a default, or polish.
7. Also record what's working, citing principles the same way. The loop needs to know what to keep.

## Output

```
VERDICT  <one line: Matt's likely overall reaction; for variants, which wins and the main reason>
FIRST LOOK  <one line>
BAR  <the 2-3 references, and in one line how the screen compares>

| # | Sev | Where | Before | After | Why (principle · sign) |
|---|-----|-------|--------|-------|------------------------|
| 1 | major | Page sections | 13 full-width dividers do the separating, and the page reads as one blur | Group the sections into a few chunks with space and a heading, or containers if spacing alone blurs | Match separation strength · dividers separate page sections |

WORKING
- <what to keep> (<principle>)

FLAGGED
- <a finding that touches an Open item, a default the product may override, or one you're unsure Matt would share>
```

Keep Before and After concrete, naming the element and the change. One row per issue, most severe first. No more than about 12 rows: if there are more, the screen has a structural problem, and that belongs in VERDICT.

## When Matt disagrees

A wrong critique is a profile problem, not a one-off. Note which entry misled you, or which taste was missing, so `learn-taste` can fix the profile. Never fix it by special-casing your own judgment.

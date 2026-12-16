---
name: slack-post-guide
description: Draft or revise concise, executive-ready Slack posts, both status updates (a change, decision, insight, or risk) and shares or announcements of new work (a proof of concept, prototype, or launch). Use when the user asks for an exec-grade Slack post or invokes this skill; do not use for casual chat replies.
---

Write a Slack post an executive can understand and act on in under 20 seconds. Preserve Matt's
voice: direct, human, and free of corporate filler.

## Before writing

1. **Gather first.** Pull the source material that already exists before asking anything: the
   current conversation, a Granola meeting, a Slack thread, a linked doc or MR. Never ask for
   something you can look up.
2. **Ask which channel it's going to.** The channel sets the audience.
   - Read its topic and description (`slack_search_channels`) to learn what it's for.
   - Read its members (`slack_list_channel_members`) to learn who's actually in there. Use
     `slack_read_user_profile` for titles when it isn't clear who someone is. For large
     channels, note the size and look for leadership and other functions rather than profiling
     everyone.
   - Use what you find to set the level of detail, which terms need explaining, and who the
     ask is aimed at.
3. **Ask only about real gaps**, at most 3–5 questions in one round: the audience if the channel
   doesn't settle it, the one ask, missing numbers, owners, or dates. Skip questions the
   material already answers.

## Write for a cold reader

Assume nobody in the channel knows anything about the project. They weren't in the meetings,
didn't read the thread, and don't know its name. Your context (this conversation, the source
material) is not theirs. This is the most common failure: a first draft written for someone
who has followed along the whole time.

- Say what the project is and why it exists in one plain sentence, before any update about it.
- Name the problem before the solution or the decision.
- Define or replace every project name, codename, acronym, and piece of internal shorthand.
  If a term only means something to people who were there, rewrite it.
- Context sentences count toward the word budget but are never the thing to cut. Trim
  takeaways before you trim context.
- Before returning, reread the draft as someone outside the project. Anything they'd have to
  ask about needs a few words of explanation or should come out.

## Post types

Pick the type from the trigger.

### Status update

For a change, decision, insight, or risk. Aim for under 150 words; exceed that only when
essential context makes the update more trustworthy or actionable.

- Open with one brief sentence that names the trigger and why the update is being shared now.
  "Quick update after …" or "Posting because …" works; light wit is fine when it fits. Vary
  this; don't always use "Quick update after …". Readers usually don't know the meeting or the
  project exists, so the opener can carry the one-sentence project context.
- Follow with a one-sentence BLUF that states the conclusion and its impact. Make it standalone.
- Add **Key Takeaways** with 2–5 bullets. Each bullet should carry a concrete fact,
  implication, decision, or risk worth forwarding.
- Add **Next Steps**, **Action Items**, or **Key Needs** only when real action is required.
  Name the owner and deadline when known. If input is needed, make one clear ask.

### Share or announcement

For showing new work: a proof of concept, a prototype, a launch. Aim for 120–180 words. This
is a person telling colleagues what they did and that they're excited about it, not a project
report. The shape is: title, opener, loop bullets, "after all that" paragraph, reaction,
closing line, link row, then the image marker at the very bottom.

- **A bold plain title** that names this run or milestone, such as "First Draft of an Agentic
  Design Loop". Don't write a punchy headline, a finding, or the name of the underlying idea
  as the title.
- **An opening sentence in first person** that ties this to what readers already know ("Iterating
  on the X idea I posted about a while ago, I ran [the exact prompt or task] through …"),
  ending with a lead-in: "The loop looked like this:". Quote the prompt itself rather than
  describing it.
- **The loop itself, as bullets in the order it happened.** Readers want to see the mechanics,
  so list who or what did each step, each bullet a full plain sentence. Bullets beat prose for
  process. One action per bullet (so "ran it N times on its own" and "then I did a few passes
  myself" are two bullets). Only the repeating loop goes in the bullets.
- **What happened after the loop, as its own short paragraph** that starts "After all that,
  …". This is where follow-on steps go (a distill or summary step, proposed rules, and so on).
- **A personal reaction.** Say how you feel about it ("I'm honestly pretty happy with the
  results"), then say "There's an image below of the before and after" and invite them to the
  full report ("You're welcome to see the full report"). Leave out findings, counts, and
  problems found, even when the source material has them; they live in the report. The post
  tells what you did, not every result. Don't add a formal ask.
- **A closing line about what you're excited to do next**, in your own voice.
- **Links as a row**, labeled, after the closing line: `→ [Report](url) [Draft PR](url)`.
  This replaces the inline-link rule below for shares.
- **The image marker goes last,** on its own line after the link row. Slack uploads images as
  attachments shown at the bottom of the message, so they can't sit inline. Keep the "image
  below" line in the reaction; it's accurate.
- No section labels. Skip generic closers like "Take a look and let me know."

### Any type

- If there's a title, it does the opener's job. Don't add an opener sentence as well.
- **Short posts:** under ~60 words, drop the section labels. An opener or title, the point,
  and at most a line or two is enough.

## Editing standard

- Lead with the conclusion. Give just enough context to show what matters, why, and what
  happens next.
- Prefer concrete nouns and verbs.
- Prefer the claim to the stats. Say plainly what works or what changed. Use numbers, dates,
  and costs when the audience needs them to decide something; otherwise leave metrics for a
  thread reply. This matters most for early work.
- Cut implementation detail, chronology, internal debate, hedging that does not affect a
  decision, and "FYI" filler.
- Do not invent facts, owners, dates, impacts, or certainty. If a missing fact is essential,
  ask for it or mark a concise placeholder.
- Include only the 1–3 most relevant links, as inline labeled links such as
  [Figma design](url) or [MR](url). Never paste a bare URL.

## Voice

Plain is not flat. Write the way Matt would say it to a colleague at their desk.

- **First person and contractions.** "I", "we", "it's", "didn't". Name who did what.
- **Have a point of view.** Say what surprised you, what you think it means, what you're unsure
  about. A post with no opinion reads like a changelog.
- **One vivid concrete detail beats three abstract adjectives.** "Cleaner", "better",
  "streamlined", "easy to navigate" are filler. Show the thing: what it looked like before,
  what it looks like now. A single number or specific example is welcome when it makes the
  claim real. Pile on stats only when the audience needs them to decide.
- **Vary sentence length.** A short sentence after a longer one lands. Avoid strings of
  same-shaped sentences and parallel triplets.
- **Warmth and light humor are welcome** when they come out naturally. Don't force them, and
  drop them for anything serious (risk, incident, data loss).
- **Decisive over hedged.** State the point; save softening for things that really are optional.
- No em-dashes or clever punctuation. Commas and periods, and split long sentences. No stretched
  metaphor; a plain figure of speech a colleague would actually say is fine.

### Reads as mechanical when

Check the draft against these before returning it:

- It uses a fixed template of labeled sections ("The idea / Where it is today / Next").
- The title is a headline or topic label instead of a plain name for what was done.
- The mechanics are squeezed into one prose sentence instead of listed as bullets.
- Every sentence is the same length and shape.
- Results are described in adjectives or piled-on stats instead of left to the report.
- It would read the same if you swapped in a different project.

### Example (a share, in Matt's own words)

> **First Draft of an Agentic Design Loop**
>
> Iterating on the Vault Agent Lab idea I posted about a bit ago, I ran a prompt "Redesign our
> Admin Settings page" through an agentic loop. The loop looked like this:
> - An agent used the design rules I had made to redesign the page following the small baseline
> set of rules
> - After each redesign, a design critique agent would critique it based on a taste profile I
> created and give recommendations for improvement
> - I ran this automated loop 5 times on its own
> - Then I did a few passes on my own at the end tweaking small things
>
> After all that, I created a `distill` step to review all the changes we made and propose new
> rules, Vault token/component changes, and updates to the critic's taste profile.
>
> There's an image below of the before and after and I'm honestly pretty happy with the
> results. You're welcome to see the full report in Figma. I have a draft PR open with all
> these rules and I'm excited to get this first version out and usable both in Design Studio
> and also through QM.
>
> → [Agentic Loop Report] [Draft Rules PR]
>
> [IMAGE: before and after]

Match this shape and register for shares. Add a few words defining any term a cold reader
wouldn't know (for example, what the Lab or QM is) without breaking the flow.

## Formatting

Matt copies and pastes the post into Slack, and his composer reads Markdown:

- Bold with `**double asterisks**`. Single asterisks render as italic.
- Italic with `_underscores_`.
- Links inline as `[label](url)`.
- Bullets with `- ` (hyphen and space), which Slack turns into a real list on paste. A
  literal `•` pastes as plain text, not a list. No `#` headings.
- Put the post in one code block so it copies cleanly.

## Images

Slack can't place images inline. They're uploaded with the message and always show at the
bottom. When a screenshot or recording will go with the post, put the marker, such as
`[IMAGE: compare view]`, on its own line at the very end of the post, never mid-text. Write the
body so it works with that ("There's an image below"). After the post, say which file or view
to capture for each marker.
Shares and announcements almost always want one.

## Revising an existing post

Keep the author's facts and intent; restructure to the format above and tighten. After the
post, add one line noting anything substantive you cut, so nothing drops silently.

## Output

Return the ready-to-paste post without commentary unless asked for an explanation or
alternatives. The exceptions are the image notes and the revise-mode cut note.

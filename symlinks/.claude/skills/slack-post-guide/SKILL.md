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

For showing new work: a proof of concept, a prototype, a launch. Aim for under 100 words.

- **A bold title line** naming the thing. It replaces the opener.
- **The idea:** the hypothesis or problem, in one or two sentences.
- **Where it is today:** what works now, described concretely.
- **Next:** what's coming, and the one ask.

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

- Plain and literal. No metaphor, no em-dashes or clever punctuation. Use commas and periods,
  and split long sentences.
- Decisive over hedged. State the point; save softening for things that really are optional.

## Formatting

Matt copies and pastes the post into Slack, and his composer reads Markdown:

- Bold with `**double asterisks**`. Single asterisks render as italic.
- Italic with `_underscores_`.
- Links inline as `[label](url)`.
- Bullets with `•`. No `#` headings.
- Put the post in one code block so it copies cleanly.

## Images

When a screenshot or recording will go with the post, mark where it goes inline, such as
`[IMAGE: compare view]`. After the post, say which file or view to capture for each marker.
Shares and announcements almost always want one.

## Revising an existing post

Keep the author's facts and intent; restructure to the format above and tighten. After the
post, add one line noting anything substantive you cut, so nothing drops silently.

## Output

Return the ready-to-paste post without commentary unless asked for an explanation or
alternatives. The exceptions are the image notes and the revise-mode cut note.

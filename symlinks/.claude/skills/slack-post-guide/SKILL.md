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

For showing new work: a proof of concept, a prototype, a launch. Aim for under 100 words. This
is a person telling colleagues about something they're excited about, not a project report.

- **A bold hook line** that replaces the opener. Lead with the most interesting true thing: the
  surprising finding, the tension, or the problem in human terms. A hook makes someone want to
  read the next line; a topic label ("Design eval loop: …") doesn't.
- **The story, in 2–3 sentences of prose.** What we tried, what happened, what it means. Pick
  the one finding worth remembering and put a concrete detail on it, instead of listing
  everything that was done. No section labels by default.
- **The ask, as an invitation.** Say what you actually want from them and why their input
  matters. Skip generic closers like "Take a look and let me know."
- Mention what's next in a clause or one short line, not a labeled section.

Labeled sections (**The idea:** / **Where it is today:** / **Next:**) are a fallback for when
the post has to be skimmed in a few seconds. Don't open with them.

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

- It narrates process ("a coding agent did X, then a critic did Y, then …") instead of leading
  with what happened and why it matters.
- Every sentence is the same length and shape.
- The title or opener is a topic label rather than a reason to read.
- Findings are described in adjectives instead of what changed.
- The close is a generic "Take a look and let me know."
- It would read the same if you swapped in a different project.

### Example

Mechanical:

> **Design eval loop: agents redesigning a page with a critic in the loop**
> **The idea:** design rules alone get an agent to a cleaner page, not a better one.
> **Where it is today:** a coding agent rebuilt Admin Settings using our Vault rules. A critic
> agent trained on my design taste reviewed each version. After 11 cycles the page is grouped
> and much less button-heavy.

Alive:

> **Design rules got our agent to a cleaner Admin Settings page. They never got it to a better one.**
> What did: a second agent that critiques each version the way I would, blind, and sends the
> first one back to fix what it found. After 11 rounds the page is grouped and far less
> button-heavy.

The second leads with the finding, uses fewer steps, and sounds like a person.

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

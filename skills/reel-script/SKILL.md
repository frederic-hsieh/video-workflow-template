---
name: reel-script
description: Write a spoken Instagram Reel script (talking-head short video) in the creator's own voice - hook, one-line summary, proof line, story, takeaway, and their usual CTA and sign-off - sized to about 2 minutes. Use whenever the creator asks for a reel script, video script or short-video script, or wants to turn an article, notes, a test, an event recap, a tutorial or a personal story into a video they will say on camera, or asks to tighten, shorten, or make an existing script sound more spoken. Not for editing footage (use edit) or written posts.
---

# Write a reel script

The creator records talking-head Reels, reads the script on camera, and edits the footage afterwards. The script's
job is to be **said**, not read: every line must sound natural out loud on the first take.

Before drafting, read:

- [references/lessons.md](references/lessons.md): what the creator changed in earlier drafts. These are newer and
  more specific than the rules below; when they conflict, the lesson wins.
- [references/examples.md](references/examples.md): the creator's past scripts with notes, once they add some. They
  show the voice better than any rule here.

## The creator

From `my-setup.yaml`: `creator` (channel, topics, site, bio line), `language` (spoken language, speaking rate,
fillers) and `voice` (CTAs, sign-off, words to avoid). Ask for an empty field the script needs and write the answer
there. Measure `language.speaking_rate` from the first recorded transcript if it is empty.

## Where files go

Scripts live in the episode folder (the `edit` skill → "Folders"): the YouTube script in `2-YouTube-script.<lang>.md`,
every Reel in `3-Reels-script.<lang>.md` as `## R1 <hook>`, `## R2 ...`. A standalone Reel goes there too. If the
section already exists, the creator has probably edited it: archive the current file to
`99-Versions/<date>-<file stem>-<short-reason>.md` before replacing the section, and keep their wording wherever it
still works. Never keep a working copy elsewhere.

Every time you hand over a new draft, also save an untouched copy as
`99-Versions/<YYYY-MM-DD>-<file stem>-agent-draft.md` (add `-v2`, `-v3` for later drafts). The creator edits the
master directly; this frozen copy is what the learning step compares their final against.

## Length: from the Reel format's target

Target = the Reel format's `target_length` (default about 2 minutes) x `language.speaking_rate`. If the rate is
empty, use an average speaker's (about 140 English words or about 230 Chinese characters a minute; for another
language, measure it from one of the creator's transcripts) and say which rate you used. A fast speaker will land
under the target; that's fine.

Report the count at the end of the file. The target is a guide, not a cap. When the material doesn't fit, don't drop
content on your own: the creator decides what matters. Follow any priorities they give. If they gave none, keep
every beat, write it tight, and list in the Notes which beats you'd cut first and how much each would save. A
tutorial or news recap can be shorter (60-80 s); don't pad.

## Structure

### 1. Hook - one sentence

The first sentence decides whether people keep watching. Strong hooks are usually one of:

- **A question the viewer wants answered**: "If you bet on the favourite in every race, would you end up ahead?"
- **A surprising result**: "I cut a ten-minute video without opening an editor."
- **A common belief, then a crack in it**: "Everyone says AI can edit your videos. It still gets half the cuts wrong."

Make it concrete (a number, a name, a result). Avoid generic openers ("Today let's talk about...") unless the topic
itself is the hook.

### 2. Summary - one sentence

Say what this video gives the viewer: "I tested it on 140 cases." / "In this video I'll show you how to...". This is
the promise the rest of the video pays off.

### 3. Who I am - one sentence, optional, usually a proof line

Prefer a **proof line tied to this topic** over a bio: what the creator has already done that makes them worth
listening to here. Use the short bio only when the audience is new or the topic is broad. Skip this beat if it would
slow down a strong hook.

### 4. The story

Tell it in order, as something that happened to the creator, not as an essay:

1. **Context**: what they saw, wanted, or tried.
2. **What they did or expected**: the method, the step, the hope.
3. **Turn**: the result, the surprise, the problem. Set it up with a short spoken question: "And the result?"
4. **Why**: explain the turn plainly, with the key number or example.
5. **Honest feeling or limit**: "Was I disappointed? A little." Admitting what they don't know yet builds trust.
   Never invent feelings or experiences the creator didn't supply.

For **tutorials**, the story is the steps: signpost them (first, then, finally), one action per sentence, and name
exact UI labels in their original language (`Settings`, `Enable Automation Server`). Group warnings as "Two things
to watch out for." For **lists and recaps**, say why each item matters to the viewer in one clause.

### 5. Takeaway - one sentence

Generalize the lesson so it applies to the viewer.

### 6. CTA + sign-off

Pick **one** main CTA, matched to the video (comment keyword for a resource, the full write-up on `creator.site`,
follow; pick from `voice.ctas`). Optionally tease the next video in a series. End with `voice.sign_off`.

## Spoken voice

- **Short sentences, one idea each.** If a sentence needs a breath in the middle, split it. Clauses stacked in front
  of the verb read fine on a page and trip the speaker up on camera.
- **Spoken connectors are welcome** ("so", "and then", "honestly", "OK, first"). A script without them sounds read.
- **Keep technical terms as the creator says them**, often in English even in another language.
- **Concrete over vague.** If the source has the number, use it; if it doesn't, don't invent one: leave a
  `[number needed]` note.
- **Talk to one viewer**: "you", not "everyone".
- **Caveats stay, but short**: one plain sentence, not a paragraph.
- **One language and script variant.** No em dashes or semicolons in spoken lines; they have no sound.
- Don't turn the script into an article summary. If the input is an article, pick the one story the video tells and
  drop the rest; viewers can't scroll back.

## Output format

```markdown
# <Topic> | Reel script

Format: talking head, about <N> seconds · Source: [[<article or notes link>]]

## Spoken text

<hook>

<summary>

<proof line>

<story paragraphs, one beat per paragraph>

<takeaway>

<CTA>

<sign-off>

---
Count: <words or characters> (about <N> s at the creator's pace)
Notes: <missing facts, choices to confirm, beats cut for length>
```

One beat per paragraph; the creator reads paragraph by paragraph. Add a visual cue in brackets on its own line only
when the line depends on what's on screen (a screenshot, a UI step, a chart): `[on screen: Settings → Automation]`.
Talking head is the default and needs no note.

## Before handing it back

Read the script aloud in your head at speed and check:

- Does the first sentence work with no context?
- Is the summary in the first ~10 seconds?
- Could any sentence be split? Any written-only phrasing left ("therefore", "furthermore", "in conclusion")?
- Is every number from the source?
- One CTA, then the sign-off?
- Count in range?

Write descriptions (`## YouTube`, `## Instagram R1` ... in `4-Descriptions`) when the creator asks. A description
summarises what they talk about in different words: never paste lines from the script.

## Learn from the creator's final version

This skill improves by comparing what you drafted with what the creator actually kept. Do this when they say a
script is final, recorded, or ask you to check their version against yours. If a recorded video exists, its
transcript is the truest final, since people change lines on camera.

1. Diff the frozen `-agent-draft` copy against the final master (or transcript). Also read any feedback given in
   chat during the session.
2. Sort each change: **voice** (word choice, connectors, language mixing), **structure** (hook, order, beats added or
   removed), **content** (facts corrected or added; topic-specific, usually not a lesson), and **length** (what was
   cut or kept when over target).
3. Turn the repeatable ones into short, general lessons. A lesson says what to do and why, with a before/after pair
   from this script: `draft: "therefore" → final: "so"` is evidence; "use 'so', not 'therefore', in spoken lines" is
   the lesson. Skip one-off edits.
4. Append them to `references/lessons.md` under the date and topic. If a lesson repeats or contradicts an earlier
   one, update that entry instead of adding a duplicate. When a lesson has held across three or more scripts,
   propose moving it into this SKILL.md and ask the creator before editing.
5. Show the creator the lessons you recorded in a short list so they can correct them.

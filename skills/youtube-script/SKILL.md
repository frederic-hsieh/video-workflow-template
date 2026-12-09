---
name: youtube-script
description: Write the creator's long-form YouTube episode texts in the episode folder - the pure-text teleprompter script (2-YouTube-script), the shoot and edit plan (5-Plan) and, after the cut, the YouTube title, description, chapters and a social post (4-Descriptions). Use after the episode board, when the creator asks for a YouTube script, teleprompter script, a shoot plan, or the YouTube title and description. Not for a standalone Reel script (reel-script), Reels cut from the video or their Instagram captions (reels-from-youtube), or the research board (episode-board).
---

# YouTube script

Stage 2 of the `edit` pipeline for long-form YouTube. Input: the episode board and `1-Research.md`. Output, in the
episode folder `<notes>/<date> - <topic>/` (`my-setup.yaml` → `folders`): `2-YouTube-script.<lang>.md` and `5-Plan.<lang>.md` before
the shoot, `4-Descriptions.<lang>.md` after the cut. Edit these files in place; the creator edits them often. Write
in the creator's spoken voice as in `reel-script` → "Spoken voice" (short lines, spoken connectors, concrete
numbers, no invented ones, talk to one viewer). Language, CTAs and sign-off come from `my-setup.yaml`
(`language`, `voice`, `creator.site`); record the creator's corrections there or in this skill with the date.

## 1. Shape the episode (with the creator)

- From the board, pick the one question the video answers and 2-4 parts that answer it, as a short beat list
  (section titles with rough minutes) at the top of `5-Plan`. When the `edit` pipeline starts a new video, don't
  wait for approval: write the plan and script from it, and the creator changes the beats in the file. Ask first
  only when the angle itself is unclear.
- The hook (first 30 s) is the most concrete fact of the story (a number, a date, a result), then why it matters,
  then what this video covers ("First ... Second ...").
- End with the creator's own view, one question for the comments, and the call to action (`voice.ctas`,
  `creator.site`).
- Length: say the estimate and what could be cut to shorten it.

## 2. `5-Plan`: the shoot and edit plan

Write it before the script, so the script follows the beats.

- Header: format line, length estimate, "facts as of <date>", a link to the script and to `1-Research`.
- One `###` section per beat, titled with its rough length, each with:
  - **On screen:** what is on screen (chart, screenshot, card, the creator talking). These feed `fine-cut` step 2.
  - The points, with the numbers and their sources (for prices: exchange, pair, time zone).
  - **Key line:** one quoted line, worded exactly as in the script.
  - **Further reading:** source links; ⭐ the ones to read first, ⚠️ facts to re-check right before filming.
- A last `### Later topics` for topics left for a later video.
- `## Explainer plan` is added later by `explainer-plan`; leave room, don't write it here.
- Link the setup picture from stage 1b (`edit` → "Shooting guide").

## 3. `2-YouTube-script`: the teleprompter text

- Starts with the collapsed `> [!info]- Overview` callout (status, video project, Edits project names, what is
  posted where), then `# YouTube script`, then the spoken text only.
- Pure text for the teleprompter: no headings inside the speech, no markdown, no visual cues, no `⚠️` flags. Short
  lines, one breath each; blank line between paragraphs, two blank lines between beats.
- Numbers written as spoken. Technical terms as the creator says them (often in English).
- No em or en dashes and no semicolons: they have no sound.
- One take per line is the goal: a line the creator has to say twice becomes a manual cut later.
- Every key line in the plan appears word for word in the script.

**Screen walkthroughs** (the creator talks over a screen recording, with `editor.screen_recorder`): only the opening
and the ending are word for word. Between them, each beat is a cue block for the recorder's speaker notes: a line
`<n> | <beat title>`, 2-4 short points, then the beat's key line on its own line. Still no markdown, links or flags.
Where the creator's own example is needed, write a "tell your own example: ..." prompt; never invent their
experience.

## 4. After the cut: `4-Descriptions`

Write from the locked cut's transcript, not the script (ad-libs and dropped lines change what was said). Open with a
question, answer it briefly in a few points, mostly in new words, never quote the script line after line.

- `## YouTube`: title; description (hook facts, "this video covers three things" as a numbered list, the creator's
  view, a comment question, a "not financial advice" line when it touches money, channel line with `creator.site`,
  follow links, chapters, references); a `language.second_language` title and description if set; pinned
  comment; upload settings.
- Chapters: a few, matching the description's points, not one per beat.
- `## Threads` (or another social network): a draft post pointing to the video. The creator posts it.
- `## Instagram R<n>` sections are written by `reels-from-youtube`.

## Check: before handing it back

| Check | Pass when |
| --- | --- |
| Beats | every plan section has On screen, points with sources, one key line, and its words appear in the script |
| Teleprompter | the script body has no markdown, brackets, links or flags; no line needs two breaths |
| Facts | every number has a source and a date; anything time-sensitive is marked ⚠️ in the plan |
| Language | the script is in `language.spoken` only (one script variant); no dashes |
| Length | the estimate is stated, with what to cut if it runs long |

Report what changed and which facts are still ⚠️. On FAIL follow the `edit` skill → "Check, fix, check again".
Earlier drafts go to `99-Versions/<YYYY-MM-DD>-<stem>-v<N>.<ext>` before a rewrite.

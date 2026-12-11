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
  - The points, with the numbers and their sources (for live figures such as prices: where, which market, what time zone).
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

**With a teleprompter** (`shoot.teleprompter: true`), **every beat is word for word, screen walkthroughs included.**
Talking points for a screen walkthrough sound easy but are hard to say well in one take. **Without one**, write per
beat its key line word for word plus 3-5 short talking points, and keep the rest of this section's rules. Keep a short section marker per beat (`<n> | <beat title>`) so the creator
knows which screen to show, and say in the overview that markers are not spoken. Where the creator's own example is
needed, take a real one from their edit logs or notes, write it in, and list it for them to confirm. If none
exists, leave the line out and add the question to `folders.open_questions`. Never invent their experience or
numbers.

## 4. After the cut: `4-Descriptions`

Write from the locked cut's transcript, not the script (ad-libs and dropped lines change what was said). Open with a
question, answer it briefly in a few points, mostly in new words, never quote the script line after line.

- `## YouTube`: title; description (hook facts, "this video covers three things" as a numbered list, the creator's
  view, a comment question, a "not financial advice" line when it touches money, channel line with `creator.site`,
  follow links, chapters, references); a `language.second_language` title and description if set; pinned
  comment; upload settings.
- Chapters: a few for a talk (matching the description's points); one per step for a step-by-step tutorial, where
  viewers jump to the step they need (`publish.chapters`). Time each from the caption where that part starts;
  YouTube needs the first at 0:00 and every chapter at least 10 s long (merge shorter ones).
- One `## <network>` section per `publish.social` entry (default Threads): a draft post pointing to the video. The
  creator posts it.
- `## Instagram R<n>` sections are written by `reels-from-youtube`.

## 5. Subtitles and cover

- **Subtitle files** from the final cut's captions, not the script: read the caption elements from the live
  timeline at the exported cut (its end time matches the export), then write `6-Captions.<lang>.srt`, one cue per
  caption. For a second language (`publish.subtitles`), translate by phrase group: caption lines are often half a
  sentence, so join a few lines into one translated cue with the first start and the last end, covering every
  caption exactly once.
- **Cover:** options as rendered images, labelled with letters; the creator picks. A minimal way that needs no
  design tool: grab 2-3 strong frames of the creator (`ffmpeg -ss <t> -i <export> -frames:v 1 frame.png`), lay each
  out in an HTML page at the cover size with a 2-5 word headline in `look.fonts.title` and `look.brand_colours`
  plus `look.logo`, and screenshot it with Playwright. Big text the face doesn't cover; readable at phone-thumbnail
  size. For YouTube: 16:9, at least 1280x720, under 2 MB (a 2560x1440 PNG is usually 1-1.5 MB). Put the pick in
  the episode's `assets/`.

## Upload checklist (YouTube)

The creator publishes; the agent can help in the browser where they are signed in. Check which channel the browser
is on first: one Google account can hold several.
- **Subtitles:** the spoken-language file under Video elements → Subtitles (with timing). Other languages are
  translations: Languages → Add language → subtitles only (leave its title and description blank unless the
  creator wants them).
- **Auto-dubbing:** YouTube may add an AI-dubbed audio track on its own (Languages shows "Processing" under Audio).
  Tell the creator; they review or remove it.
- **Declarations:** paid promotion and AI use (the AI-use question is about realistic synthetic content; editing
  real footage with AI doesn't count). Ask the creator; never answer for them.
- **Title A/B test** (Details → A/B Testing): up to three titles, judged by watch time. Suggest one title per angle;
  it runs once the video is public.
- **Two editors on one draft:** if the creator has the upload dialog open, don't save details from another tab;
  subtitles are separate and safe.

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

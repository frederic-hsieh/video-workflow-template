---
name: rough-cut
description: Make the rough cut of the creator's talking-head footage on the Instagram Edits timeline - transcribe, keep the best take of each line, drop false starts and unwanted fillers, tighten pauses, keep the end tail, then even the pace, ending at Checkpoint 1. Use after a preprocess skill (camera-preprocess or a camera's own) has the footage on an Edits timeline, or when the creator asks to cut retakes, remove pauses, tighten or pace a video. Not for framing, final caption styling, visuals or sounds (fine-cut) or for driving Edits in general (edits-app).
---

# Rough cut

Input: one Edits project with the footage on its timeline, set up by the camera's preprocess skill. Output: a
paced, tight cut that passes Checkpoint 1. Drive Edits with the `edits-app` skill. Log decisions in the project's
`NOTES.md`.

**Setup:** read `my-setup.yaml` first (the `edit` skill → "Setup file first"); the values in `backticks` below like `cut.pause_keep_short` are its fields. When the creator corrects a result, record it there or in this skill with the date (`onboarding` → "Grow it over time").

**One rule for every cut:** land it on `quietPoint {id, seconds, window:0.3}`, never inside a word.

## Steps

1. **Transcribe.** Snapshot `elements` to `work/snapshot-before-cut.json`. Run
   `transcribeClip {id, language:"<language.transcribe_code>", mergeSplitWords:true}` and save it as `work/transcript.json`. Fix names
   and terms with `language.term_fixes` (misheard word → correct spelling; add each new one there, so the next video
   gets it for free);
   the creator's spoken words are the reference. `lines` are word indexes into `words`, not seconds.
2. **Pick the takes.** Most creators repeat a line until it's right, so the good take is usually the last one, but
   compare: when an earlier take is clearly better (cleaner, more energy) and complete, keep that one and say why
   in the take map. A later partial attempt never replaces an earlier complete take.
3. **Drop false starts and restarts:** half sentences begun again, self-talk ("let me try that again").
4. **Drop fillers that weren't meant** (`language.fillers`, a doubled "so"), only where
   the cut sounds natural. Keep fillers that carry the rhythm of a sentence.
5. **Keep the end tail.** The final take of the video keeps `cut.end_tail_seconds` (default 1-2 s) after its last word, even while the creator
   reaches for the camera. Only the very end: every other take is trimmed tight.
6. **Write the cut list, then cut once.** Steps 2-5 only mark ranges (kept or dropped, and why) in `NOTES.md`.
   Then `splitAt {id, times:[...]}` all marks in one call, select the unwanted pieces, `delete` with ripple on
   (check `rippleState`). Never `deleteProject`.
7. **Tighten pauses.** `findPauses` (min 0.12 s) on every clip. Cut each pause down to `cut.pause_keep_long_form`
   either side of the words for long-form (default 0.07 s, a little breath), and `cut.pause_keep_short` for
   vertical shorts (default 0.04 s). Working defaults, not a measured optimum.
8. **Even the pace.** Measure syllables (or words) per second in 8-20 s sentence windows. Take the creator's faster
   reading (80th percentile) as the baseline and speed each slower window by (baseline/rate)^0.6, clamped to
   1.00-`cut.pace_max_speed` (default 1.12) in 0.02 steps. These are working defaults, tune by ear: the 80th
   percentile is the creator's own good pace, and the 0.6 power closes only part of the gap, so slow parts get
   closer to it without sounding sped up. Split at `quietPoint`, then `setSpeed` each piece.
   **Long-form camera A-roll** stays at 1.0x unless `cut.pace_long_form_aroll` is true: sped-up talking on camera
   can feel too fast in a long video. **Screen demos** are the opposite: they run slow, so speed the whole demo
   part evenly, about 1.1x (same cap), with the sound. Write the small scripts for this in
   the project's `work/speed/` (windows, plan, apply, time map). Pace runs last, after every cut, because the
   speeds depend on the final pauses; and before framing, captions and explainers, because those are timed on the
   paced cut.

## Screen recordings: cut inside the recorder

When `editor.screen_recorder` keeps click data (Screen Studio, for example), do steps 1-8 in the recorder's own
editor, not in the video editor. Its zooms, cursor and typing speed-ups come from click data that only the recorder
has, and they follow the cuts made there; cuts made after export can strand a zoom. Use what it offers:

- edit by transcript (select words, delete, and that part of the video is cut): steps 2-4;
- the filler-word and silence remover: steps 4 and 7 (check its settings match the pause rule);
- speed per section: step 8, and speed instead of cuts for on-screen actions.

Two changes from camera footage: never cut in the middle of an on-screen action, and keep a pause that lets a
result appear. Drive it by computer use. Check the transcript before cutting by it, and re-check captions after
silence removal (transcript timings can stay on the old recording). Checkpoint 1 is the same, run on the export.

## Checkpoint 1

`duplicateProject` the result as "… (after cut)" so it can be rolled back. Then run `transcribeClip` once on the
new timeline and save it as `work/transcript-after-cut.json` (captions, explainers and Reels all read this file).
The cut moved every time, so the first transcript no longer matches; the new one shows what is
actually said now, and its word times feed the captions later.

**Review captions.** Before the review, put plain captions on the cut from that fresh
transcript: one text element per transcript line, default style, bottom, on one lane (`edits-app` → captions).
They make the review readable: a stretch with no caption is a pause or dead air, a line shown twice is a
double, a caption that starts or ends mid-word is a clipped edge. They are working captions, not the final
ones. After any further cut, delete and regenerate them from a new transcript rather than patching them by
hand (a ripple delete can drop a caption that overlaps the cut). `fine-cut` step 4 restyles and fixes them.
Screen recordings, if the recorder shows its own captions (Screen Studio does): load the transcript as its preview captions for the review instead (set its
language to `language.transcribe_code` first; auto-detect can mistake one language for another), and turn them off before the export.

| Check | Pass when |
| --- | --- |
| Nothing lost | every line of the script (`2-YouTube-script` or the Reel's script) is still said once |
| No doubles | no repeated line; a line that runs slow for its length is a hidden double |
| Clean edges | every first and last word whole; no cut inside a word |
| No restarts | no false starts or unwanted fillers left |
| Tight | no pause over about 0.3 s unless kept on purpose |
| No flash frames | `edits-app/scripts/shortclips.py` finds no main clip under 0.2 s with a jump on both sides |
| End tail | `cut.end_tail_seconds` after the final word, and only there |
| Review captions | every line captioned from the new transcript, no caption text wrong for a name or term; uncaptioned gaps match the pauses you meant to keep |
| Even pace | rate spread narrower than before; no piece above `cut.pace_max_speed` |

Runs by itself at the end of this skill; on FAIL follow the `edit` skill → "Check, fix, check again".

Report: length before and after, rate spread before and after, and that listening was not done unless someone
listened. Then the Notes check in the `edit` skill.

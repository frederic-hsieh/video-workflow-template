---
name: fine-cut
description: Make the fine cut of the creator's video on the Instagram Edits timeline, after the rough cut - grade and framing, the visuals plan, explainer scenes and cards, captions, sound effects and clean-up, ending at Checkpoint 2 (delivered?) and the handoff. Use after rough-cut's Checkpoint 1, or when the creator asks to frame, add animations, cards, b-roll, captions or sound effects to a video or reel. Not for the cut itself (rough-cut), splitting into Reels, covers or posting captions (reels-from-youtube), or driving Edits in general (edits-app).
---

# Fine cut

Input: the paced cut that passed `rough-cut` → Checkpoint 1, with its fresh transcript. Output: a framed, captioned
video with its visuals and sounds, handed to the creator after Checkpoint 2. The creator adds the music and exports.
Drive Edits with the `edits-app` skill. Log decisions in the project's `NOTES.md`.

**Setup:** read `my-setup.yaml` first (the `edit` skill → "Setup file first"); the values in `backticks` below like `cut.pause_keep_short` are its fields. When the creator corrects a result, record it there or in this skill with the date (`onboarding` → "Grow it over time").

**The order matters.** Framing first, because zooms change where captions can sit. Visuals before captions, because
captions move over animations. Sounds last, because they land on the visual beats.

Before the first bulk change, `duplicateProject` and save an element snapshot (`elements` →
`work/<project>-snapshot-fine-cut.json`).

## Steps

1. **Grade, then framing.**
   - **Grade** (whole-frame colour on every A-roll clip, `setColorGrade`), before anything is rendered from the
     A-roll. Start from the camera's `grade` in `my-setup.yaml` (empty until the creator approves one; then grade only when a
     `frameSheet` shows a problem). Show a before/after sheet (4 frames, same times), the
     creator picks, then apply to all clips and check one exported frame (the Edits preview can differ): export a short range, or ask the creator for an
     export, and compare `ffmpeg -ss <t> -i <export> -frames:v 1` with the `frameSheet` frame at the same time. A grade
     the creator approves for a camera goes into that camera's `grade` field. Anything rendered outside Edits that
     shows the A-roll (explainer camera bubble, covers) must match the grade (fit curves to Edits frames). Never
     relight the face in post; light is fixed at the shoot.
   - **Framing.** Measure the face with `detectSubjects`, zoom with `setTransforms` scale.
   - Face size: `look.face_height` (default 22% of frame height, 25% on punch-ins, 26% for the opening hook). Keep
     shots at least `look.min_shot_seconds` long, so the framing doesn't flip every line.
   - **16:9:** the eye line at `look.eye_line_16x9` (default around the top third). A guide, not a fixed value.
   - **9:16:** `look.face_position_9x16` (ask if it says "ask per Reel"). No text above `look.safe_top_9x16` px
     of 1920: the phone's notch and Instagram's top bar cover it.
   - Tutorial or screenshot-heavy parts: `look.tutorial_layout` (default content top, creator bottom at y ~0.78).
2. **Visuals plan.** Decide where pictures help, from the transcript and the episode's `5-Plan`.
   - **Explainer scenes** only for the 2-3 hardest or most valuable topics of the episode: `explainer-plan`, then
     the creator approves.
   - **Cards** (a simple floating card: a number, a chart, a quote, a step list) where one visual helps. Don't
     overuse them: many points land better with the creator simply talking.
   - Screenshots and cutaways from the episode board.
   - List them with their cue words in `NOTES.md` before building.
3. **Build and place the visuals.**
   - Explainer scenes with `explainer-build`; cards rendered by whatever card tool the creator uses (Remotion, a
     Figma export, HTML screenshots; `look.cards`), in the brand colours and fonts from `look`. **No card tool:**
     write each card as a small HTML page in the brand look (`look.brand_colours`, `look.fonts`; one accent
     colour reads best), screenshot it with
     Playwright to a PNG at the canvas width, and `addOverlay` it; a number or a short quote can also be an Edits
     `addText` with an `addShape` box behind it. Cards and explainers are both cued from the current transcript's word times.
   - **Back-to-back cards** (one list whose highlight moves item by item, steps that advance) must run with no gap
     and no fade between them: render each to end exactly on the next one's start frame (snap cue times to the
     frame, e.g. 1/30 s), render the follow-on cards without their entry animation and the earlier ones without
     their exit. A 1-frame gap or a fade-out/fade-in shows the creator flashing through. Check a `frameSheet` at
     every join frame.
   - Every non-overlapping visual goes on **one overlay track**; add a second track only where two overlap in time.
   - Start each animation on its own background (a fade from black flashes dark at the cut). No A-roll flash
     between back-to-back explainer scenes. The camera bubble in explainers is optional.
4. **Captions** from the review captions `rough-cut` added at Checkpoint 1: fix their text, restyle and position them (`edits-app` → captions). If the cut changed after Checkpoint 1, regenerate them from a fresh transcript first.
   - One line per phrase, a 2-frame gap between lines, all on one lane.
   - **Size by format:** a caption size that reads well on a 9:16 Reel reads tiny on a 16:9 canvas
     (`look.caption_size_9x16`, `look.caption_size_16x9`; defaults 18 pt and 32 pt at y 0.88). Always check one
     caption on a frame at the delivery size before adding hundreds.
   - Position: `look.caption_position` (default bottom, y 0.75; over an animation y 0.68). Move a caption to
     the top only while a held object really covers its band, checked per caption on frames. Style:
     `look.caption_style` (`edits-app` `style.json`, filled from the creator's look during onboarding).
   - Over a full-screen card, put the caption in the card's empty bottom band, never across its content. Over a
     screen recording, keep captions low (16:9: y 0.88) so the content stays readable.
   - Style per caption right after `addText` (select that one caption, apply, next). Never build a selection of
     hundreds of captions one `selectById {addToSelection}` at a time: it hung Edits for 10+ minutes.
   - **Caption text:** fix names and terms (`language.term_fixes`), drop filler-only lines, never break inside a
     word or a name. Language-specific rules from `language.caption_rules` and `language.caption_conversion` (for
     example, Chinese: OpenCC `s2tw`, not `s2twp`, which rewrites words; no break inside a Latin word or before a
     trailing particle). Words that fall on a cut can be missing from the
     transcript: read the lines once and add them back.
   - **Lip sync after the creator's trims:** caption starts drift when the creator trims around them. Check each
     caption start against the speech (render the timeline audio, find the speech onset within about ±1 s, or
     transcribe 1 s from the caption start) and move only the ones that are off. Read the neighbours before moving
     one: an automatic match can jump into the next phrase.
5. **Sound effects** from `sound.sfx_library` (a folder sorted by job, listed in the notes' `Audio/Sound effects library.md`: for example transitions,
   reveals, twist, on-screen clicks).
   - Place each on its visual beat. Never two within 0.12 s; no pop on every item.
   - Levels: when the library's sounds are loudness-matched, one setting fits: `sound.sfx_level_db` (default -16 dB), whooshes `sound.whoosh_level_db` (-22 dB).
   - Meme sounds are for Reels first (copyright claims on YouTube).
   - Import with `addMedia {path, audioKind: "soundEffect"}` or `importToMediaBin` +
     `addMediaPanelItemsToTimeline {startTime}`. Nothing from the editor's own library unless `sound.use_editor_library`.
   - Music is not this skill (`sound.music`; by default the creator picks it while finishing). On YouTube, music
     comes only from a source cleared for YouTube (`sound.music_youtube`, default the YouTube Audio Library).
   - Sounds are separate audio elements: when the creator trims or ripples main clips later, check each sound is
     still on its beat and re-cue the ones left behind (delete and re-add at the new time).
   - **Loudness across sources:** when the timeline mixes sources (camera A-roll, a screen-recorder export, a phone
     clip), measure each one's integrated loudness over the parts used (`ffmpeg ... ebur128`) and match them, not
     the same dB setting on each. Make a loudness-matched copy of the quieter source (two-pass `loudnorm` to the
     main source's LUFS, true peak -1.5 dBFS, video copied) and swap it under its clips (`replaceElementMedia`,
     then check source in/out and speed). A plain +dB in the editor clips the peaks. A screen recorder's mic can sit
     10 dB under the camera.
6. **Clean up.**
   - A sound goes when its picture goes; no sound left where its visual moved.
   - Captions all on one lane, none hidden under a visual.
   - Visuals on the fewest tracks.

## Checkpoint 2: delivered?

One checkpoint before the handoff. It asks whether every task of this skill was delivered, then whether the
timeline is clean. `duplicateProject` the result as "… (fine cut)" first.

| Task | Delivered when |
| --- | --- |
| 1 Framing | every shot framed as decided (face size steady per shot, eye line as set; Reels as the creator asked) |
| 2-3 Visuals | every item on the visuals plan in `NOTES.md` is on the timeline at its cue word, or marked dropped with a reason; nothing on the timeline that isn't on the plan |
| Sound | every source at the same integrated loudness (±1 LU), no peak above -1 dBFS |
| Media and loudness per clip | `edits-app/scripts/timeline_audit.py media`: every stretch plays the file it should; `loudness`: no clip flagged without a reason (clip volume beyond ±3 dB, or a long clip more than 1.5 LU off) |
| 4 Captions | size right for the format, checked on a frame; one caption per transcript line, all on one lane; about 5 lines spread over the video match the words (lip sync); none under a visual or at the very top |
| 5 Sounds | each sound on its beat, from the library, at its level; none without its picture |
| Clean edges | `frameSheet` at every visual edge: no black flash, no gap, no double; `check_cuts.py` (report only) finds no black frames that a `frameSheet` confirms |
| No flash frames | `edits-app/scripts/shortclips.py` finds no main clip under 0.2 s with a jump on both sides (`--fix` deletes them with ripple and re-adds lost media overlays; lost text is listed for re-adding by hand) |

Report as a delivery list: each task, delivered or not (and why), then the clean-timeline checks. Say what was not
watched or listened to. Then tell the creator the Edits project name; they add the music, run the Safe Zone Check
and export.

Runs by itself at the end of this skill; on FAIL follow the `edit` skill → "Check, fix, check again".

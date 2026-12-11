---
name: edit
description: Front door for editing the creator's videos, from footage to a packaged upload. Reads my-setup.yaml, picks the branch (which camera or screen recorder; long-form that becomes Reels, or a standalone short), then routes each stage to the skill that owns it (onboarding, episode-board, youtube-script, reel-script, camera-preprocess or a camera's own preprocess skill, rough-cut, fine-cut, explainer-plan, explainer-build, reels-from-youtube, edits-app). Use when the creator starts a new video, episode or video project (or names a topic for one), asks to edit, cut or finish a video, reel or YouTube episode, hands over footage, asks "what's next" on a video, or says "update the edit pipeline".
---

# Edit (video)

The router for video editing. It holds the order, the two branch decisions, the folders and the checkpoints. The
steps themselves live in the skills it points to. Don't copy their rules here; link to them.

## Setup file first

Every personal choice (cameras, editor, formats, language, look, sound, who reviews what) lives in `my-setup.yaml`
at the root of the cloned repo (find it from this skill's real path: `realpath <skills>/edit`, then
`../../my-setup.yaml`). Read it before anything else.

- **Mostly empty?** Run the `onboarding` skill first.
- **A field this task needs is empty?** Ask that one question, write the answer into the file, carry on.
- **The creator corrects you or states a preference?** Record it with the date (`onboarding` → "Grow it over
  time"). The setup gets better with every video.

The picture of this pipeline is the Excalidraw drawing `examples/pipeline.excalidraw` (or the creator's copy,
`<notes>/Video editing pipeline.excalidraw.md`). The creator edits it to change the pipeline (see "Updating the
pipeline").

## Folders

Text and media live apart. The paths come from `my-setup.yaml` → `folders`.

| Where | Holds |
|---|---|
| `<notes>/<date> - <topic>/` (episode folder, layout in `vault-template/Videos/AGENTS.md`) | Text masters: board, research, scripts, descriptions, plan, chosen covers in `assets/`, old drafts in `99-Versions/` |
| `<projects>/<date>_<slug>/` (video project) | `source/` (original clips, never modified), `work/` (transcripts, snapshots, renders), `export/`, `NOTES.md` (stage reached, decisions, editor project names) |
| `<editor_media>/<project>/` (Instagram Edits only) | Copies of the media Edits plays by path |

Text masters live only in the episode folder; the creator edits them there, so never keep a working copy elsewhere.
New creators without a vault copy `vault-template/Videos/` into their notes.

## Start

1. Read `my-setup.yaml` (above).
2. Find the project. Reuse an existing video project and episode folder for a revision. For a new video create
   both now (see "Intake"). The project key (`MMDD topic`) sits at the top of `NOTES.md`.
   - **A new video runs stages 1, 1b and 2 by itself.** When the creator starts a video or names its topic, go
     straight on: `episode-board`, the setup picture (1b), then `youtube-script` or `reel-script`. Don't stop to ask
     whether to do the next one. Draft the beat list yourself from the board and write it at the top of `5-Plan`;
     the creator changes it in the file. Ask only what changes the direction (the angle, where the face goes).
3. Settle the two branch questions from the files first. Ask only if the files don't answer them.
   - **Footage:** match each clip's file name to a `cameras` entry in `my-setup.yaml` (`files` pattern) and use that
     camera's `branch` skill (usually `camera-preprocess`). A screen recording goes to `camera-preprocess` →
     "Screen recordings". An unknown device: probe it, ask what it is, add it to `cameras`.
   - **Output:** match the take to a `formats` entry (aspect, script type). A long-form take with
     `becomes_reels: true` later goes through `reels-from-youtube`.
4. Read `NOTES.md` to see which stage the project has reached, and resume from there.

## Stages

| # | Stage | Who | Do it with |
|---|---|---|---|
| 0 | Setup (once, then grows) | Agent asks, creator answers | `onboarding` |
| 1 | Research | Agent | `episode-board` |
| 1b | Shooting guide | Agent | Once the board settles the format: a one-page setup picture for this episode, from "Shooting guide" below and the creator's gear list (`shoot.gear_list`). A top-down drawing (Excalidraw or SVG): camera, key light, mic and teleprompter positions with distances, plus a framing sketch showing face height (`shoot.face_height_raw`) and, for vertical, `look.face_position_9x16` (ask if it says "ask per Reel"); gear photos beside each item if the creator has them. Export PNG to the episode's `assets/setup.png` and link it from `5-Plan` |
| 2 | Script | Agent, creator edits | Long-form: `youtube-script` (`5-Plan`, then `2-YouTube-script`; `4-Descriptions` after the cut). Standalone short: `reel-script` (`3-Reels-script`) |
| 3 | Shoot | Creator | With the setup picture from 1b |
| 4 | Intake and setup | Agent | "Intake" below, then the camera's `branch` skill (`camera-preprocess` or the camera's own). Each ends with its Preprocess check |
| 5 | Rough cut | Agent | `rough-cut` steps 1-8: transcribe, takes, false starts, fillers, end tail, cut once, pauses, pace |
| CP1 | Checkpoint 1 | Agent (+ creator if in `review.checkpoints`) | `rough-cut` → "Checkpoint 1" |
| 6 | Fine cut | Agent | `fine-cut` steps 1-6: grade and framing, visuals plan, explainer scenes + cards, captions, sound effects, clean up. Explainer scenes only with an explainer kit (`look.explainer_kit`): `explainer-plan` → (creator approves) → `explainer-build` |
| CP2 | Checkpoint 2: delivered? | Agent (+ creator) | `fine-cut` → "Checkpoint 2", then tell the creator the editor project name |
| 7 | Finish | Creator (`review.you_do`) | Music (`sound.music`; YouTube: `sound.music_youtube` only), safe zone check, export to `export/` |
| 8 | Package | Agent | Cover (options as rendered images, the creator picks), titles, description, chapters, subtitle files and a social post draft: `youtube-script` steps 4-5. Then put the export, cover, caption and subtitles together in `export/` |
| 8b | Upload | Creator, agent helps | `youtube-script` → "Upload checklist". The creator publishes |
| 9 | Long-form → Reels (promo, after the long video is out) | Agent | `reels-from-youtube`. Each Reel goes back through 7 and 8 |

Record the stage reached and the editor project name in `NOTES.md` after every stage.

## Shooting guide

The rules behind stage 1b's setup picture. Values come from `my-setup.yaml` → `shoot` and `look`.

- Light the face at the shoot, where `shoot.key_light` says; the room a little darker. Never relight in post unless
  `shoot.relight_in_post` says so (a person-mask relight looks bad after social-media compression).
- Face at `shoot.face_height_raw` on the raw take, so zoom only crops in.
- Long-form 16:9 takes: film a little wider, so the edit can put the eye line at `look.eye_line_16x9`. Leave room
  under the chin for captions.
- Vertical: `look.face_position_9x16`.
- Read from a teleprompter if `shoot.teleprompter`. One take per line where possible: every doubled line becomes a
  manual cut later.

## Intake (every camera)

- Create `<projects>/<date>_<slug>/` with `source/`, `work/`, `export/` and a `NOTES.md` whose first line is the
  project key.
- Copy (never move) the clips into `source/` and, for Instagram Edits, into `<editor_media>/<project>/` (Edits
  plays media by path from there; never reuse a folder for another project or version). Check every copy with
  `shasum -a 256`.
- If the creator already put a clip in an Edits project from somewhere else, `replaceElementMedia` it to the
  `<editor_media>` copy and check `sourceInPoint` is unchanged.
- Only then move the original to `folders.originals`, if set.
- Make or reuse the episode folder; the overview callout at the top of `2-YouTube-script` (or `3-Reels-script` for a
  standalone short) links the video project.

## Checks

Check only at CP1 and CP2 (plus each preprocess check). Between them, trust each tool's result and keep element
snapshots before bulk changes. At a checkpoint, look at the real thing (frames from the timeline, the saved file).
End each checkpoint with a short note: what was checked, and what wasn't watched or listened to.

### Review cadence

The creator reviews at the checkpoints in `review.checkpoints`. While that includes CP1, log what they changed at CP1
(or "nothing") and why it was missed, in `NOTES.md`. After `review.propose_cp2_only_after` episodes in a row with
no change at CP1, propose reviewing at CP2 only; don't switch on your own. A change at CP1 resets the count, and its
cause goes into the `rough-cut` skill.

### Versions

- Project names, one pattern, `<format> · <stage> · <key>` (key = `MMDD topic`):

  | Stage | Name | Made by |
  |---|---|---|
  | raw | `YT · raw · 1209 Mic Review` | `camera-preprocess` |
  | cut (working copy) | `YT · cut · <key>` | `camera-preprocess` |
  | after cut | `YT · cut · <key> (after cut)` | `rough-cut` Checkpoint 1 |
  | fine cut | `YT · cut · <key> (fine cut)` | `fine-cut` Checkpoint 2 |
  | final | `YT · final · <key>` | renamed after the creator exports; `reels-from-youtube` starts from it |
  | Reel | `R<n> · <hook title> · <key>` | `reels-from-youtube` |
- `duplicateProject` before a risky stage, or when the creator wants to compare. Rename the copy
  `<format> · old <reason> · <key>` and keep working under the current name.
- Never delete projects; the creator deletes old copies.
- Until the project is finished, keep asset variants the creator might reuse.

### Check, fix, check again

Every skill's check runs by itself as that skill's last step; nobody has to ask for it. On FAIL:

1. Read what failed and why, fix it, and run the same check again.
2. Stop after two rounds that still fail, or when the fix would break a rule in the skill (for example the pace
   check wants a piece above `cut.pace_max_speed`, or "nothing lost" needs a take the take rule dropped). Then tell
   the creator: which check, which rule, and the two ways it could go. Don't pick for them.
3. Write the result (PASS, fixed on round 2, or stopped) in the checkpoint note in `NOTES.md`.

### Every pass on a project starts the same way

1. Read the review notes in the episode folder (`7-Review.md`) before anything else, even when the
   creator's message doesn't mention them: creators often write notes there without saying so. List them back,
   apply them, mark each row's status.
2. Read the live editor timeline and compare it with your last snapshot (`edits-app/scripts/timeline_audit.py
   diff`): the creator's edits since your last turn are decisions, not mistakes to undo.
3. Mark a row done only after looking at that spot (frame, transcript or loudness), not because a script reported ok.

### Notes check (every checkpoint)

The video project is where work happens; the episode folder is where the creator reads the newest state. At CP1,
CP2 and before handoff, bring the episode folder up to date. Judge it; don't diff blindly.

- Text: the plan, scripts and descriptions match what was actually cut and posted.
- Captions: the latest caption export (`6-Captions.<lang>.srt`), not an earlier cut's.
- Covers and images: picked covers and new screenshots, charts or cards are in `assets/`; superseded picks move to
  `99-Versions/`.
- Board: `1-Episode-board.canvas` shows the current covers, shots and talking points.

Copy finished things only; interim files stay in the video project.

## Always

These are the defaults in `my-setup.yaml`; the file wins where the creator changed them.

- Music: `sound.music` (default: the creator picks; list candidates only if asked).
- Sound effects from `sound.sfx_library`, not the editor's built-in library unless `sound.use_editor_library`.
- Keep `cut.end_tail_seconds` after the last word.
- Captions at `look.caption_position`, checked per caption when one moves.
- `source/` is never modified.
- Duplicate the project before a risky step. Never delete projects.
- Nothing in `review.agent_never` (default: never post or upload; the creator publishes).

## Open questions

Keep them in `folders.open_questions`: questions for the creator and untested parts. Read it when starting video
work; add any question that goes unanswered. Remove a question once it is answered, and put the answer where it
belongs (`my-setup.yaml` or the owning skill).

## Updating the pipeline

When the creator says "update the edit pipeline" (or has edited the drawing):

1. Run `python3 -I <skills>/edit/scripts/read_pipeline.py "<path to the drawing>"`. It prints the boxes top to
   bottom, every arrow, and the creator's notes. It reads plain `.excalidraw` files and the Obsidian Excalidraw
   plugin's `.excalidraw.md` format, compressed or not (`scripts/excalidraw_md.py`).
2. Compare it with the Stages table and the Open questions. List each difference in a line: added, removed, moved,
   or reworded stage, a new branch, a new note.
3. Ask about anything ambiguous, then update this skill and the owning skill. Keep this skill a router.
4. Don't redraw the creator's file. If the drawing and a skill disagree after the update, say which boxes are out of
   date and let the creator adjust them.

Editing an Obsidian drawing as JSON: load and save it with `scripts/excalidraw_md.py` (`load`, `save_md`), and close
the drawing in Obsidian first, or the plugin writes its open copy back over yours. Labels come from the
`## Text Elements` section, which `save_md` rebuilds from `rawText`, so set `text`, `originalText` and `rawText`
together and raise `version`. The plugin only reads text ids of exactly 8 characters; `save_md` fixes any other id.
Never rewrite `rawText` on the creator's free-text comments. The title and legend texts carry
`customData.role: "legend"`; a translated copy in a frame carries `customData.role: "zh"` (or another language
code) and is skipped by `read_pipeline.py`.

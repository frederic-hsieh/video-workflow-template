---
name: explainer-build
description: Build and render the explainer scenes for an episode with a Remotion explainer kit. Turns an approved scene plan and the locked-cut transcript into a storyboard, resolves cue words to times, renders a keyframe sheet for review, then renders one clip per scene and places them on the Edits overlay track. Use when the creator asks to build, render, fix or re-time explainer scenes, or after explainer-plan is approved. Not for single floating cards or the cut itself (rough-cut).
---

# Explainer build

Optional stage: it needs an explainer kit (`my-setup.yaml` → `look.explainer_kit`), which this repo does not ship. A kit is a Remotion project
(`<explainer-kit>/`) with:

- a `README.md` (storyboard format, commands) and a `STYLE.md` (layouts, rules, review checklist);
- `scripts/build.mjs <storyboard.json>`: resolves cue words against the transcript to times and writes
  `resolved.json`, `segments.json` (clip start times) and `sfx.json` (sound cues);
- `scripts/render.mjs <resolved.json> <out> stills|video`: renders a keyframe `sheet.png` or one clip per scene;
- `scripts/web-shot.mjs`: captures a web page and measures the boxes of phrases to highlight.

No kit: skip `explainer-plan` and `explainer-build` and use cards (`fine-cut` step 3). Building a kit is its own
project; the commands above are the interface it has to meet. Read
the kit's `README.md` and `STYLE.md` before starting, and run commands from the kit folder. Work files go in
`<project>/work/explainer/`; nothing in `source/` changes.

## Preconditions

- An approved scene plan (`# Explainer plan` in the episode's `5-Plan`, from `explainer-plan`).
- **Picture lock, including pacing.** The pace pass (`rough-cut` step 8) must be done first. Scene times come from
  the transcript of the locked timeline. If the cut changes later, re-run `transcribeClip`, then `build.mjs`, and
  re-render. Never shift clips by hand. When the creator has already trimmed the A-roll under placed scenes, map
  times through source time, rebuild any camera-bubble A-roll from the current pieces, keep their deletions and
  trims, and swap the clips.
- **No gaps:** back-to-back scenes touch, with no A-roll frame between them. The camera bubble is optional: use it
  where the creator's face helps, none where the animation carries itself.
- The locked cut exported without captions, hard-linked (`ln`, same volume, no copy) into the kit's
  `public/aroll/<project>.mp4` (for the camera bubble).

## Steps

1. **Material.** Screenshots via `web-shot.mjs` with the phrases to highlight; blur faces in agency photos. Logos and
   photos go into `public/<kind>/<project>/`.
2. **Storyboard.** Write `<project>/work/explainer/storyboard.json` from the plan. Defaults (theme, fps, camera
   bubble) come from the kit, colours and fonts from `look`; set `fps` only if the Edits canvas differs. Copy cue words exactly from the transcript.
3. **Resolve.** `node scripts/build.mjs <storyboard.json>`. Fix every listed problem (missing cue, overlap, same
   layout twice in a row) before rendering. A missing cue should print the next words actually said.
4. **Keyframes, round 1.** `node scripts/render.mjs <resolved.json> <project>/work/explainer/stills-1 stills`. Look
   at `sheet.png` yourself and go through the kit's review checklist for every frame. Fix, then render round 2 into
   a new folder. Keep each round for comparison.
5. **Show the creator** the sheet. Ask only about choices; fix plain defects yourself.
6. **Clips.** `node scripts/render.mjs <resolved.json> <project>/work/explainer/clips video`. Check each file with
   `ffprobe` (size matches the Edits canvas, fps, duration = end - start) and look at a frame strip of one scene
   mid-motion.
7. **Edits.** Following the `edits-app` skill, duplicate the project, then add each clip from `segments.json` on one
   overlay track at its `start`, above the A-roll and below the captions. Check 2-3 frames against the A-roll: the
   camera bubble must move in sync with the voice.
8. **Sound.** Add each cue in `sfx.json` as a sound effect at its `t`, `sound.sfx_level_db` (whooshes `sound.whoosh_level_db`; no pop per item), from
   `sound.sfx_library`. Drop a cue that lands on a word the creator stresses. To preview without Edits, mux
   the cues onto a clip with ffmpeg (`adelay` + `amix`) and send it.
9. **Record** in `<project>/NOTES.md`: storyboard path, render round, clip list, what was checked and what wasn't.
   Clean up `public/aroll/` and `public/<kind>/<project>/` once the creator exports.

## Known traps

- Remotion does not serve symlinks. Use hard links or copies under `public/`.
- A cue at the very start of a scene can land before the scene: clamp it to 0.
- Highlight boxes come from the screenshot that was measured. Re-shooting the page means re-measuring.
- Scenes render silent; the A-roll audio carries the voice.
- New layouts or colours are kit changes. Update the kit's README and STYLE.md and re-render its demo sheet first.

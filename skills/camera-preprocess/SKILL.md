---
name: camera-preprocess
description: Preprocess footage from any camera, phone or screen recorder listed in my-setup.yaml into a ready-to-cut editor project - probe the clip, convert log or HDR when needed, set the canvas, colour and export to match, check the sound, stabilise only shots that sway, then run the preprocess check; the cut itself is rough-cut. Use when the creator hands over footage, says "preprocess", or the edit pipeline's footage decision lands on a camera whose branch is camera-preprocess. A camera with its own <name>-preprocess skill uses that instead.
---

# Preprocess footage (any camera)

The generic camera branch. It ends with the footage on a timeline; the cut is `rough-cut`. Drive Edits with
`edits-app`. Folders and intake are in the `edit` skill.

Start by reading `my-setup.yaml` (`cameras`, `formats`, `editor`). Match the clip to a camera by its `files`
pattern. A new camera that isn't listed: probe it, ask the creator its name and how it was mounted, and add an
entry to `cameras` (the `onboarding` skill → "Grow it over time"). When a camera keeps needing its own steps, offer
to make `<name>-preprocess` from `templates/camera-skill/SKILL.md` and set its `branch`.

## Steps

1. **Connect.** If the editor's MCP registration fails (stale token), use
   `<skills>/edits-app/scripts/edits_mcp.py` directly; delete `~/.config/edits/session` if Edits restarted.
   `duplicateProject` and `renameProject` only exist on the home screen: `closeProject` first.
2. **Probe.** `ffprobe -show_entries stream=width,height,r_frame_rate,color_transfer,color_primaries,pix_fmt`, plus
   `probeMedia` for audio. Read any sidecar metadata (for example a Sony `M01.XML`: `CaptureGammaEquation` says
   `rec709`, `s-log3`, or `rec2100-hlg`). Compare with the camera's entry in `my-setup.yaml`. If they differ, set
   the editor to match the clip, not the file, and update the entry with the date. If the picture profile is
   unclear and there's no sidecar, ask; don't guess from how flat a frame looks.
3. **Intake:** the `edit` skill → "Intake". Original name: `<date> <Title> (<camera file stem>).<ext>`.
4. **Colour, by profile:**

   | Profile | What to do |
   |---|---|
   | SDR Rec.709 | Import as is, SDR project. The grade comes later (`fine-cut` step 1). |
   | Log (S-Log3, D-Log, V-Log, ...) | Convert to Rec.709 *before* import if the editor has no LUT input: `ffmpeg -i in.MP4 -vf lut3d=<camera lut>.cube -c:v hevc_videotoolbox -b:v 80M -tag:v hvc1 -c:a copy work/<clip>-709.mov`, then import that file. Use the camera's `lut` from `my-setup.yaml`. Compare 4 frames before and after. If the editor gained a LUT import, try that first and note it. |
   | HDR (HLG, Dolby Vision) | An HDR project if the creator wants HDR on that platform, or tone-map to SDR (`zscale` + `tonemap`) before import. Ask once, then record the answer in the camera's entry. |

   Exposure and light are fixed at the shoot (`shoot.relight_in_post` is false by default): whole-frame grade only,
   no face mask.
5. **Stabilise only if it sways** (handheld, walking). On a tripod or gimbal, skip. Edits has no stabiliser:
   stabilise with ffmpeg (`vidstabdetect` + `vidstabtransform`) into `work/`, then import the stabilised file.
6. **Settings**, from the format in `my-setup.yaml` (`formats`) and the probe:

   | Where | Setting | Edits call |
   |---|---|---|
   | Canvas | the format's aspect and `formats[].fps` (30 covers 29.97 clips); a faster clip (60) is conformed down, never the canvas set above the clip's rate | `setCanvas {"aspect":"16:9","frameRate":30}` |
   | Project colour | SDR unless the creator chose HDR | `setProjectDynamicRange {"range":"SDR"}` |
   | Export | the format's export setting, same aspect and frame rate | `setExportSettings {"resolutionType":"4K","aspectRatio":"sixteenByNine","quality":"High","dynamicRange":"SDR","frameRate":30}` |
   | Sound | Noise reduction off with an external mic. On-camera audio with audible hiss: 30-50 by ear | `setSound {"id":<clip>,"reduceNoise":<n>}` |

   Edits creates new projects as 9:16 / 60 fps / HDR; that is wrong for most camera footage, so always set it from
   the probe. 60 fps from 29.97 only repeats frames; HDR from SDR looks washed out. In the app's quality menu "HD"
   means 720p and "FHD" 1080p; the tool's `HD` is 1080p.
7. **Preprocess check** (below).
8. **Version and hand on.** Save, `closeProject`, rename it "<format> · raw · <MMDD topic>", `duplicateProject` as
   "<format> · cut · <MMDD topic>", open the copy and continue with `rough-cut`.

## Screen recordings

When `editor.screen_recorder` is set and the footage is a screen recording: a recorder that keeps cursor and click
data (Screen Studio, for example) must do everything that depends on that data before export (zooms, cursor
smoothing, typing speed-up, camera layout), and the rough cut happens in its own editor (`rough-cut` → "Screen
recordings"). Drive it through its own automation if it has one (Screen Studio 4.2+ ships an MCP server with
transcript, cut, zoom and export tools), else by computer use; look before changing anything. A recorder without
click data is just footage: treat it like a camera and cut in the editor.

1. Intake; keep the recorder's project file in `source/`.
2. In the recorder: trim the dead start and end; one zoom per real action, none on idle clicks, a manual zoom where
   text must be read; speed up typing and loading (speed, not cuts, for screen action); the camera layout from
   `look.tutorial_layout`, the same throughout.
3. Preprocess check (below) on the recorder's preview, then the rough cut there and its Checkpoint 1.
4. Export at the format's aspect and frame rate to `source/`. For vertical, make a separate 9:16 export (the
   recorder re-aims its zooms) rather than cropping in the editor.
5. Import into the editor; settings as in step 6; continue with `fine-cut`.

**Before the recorder's export: clipped words and split scenes.** Pause tightening and retake cuts in the recorder
can clip the first or last syllable of a word and leave split scenes (a 0.25 s slice, a dialog flashing for 0.3 s).
- At every slice edge, check the mic level 30-60 ms on both sides: speech there means a cut word. Transcribe the
  export around each suspect join (5 s) and compare with the recording's transcript.
- Compare the picture 0.07 s either side of every join. A short slice (under about 2 s) with a jump on both sides
  is a split scene: fill the gap (extend the slice) rather than cut tighter.
- Find a missing word by transcribing small pieces of the mic track (0.5-1 s), not from word timestamps of a
  general speech model (they can be 0.5 s off).
- Fix by extending slice edges in the recorder; leave it a little long and trim in the editor.

## Grade starting point

Each camera's approved grade is its `grade` field in `my-setup.yaml`, empty until the creator approves one in
`fine-cut` step 1. Start from it next time and adjust from the probe's luma (`signalstats` YAVG on 4 frames), not
from scratch.

## Preprocess check

Run right after setup, before handing on to `rough-cut`. These settings must be consistent for the whole video, so
they are fixed here. On FAIL: fix and check again (the `edit` skill → "Check, fix, check again").

| Check | Pass when |
| --- | --- |
| Settings | canvas, fps, SDR/HDR and export read back as set (`getCanvas`, `projectDynamicRange`) |
| Sound | the mic track is the one in use, no dropouts, level steady across clips (`ffmpeg -af ebur128` per clip: integrated loudness within about 2 LU) |
| Brightness and colour | `frameSheet` at the start, middle and end of every clip: same exposure and white balance throughout |
| Stable | no sway or drift; framing roughly the same across clips |
| Profile | a LUT or tone map matches the clip's profile; skin looks natural, not flat or orange |
| That camera's issues | everything in the camera's `known_issues` (focus hunting, lens switching, gimbal drift, unreadable screen text ...) |

## Lessons

- Footage that looked flat was Rec.709 about a stop dark; a log LUT would have been wrong. Read the metadata first.
- Anything rendered outside the editor from the A-roll (a camera bubble, a cover) looked different until it was
  matched to the editor's grade. Match the grade before rendering A-roll elsewhere.

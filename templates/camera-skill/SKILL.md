---
name: example-cam-preprocess
description: TEMPLATE - preprocess footage from <camera model> into a ready-to-cut editor project. Copy this folder to skills/<name>-preprocess/, replace every <...> and the example values, and set the camera's branch in my-setup.yaml to <name>-preprocess. Use when the creator hands over <camera> clips (<file pattern>). Not for other cameras (camera-preprocess).
---

# Preprocess <camera model> footage

Make a camera-specific skill only when the generic `camera-preprocess` keeps needing the same extra steps for this
camera (a LUT it always needs, a sidecar to copy, a known fault to check). Everything else stays in
`camera-preprocess`; link to it instead of copying its rules. The camera's values live in its `cameras` entry in
`my-setup.yaml`.

The example values below are for a fictional "Example Cam X1". Replace them.

## The camera

| Property | Value | Check with |
|---|---|---|
| Files | `XC_<NNNN>.MP4` plus `XC_<NNNN>.XML` sidecar | |
| Video | 3840x2160, 29.97 fps, HEVC 10-bit | `ffprobe` |
| Colour | log (`X-Log`); LUT `XLog-to-709.cube` | sidecar, then 4 frames |
| Audio | external mic, 48 kHz | `probeMedia` |
| Mount | tripod | |

Probe every new clip anyway and update this table (and `my-setup.yaml`) with the date when something changes.

## Steps

Follow `camera-preprocess` steps 1-8, with these changes:

- **Step 3 (intake):** also copy the `.XML` sidecar into `source/` next to the clip.
- **Step 4 (colour):** always bake the LUT before import; log it in `NOTES.md`.
- <add only what is different for this camera>

## Preprocess check

The checks in `camera-preprocess`, plus:

| Check | Pass when |
| --- | --- |
| <camera fault> | <what a good frame looks like, e.g. "eyes sharp on every frameSheet"> |

## Lessons

<dated lines, added when the creator corrects a result from this camera>

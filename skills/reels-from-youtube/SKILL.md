---
name: reels-from-youtube
description: Turn the creator's finished YouTube video into Instagram Reels on the Edits timeline - pick the parts, cut each Reel from a duplicate of the YouTube project, reframe to 9:16, move cards above the head, add the hook and outro, re-time captions, then make the cover and the posting caption. Use when the creator asks to split a video into Reels, make R1/R2..., a Reel cover or an Instagram caption, or after the YouTube video is out. Not for a standalone Reel shot for Instagram (that goes through rough-cut and fine-cut) or the YouTube cut itself.
---

# Reels from YouTube

One YouTube video is the source of its Reels; they promote it after it is out. Input: the finished YouTube Edits
project (`YT · final · <key>`) and its locked transcript. Output: one Edits project per Reel, each with a cover and
a posting caption, handed to the creator to finish (music, Safe Zone Check, export). Drive Edits with the
`edits-app` skill. Log decisions in the YouTube project's `NOTES.md`.

**Setup:** read `my-setup.yaml` first (the `edit` skill → "Setup file first"); the values in `backticks` below like `cut.pause_keep_short` are its fields. When the creator corrects a result, record it there or in this skill with the date (`onboarding` → "Grow it over time").

Scripts in `scripts/` talk to Edits through `ed.py` (which loads `edits-app/scripts/edits_mcp.py`, so install both
skills side by side). Specs and snapshots go in `<project>/work/reels/`; run the scripts from there.

## Steps

1. **Pick the parts.** From the transcript, propose Reels in `3-Reels-script` (`## R1 <hook title>`, `## R2` ...),
   each with its source times and the lines used, so the creator sees which parts are taken. A Reel is one idea
   that stands alone: open on a hook line, end on a line that lands. Length is free; most run 45-150 s. The creator
   approves the list.
2. **Cut each Reel.** `scripts/cutreel.py <spec.json>` duplicates the YouTube project, renames it
   `R<n> · <hook title> · <key>`, and keeps the source ranges, in story order if `order` is given. Cuts land on
   `quietPoint`. It writes `<tag>-map.json` (source → new times) for the next steps.
   - `reorderClip` leaves overlays behind: after a reorder, `scripts/rebuild_ov.py <tag> <files.json>` re-adds cards
     and sounds from the source snapshot and the map.
   - Splitting one long Reel into parts: split on clip edges, nothing crossing the split; duplicate the project per
     part. `scripts/endcut.py head|tail T` keeps one side.
3. **Reframe to 9:16.** Face position from `look.face_position_9x16` (ask if it says "ask per Reel"). `scripts/frame.py` reframes the A-roll and
   prints the ranges with content on top. No text above `look.safe_top_9x16` (default y 250 of 1920): the phone's notch and
   Instagram's top bar cover it.
4. **Cards above the head.** The YouTube cards become Reels cards: card from y 250 to at most y 760, footage moved
   down 360 px with the top edge extended (`scripts/layout_island.py` for explainer scenes rendered with an extended
   top). Full-width dark cards for list scenes; side overlays don't work as top cards.
5. **Hook and outro.** First 2-3 s full frame with the hook title, then the first card. Outro card at the end
   pointing to the full video on YouTube.
6. **Captions.** Re-time them from the map: `scripts/reelcap.py <spec.json> --add` writes the caption style (bottom
   y 0.75, top ranges moved up). `scripts/dumpcaps.py` lists a project's captions.
7. **Speed change after the edit.** Edits' ripple doesn't rescale what sits on top of a sped-up clip; retime
   animations, sounds and captions with a script (`edits-app` → "Speed change after the edit").
8. **Cover.** A frame of the creator plus a short headline and `look.logo`, in the brand fonts and colours. Keep text inside Instagram's 3:4
   grid crop (y 240-1680 of 1920). Show options as rendered images; the creator picks. Save as
   `reel-r<n>-cover.png` in the episode's `assets/`.
9. **Posting caption.** Plain and short, numbered "1." "2.", linking `creator.site`, with a CTA from `voice.ctas`. Open with a question, then answer
   it briefly in a few points from what the creator says, mostly in new words; a few of their lines may be reused,
   never quoted line after line. End by pointing to the full video on YouTube. Save as `## Instagram R<n>` in the
   episode's `4-Descriptions`.

## Check: each Reel delivered?

| Task | Delivered when |
| --- | --- |
| Story | every line in the Reel's `3-Reels-script` section is said once, in order; first line is the hook |
| Sync | about 5 caption lines spread over the Reel match the words (reorders break sync) |
| Layout | no text above `look.safe_top_9x16`; cards above the head; nothing under the right-side buttons or the bottom bar |
| Edges | `frameSheet` at every cut and card edge; `edits-app/scripts/shortclips.py` finds no flash frames |
| Cover and caption | cover in `assets/`, `## Instagram R<n>` in `4-Descriptions` |

Runs by itself at the end; on FAIL follow the `edit` skill → "Check, fix, check again". Then tell the creator the
project names. After their export, put the video, cover and caption together in `export/` (the `edit` skill →
stage 8).

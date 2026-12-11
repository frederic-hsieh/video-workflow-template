---
name: edits-app
description: Drive Instagram's Edits app on the Mac through its built-in MCP automation server (metapilot-native). Cut, caption, add sound effects and overlays, change speed, and check frames directly on the Edits timeline, keep versions with duplicateProject, and avoid the tools known to misbehave. Use when the creator asks to put a video in Edits, edit or fix something inside an Edits project, or when rough-cut, fine-cut or reels-from-youtube reach their Edits steps.
---

# Drive Instagram Edits

The edit happens on the Edits timeline itself (see `rough-cut` and `fine-cut`). This skill is how to drive it.
It applies when `my-setup.yaml` → `editor.name` is Instagram Edits; for another editor, rewrite this skill for that
editor's automation (the `onboarding` skill offers it). New quirks you find go into "Known misbehaviour" with the date.

## Connect

- Turn it on in Edits for Mac: **Settings → Automation → Enable Automation Server**. Server:
  `http://127.0.0.1:19501/mcp`. Save the bearer token Edits shows in `~/.config/edits/token` (`chmod 600`).
- Register it in your agent as an MCP server named `metapilot-native` (Claude Code:
  `claude mcp add --transport http metapilot-native http://127.0.0.1:19501/mcp --header "Authorization: Bearer <token>"`).
  Check with `claude mcp get metapilot-native`.
- On HTTP 403 the token was regenerated: compare it with the one shown in Edits, then re-add the server and update
  the token file.
- `scripts/edits_mcp.py` (`tools`, `schema <name>`, `call <name> '<json>'`) works without the registration. It
  caches the session in `~/.config/edits/session`; delete that file after Edits restarts.
- The tool list follows the screen: about 30 tools on home, about 270 in the editor. Open a project to get editor
  tools. `duplicateProject` and `renameProject` only exist on the home screen: `closeProject` first.
- Edits is sandboxed and plays media **by path** (no copy). Put media in `<editor_media>/<project>/` (`my-setup.yaml` → `folders.editor_media`) inside its
  container (`~/Library/Containers/com.burbn.basel.mac/Data/Documents/...`), one folder per project or version.
  Overwriting a folder breaks every project that uses it: black clips, wrong takes.

## The tools that do the work

| Job | Tools | Notes |
| --- | --- | --- |
| Words and times | `transcribeClip {id, language:"<language.transcribe_code>", mergeSplitWords:true}` | Per-word timeline times plus phrase `lines` and a `transcriptId`. Refuses voiceover clips. |
| Find cut points | `findPauses`, `quietPoint {seconds, window}` | Land cuts in the quietest 10 ms, never in a word. |
| Cut | `splitAt {id, times}`, `selectById`, `delete` | One undo step for many splits. Turn ripple on for deletions, then restore the ripple tiers the creator had before (read `rippleState` first). |
| Ripple | `rippleState`, `setRippleTiers {tier1, tier2}` | tier2 shifts overlays, captions and audio with a main-track deletion. It does **not** rescale anything inside a clip whose speed changes. |
| Captions | `addText {text, atSeconds, duration}`, then `setTextFont`, `setTextStyle`, `setTextPosition`, `setEmphasis`, `setTextAnimation` | Style in `scripts/style.json`. Units: `style.json` `fontSize` is 3x the Text panel size (54 = 18 pt; the setup and skills use panel pt). Positions in the skills are normalised y, 0 top to 1 bottom; `style.json` `textPosition` is px from the centre of a 1920-tall canvas ([0, 480] = y 0.75). 18 pt suits 9:16; 16:9 needs bigger (`fine-cut` step 4). |
| Overlays | `addOverlay {path, startSeconds, x, y, scale}`, `moveToLayer {id, toLayer}` | `toLayer` is the index in `tracks`. Images default to 3 s. |
| Framing and speed | `setTransforms`, `detectSubjects`, `setSpeed` | |
| Sound | `addMedia {path, audioKind: "soundEffect"}`, `setSound`, `setDucking`, `setFade` | Sound effects from `sound.sfx_library` at `sound.sfx_level_db` (whooshes `sound.whoosh_level_db`). Not Edits' library (`searchSoundEffects` + `addSoundEffect`) unless the creator asks. |
| Check | `frameSheet {times, columns, cellWidth}`, `elements {limit:1000}`, `getElement`, `clips` | `frameSheet` returns a PNG path; read it. |
| Versions | `duplicateProject`, `renameProject` | Media is shared, so a copy costs nothing. Never `deleteProject`. |
| Untested | `addStickerFromCutout`, `transcriptJumpCut`, `autoReframe` | Try on a duplicate first. |

## Known misbehaviour (work around, don't retry)

- **Trimming text** (`trimClip` or `trim` on a text element) stretches it to hundreds of seconds. Delete the line
  and re-add it.
- **Auto-captions** (`generateCaptions`) transcribe trimmed handles as repeats, vary run to run, and can be dropped
  after close + reopen. Use `addText` lines instead; they survive save + close + reopen.
- **Lanes:** `addText` spreads lines over several lanes. `moveToLayer` keeps them on one lane only with a gap of at
  least 2 frames between neighbours. Moving into a used lane displaces elements.
- **Speed change after the edit:** the overlays stay at their old times, and an overlay spanning several clips gets
  its end clamped short. Write a small script that speeds the clips, maps every time through the speed change,
  moves the animations and sounds, re-adds the captions, then re-extends animation ends to their cut.
- **Remotion (or any) fade-in from black** shows as a dark flash at the cut. Start animations on their own
  background.
- **`check_cuts.py --fix`** treats a dark overlay over a cut as black frames and trims real words. Run it without
  `--fix`, confirm on a `frameSheet`, then fix by hand.
- **`addMusicTrack`** reports ok for catalog tracks but adds nothing. The creator adds music.
- **`getElement`** keeps reporting `textPosition [0,0]` after `setTextPosition`; check the position on a frame.
- **Saved caption styles** (Text > Style > Save) can't be applied through the MCP: `listCaptionStyles` "saved" stays
  empty and `addText {style}` / `setCaptionStyle` reject the name. Apply one with computer use: select the text
  (`selectById`), left rail **Text** > **Saved** (bookmark icon) > the style name. Applies to the selection only, so
  batch-select captions first or repeat per caption.
- **Imports for tests:** Edits can read files under `~/Movies` (and picker/drop files); other paths fail as
  sandboxUnreachable. Keep test media in `~/Movies/edits-tests/`.
- **`setEmphasis` color ignores alpha:** `backgroundPill` with `#00000080` renders solid black. Opaque colors work.
  For a see-through box use **Background opacity** in Text > Style: with the caption's Style panel open,
  `editValueField {match:"100", index:0, text:"50"}` (5th field after size, line height, letter spacing, padding;
  check `valueFields` first). `getElement` does not report it; check on a frame. Valid styles: none, outline,
  invertedOutline, backgroundPill, invertedBackgroundPill (one at a time).
- **Shapes render as full-canvas PNGs:** keyframe x/y on an `addShape` element is the canvas centre, not the
  shape's. See "Recipes" for how to animate one.
- **State reads** can lag one call after `undo`.
- **Big selections hang Edits:** hundreds of `selectById {addToSelection:true}` calls pinned it at 100% CPU for 10+
  minutes. Work per element (select one, act, next), or test a one-step selection (`selectAll`, a time range on
  the caption track) on a duplicate first.
- **`addOverlay` makes a new track per item:** `moveToLayer` each onto one track afterwards. `addText` also lands
  on varying tracks; find the caption lane from the first caption's `trackId`, not by track type ("overlay").
- **`setSpeed` on main clips does not move overlays or captions:** clear them, change the speeds, then re-place
  everything from a fresh word map.
- **`setSound` ignores the whole call when a field has the wrong type:** `reduceNoise`/`enhanceVoice` are numbers
  (strength, as on the Sound panel; 0 = off), not true/false; with booleans the level silently stays at 0 dB while
  the call returns ok. Send only
  `{id, volumeDb}` when that is all you change, and read `getSound` back.
- **Sounds don't always follow the creator's trims:** after the creator trims or ripples main clips, sound elements
  placed by a script can stay at their old times. Re-check each sound's beat and re-cue (delete and re-add).
- **Cuts inside a screen recording** can jump the zoom or scroll (the content moved in the removed seconds): check a
  frame 0.1 s either side of each join and tell the creator which ones jump.
- **Deleting a main-track piece with tier1 ripple** also shifts overlays anchored to later main clips (most
  captions, clips, sounds), even with tier2 off, and deletes a caption that overlaps the deleted range by even
  1 frame. After such a delete, read `elements` again before moving anything, or later items get shifted twice.
  Compare against a snapshot afterwards.

## Recipes (optional looks; skip unless the creator wants them)

**Opening title underline** (an example look: solid black title box, then accent underlines draw in under the
1-2 topic words, one after the other). Edits has no such text animation; build each line as a shape:
1. Find the word's left edge `L`, width `W` and the y `Y` just under its glyphs on a `captureFrame` at 1080 px
   (normalised 0-1).
2. `addShape {width:W, height:0.006, x:L+W/2, y:Y, color:"<look.brand_colours.accent>", cornerRadius:6, startSeconds, duration}`.
3. The shape's PNG is full canvas, so keyframe x/y is the **canvas centre**, not the bar's. To grow from the left
   end: `setTransformKeyframes` with `{time:t0, x:L+0.005*(0.5-L), y:Y+0.005*(0.5-Y), scale:0.005}` and
   `{time:t0+0.5, x:0.5, y:0.5, scale:1}` (clip-relative times). First line t0 = 0.4, the next starts 0.1 s after
   the previous one ends.
4. `setKeyframeEasing {seconds:t0, preset:2}` (ease out).
Check 3 frames (mid-draw, second line drawing, done). Shape colours render a bit lighter than the hex.

## Working rules

- **The creator edits between turns.** Read the project's current state before changing it; a change of theirs can
  look like a mistake until checked.
- **Snapshot before bulk changes:** save `elements` to `work/<project>-snapshot-<stage>.json`. Compare after the
  change by content (type, track, start, end, text), not just by id.
- **Copies:** `duplicateProject` before a risky stage. Rename superseded projects "(superseded …)".
- **Check at checkpoints, not after every call:** after the cut, after captions and animations, before handover.
  In between, trust each tool's `ok` and the element counts.
- **Restore the creator's settings** after a script changes them: ripple tiers, playhead, selection.
- **Swap media under an existing edit:** `scripts/swap_media.py <project id> <file> "<name>"`, only for media with
  the same cut. `replaceElementMedia` resets each clip's source window, which the script corrects. On some clips
  only: `replaceElementMedia {id, path}`, then compare source in/out and speed with the clip before and
  `slipClip`/`setSpeed` back if needed.
- **Cutting after captions exist:** keep the captions. Cut with tier1 ripple (later captions follow), then delete and
  re-add only the lines that touched a cut. Never wipe and re-add every caption for a few cuts.
- **Rebuild the word map right before cutting:** cut times from a word map made before the creator's latest trim
  land off by that trim. Re-map, then cut; after cutting, transcribe 3 s either side of each join.
- **Cut points need word times you can trust:** take them from `transcribeClip` on the clip. A general speech
  model's word times can be 0.6 s off, enough to clip a word.
- **Changing media or structure under an existing edit** (a swap, a re-export, a remap, a rebuild, any script that
  touches many clips): position checks are not enough. Every start, end and source-in check can pass while camera
  clips play the screen recording, a part the creator cut comes back, or one stretch plays 8 dB louder. So, with
  `scripts/timeline_audit.py`:
  1. **Start from the live timeline.** `snapshot` right before, and `diff` it against your last snapshot from the
     previous turn: anything gone that you didn't cut is the creator's edit and stays gone.
  2. **Pick clips by what they play** (`label`), never by a time window.
  3. **After the change:** `media` (every run of clips plays the file it should), `diff <snapshot> old=new` (only
     the cuts and restores you meant), and a frame from the middle of every clip you touched, looked at for what
     it shows.
  4. **Loudness:** `loudness` at each checkpoint; every flagged clip gets fixed or a reason.
  5. **Repairing a clip's media:** after `replaceElementMedia` + `slipClip`, compare the clip's source in/out with
     the same clip in the last snapshot from before the mistake, to the frame. Words that seem missing are a
     source-window question first: diff against the creator's last review snapshot before calling it their cut.
- **The live preview can differ from export** (brightness). Don't claim a preview looks right; ask the creator or
  check an exported frame.

## Scripts

- `scripts/edits_mcp.py`: minimal client.
- `scripts/style.json`: the caption look. Neutral defaults; onboarding fills it from `my-setup.yaml` → `look` (font, colours).
- `scripts/check_cuts.py`: black frames at cuts (report by default; see above). Needs Pillow.
- `scripts/shortclips.py`: flash frames (main clips under 0.2 s with a jump on both sides).
- `scripts/swap_media.py`: replace media under an existing edit.
- `scripts/timeline_audit.py`: `snapshot`, `media`, `diff`, `loudness` for the open project (see Working rules).
  Set `EDITS_MEDIA` to your `folders.editor_media` path. Needs ffmpeg.

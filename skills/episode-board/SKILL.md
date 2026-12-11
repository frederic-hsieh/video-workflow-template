---
name: episode-board
description: Research a YouTube or Reel episode topic and lay it out as an image-first Obsidian Canvas board (screenshots, crops, charts, talking-point lanes) that the creator explores and adds to before talking the episode through. Use when the creator gives a topic, tool, company or links for a video and wants sources, visuals or a story board, or asks to research a video, build or update an episode board, or collect things to show on camera. Not for writing the script itself (youtube-script, reel-script).
---

# Episode board

Turn a video topic into a visual board the creator can scan in seconds, then talk through. The board is a working
surface, not a report: **images first, one line per card**, details in a linked note, open space for the creator's
own ideas. Follow the creator's brand look (`my-setup.yaml` → `look`: colours, fonts) for any visual you make.

## What you produce

In the episode folder `<notes>/<YYYY-MM-DD> - <Topic>/` (`my-setup.yaml` → `folders.notes`) (created if new; the `edit` skill → "Folders"):

| File | Holds |
| --- | --- |
| `1-Episode-board.canvas` | The board (Obsidian Canvas JSON) |
| `1-Research.md` | Every source: link, date, 2-4 bullet summary with numbers and caveats; open questions |
| `2-YouTube-script.<lang>.md` | Create it with only the `> [!info]- Overview` callout (status, board link) if it doesn't exist yet |

Images, showcase screenshots and drawings go in the episode's `assets/`. The board spec and previews go in the video
project's `work/` (`board-spec.json`, `board-preview.png`).

Board areas, left to right, then bottom:
- **Sources:** one image per source (a crop of the part that matters, or the page) + a one-line caption with the key
  number and an `open` link.
- **Showcase:** what the creator will show or explain on camera: screenshots of social posts, articles and product
  demos (each with its source link), drawings to explain (`assets/*.excalidraw`, embedded as file nodes), the live
  test, charts, code, B-roll.
- **Your ideas:** empty, for the creator. **Sound:** empty when `sound.music` is "creator picks" (the default; never choose for them); otherwise 2-3
  candidates from `sound.music_library` (spec `music_label`).
- **Notes link** to `1-Research.md`.
- **Talking points:** one short card per beat, in order. Default beats for a tool episode: Hook, What it is, Live
  test, How it works, Hard problems, Verdict.

## Steps

1. **Scope.** Confirm the topic and the episode angle in one line. Ask only what changes the direction.
2. **Research.** Read primary sources first (official docs, announcements, repos, original reports), then strong
   analysis and counterpoints. Open each page yourself; don't summarize from search snippets. Record the date and
   any caveat (future tense, dead links, unverified figures). Aim for 5-8 sources; quality over coverage.
3. **Capture.** Collect the pages and the showcase material (social posts, articles, demos):
   ```sh
   node <skills>/episode-board/scripts/capture_pages.mjs pages.json "<episode folder>/assets"
   ```
   Needs Playwright (`npm i playwright` in the folder you run it from, or set `PLAYWRIGHT_DIR`) and Google Chrome
   (or `npx playwright install chromium` and remove `channel: "chrome"` in the script). Cookie banners are
   hidden, never accepted. Never get past a CAPTCHA or bot check: if one appears, skip the page and say which.
4. **Make it visual.** For each source, crop the meaningful region (headline, diagram, number) with
   `ffmpeg -vf crop=w:h:x:y`. Turn key numbers into a brand-style chart image and code into a code card (HTML
   rendered with Playwright at 1280x720). Check every image yourself before using it.
5. **Write the notes.** `1-Research.md` holds all the text: summaries, figures, caveats, open questions, links.
6. **Build the board** from a spec (format in the script's docstring):
   ```sh
   python3 -I <skills>/episode-board/scripts/build_board.py <project>/work/board-spec.json
   ```
   Captions: one line, bold the number or the point. No paragraphs on the board.
7. **Verify.** Render a preview and look at it; fix overlaps, unreadable crops, and long captions:
   ```sh
   read w h <<< "$(python3 -I <skills>/episode-board/scripts/preview_board.py "<vault root>" "<canvas path, vault-relative>" /tmp/board.html)"
   node <skills>/episode-board/scripts/render_preview.mjs /tmp/board.html <project>/work/board-preview.png $w $h
   ```
   When updating an existing board, show before and after previews.
8. **Hand back** the board link, the 2-3 most useful findings, and the open questions.

## After the board: talking points

Once the creator arranges the board, hand on to `youtube-script`, which writes a full script or talking points
depending on `shoot.teleprompter` (`5-Plan` and `2-YouTube-script`). Reels go in `3-Reels-script` via `reel-script`.

## Rules

- Separate source facts from your suggestions; label suggestions.
- Don't present unverified numbers as fact. Note where sources disagree.
- Keep the creator's additions on the board when rebuilding: `build_board.py` reads the current canvas first and
  carries over any node it didn't create.
- Research doesn't authorize signing up, paying, publishing, or contacting anyone.

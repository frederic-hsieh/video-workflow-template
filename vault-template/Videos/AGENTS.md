# Video episodes

How this folder is laid out, for you and for your agent. Copy `vault-template/Videos/` into your notes (an Obsidian
vault works best, plain folders work too) and set its path as `folders.notes` in `my-setup.yaml`.

**Text here, media elsewhere.** This folder holds every *text* of every episode: board, research, scripts,
descriptions, plan, and the chosen covers. Raw footage, editor projects, renders and the edit log (`NOTES.md`) live in
the video project folder (`folders.projects` in `my-setup.yaml`, one `<date>_<slug>/` per video). Notes sync well;
gigabytes of footage don't.

## One folder per episode

`<YYYY-MM-DD> - <short topic>/`, dated by the shoot (or the start of planning) and kept stable.
`YYYY-MM-DD - Topic/` is a worked example: copy its shape, then delete it.

**Use only the files that exist; no empty placeholders.** A Reel-only episode has no `2-YouTube-script`; an episode
without a board has no canvas. The agent creates each file when its stage starts.

| File | What |
|---|---|
| `1-Episode-board.canvas` | Research board (`episode-board` skill), image-first: sources, things to show on camera, talking points, a space for your own ideas |
| `1-Research.md` | Research notes and sources the board links to |
| `2-YouTube-script.<lang>.md` | Starts with a collapsed `> [!info]- Overview` callout (status, video project, editor project names, what is posted where), then the spoken script, pure text for the teleprompter |
| `3-Reels-script.<lang>.md` | All Reels in one file, `## R1 <hook title>`, `## R2 ...`, with source times and the lines used. A standalone Reel's script goes here too (and then holds the overview) |
| `4-Descriptions.<lang>.md` | `## YouTube`, `## Instagram R1`, `## Instagram R2`, `## Threads` ..., split by `---` |
| `5-Plan.<lang>.md` | Shoot and edit plan: beats, what is on screen, key lines, sources; the explainer scene plan for long-form |
| `6-Captions.<lang>.srt` | On-screen captions, also usable as YouTube subtitles |
| `7-Review.md` | Your review notes at each checkpoint, one row per note (time, what, status). The agent reads it every pass, even when you don't mention it |
| `assets/` | Screenshots, drawings, the setup picture, covers (`youtube-cover.png`, `reel-r1-cover.png` ...) |
| `99-Versions/` | Earlier drafts: `<YYYY-MM-DD>-<stem>-v<N>.<ext>`, and the agent's frozen drafts (`-agent-draft`) it learns from |

`<lang>` is the language code (`en`, `zh-TW` ...); drop it if you only ever write in one language.

Three text files, one job each: the YouTube script to think from, the Reels pulled out of it, and the descriptions.

## Descriptions

Descriptions summarise what you say, mostly in new words. A few of your lines may be reused, but never the script
line after line. Open with a question for the audience, then answer it briefly in a few points, so they watch to hear
the full answer. Keep a heading's text stable once posted.

Edit these files in place, as often as you like; the agent reads the current file before changing anything and
never keeps a copy elsewhere.

## Also in Videos/

- `Video editing pipeline.excalidraw.md`: the pipeline drawing, read by the `edit` skill. Edit it, then tell your
  agent "update the edit pipeline".
- `Open questions.md`: questions waiting for you, and things not tested yet. The agent adds and removes items.
- `Gear/`: `Gear.canvas`, your filming gear board, with photos. The agent uses it for each episode's setup picture.
- `Audio/`: `Sound effects library.md` and `Music library.md`, lists (or playable embeds) of the sounds and music
  you use. The files themselves stay in your sound and music folders (`sound.sfx_library` in `my-setup.yaml`).

Keep this folder to the episode folders plus these; a new reusable kind of material gets its own subfolder.

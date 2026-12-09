# Sound effects library

A list of the sound effects you use, sorted by job, so you and the agent pick the same sounds. The files stay in your
sound folder (`sound.sfx_library` in `my-setup.yaml`); this note only lists them. In Obsidian, `![[file.mp3]]`
embeds a player when the file is inside the vault.

Loudness-match the files once (for example `ffmpeg -af loudnorm`), then one level fits all
(`sound.sfx_level_db`, default -16 dB; whooshes -22 dB).

| Job | File | Where it goes |
|---|---|---|
| Transition | `<file>` | on a scene change, not under a word |
| Reveal | `<file>` | when a number or result appears |
| Wrong / twist | `<file>` | on the turn of the story |
| On screen | `<file>` | a UI click or typing shown on screen |

Sounds you never want: list them here, and the agent won't use them.

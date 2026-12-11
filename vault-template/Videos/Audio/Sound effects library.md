# Sound effects library

A list of the sound effects you use, sorted by job, so you and the agent pick the same sounds. The files stay in your
sound folder (`sound.sfx_library` in `my-setup.yaml`); this note only lists them. In Obsidian, `![[file.mp3]]`
embeds a player when the file is inside the vault.

Loudness-match the files once to `sound.sfx_match_lufs` (default -16 LUFS), then one level fits all
(`sound.sfx_level_db`, default -16 dB; whooshes -22 dB):

```sh
ffmpeg -i in.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 out.wav
```

(One pass is fine for short effects; use two-pass `loudnorm` for anything longer than a few seconds.)

| Job | File | Where it goes |
|---|---|---|
| Transition | `<file>` | on a scene change, not under a word |
| Reveal | `<file>` | when a number or result appears |
| Wrong / twist | `<file>` | on the turn of the story |
| On screen | `<file>` | a UI click or typing shown on screen |

Sounds you never want: list them here, and the agent won't use them.

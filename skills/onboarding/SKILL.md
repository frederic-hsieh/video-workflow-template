---
name: onboarding
description: Set up this video workflow for a new creator by interviewing them, one topic at a time, and writing the answers into my-setup.yaml, then telling them what to bring from their own computer (vault, style samples, gear, brand, sounds, footage and export folders). Also keeps the setup growing over time - when the creator corrects the agent later, the correction goes into my-setup.yaml or the owning skill with the date. Use on the first run after cloning, when the creator says "set up", "onboard me", "tailor this to me", when my-setup.yaml still has empty fields a task needs, or when the creator says something about their setup or taste that should be remembered.
---

# Onboarding

This repo is a template. Every personal choice lives in one file, `my-setup.yaml`, at the root of the clone (find
it from this skill's real path: `realpath <skills>/onboarding`, then `../../my-setup.yaml`; `<skills>` is the folder
that holds the skill links, `~/.claude/skills` in Claude Code). The other skills read
it instead of hard-coding values. This skill fills it in, first by interview, then a little more every time the
creator corrects you.

`examples/my-setup.example.yaml` is a filled-in, fictional example. Use it to show the shape of an answer, never
as the creator's values.

## 1. Interview (first run)

Read `my-setup.yaml` first. Ask only about fields that are still empty. Ask **one topic at a time**, a few short
questions per topic, and write the answers into the file before moving to the next topic. Offer the file's
defaults ("most people keep this") so the creator can just say yes. Skip a topic the creator says doesn't apply
and write `""` or `none`.

| # | Topic | Fills | Ask |
|---|---|---|---|
| 1 | You and the channel | `creator`, `language` | Channel name and topics? Which language do you speak on camera, and the captions? Any second language for titles? Your website or link in bio? (Set `transcribe_code` from the allowed list in `edits_mcp.py schema transcribeClip`; a wrong code gives a bad transcript.) |
| 2 | Tools | `editor`, `cameras`, `editor.screen_recorder` | Which cameras and phones do you film with, and how are they mounted? Mic? Do you film log or HDR? Which editor do you finish in (Instagram Edits on Mac, or another)? Does it have automation or MCP? Do you record your screen (Screen Studio, OBS, QuickTime)? |
| 3 | Where things live | `folders` | Where do you keep notes and scripts: Obsidian, plain folders, Notion? Where should video projects (raw clips, work files, exports) go? |
| 4 | What you publish | `formats` | YouTube long-form, Shorts, Reels, TikTok? Which comes first? Usual length? 16:9, 9:16, both? Frame rate? Should long videos become Reels afterwards? |
| 5 | Look | `look`, `shoot` | Where is your key light? Where should your face sit in vertical video? Caption language, font, colour and position? Caption size for vertical and for 16:9 (check one on a frame)? Do you read from a teleprompter (decides full scripts or talking points)? Brand colours, fonts and logo? Cards or animations: which tool, if any? |
| 6 | Sound | `sound` | Do you have a sound-effects folder? Who picks the music, you or the agent? For YouTube, music only from the YouTube Audio Library (the default), or another library cleared for YouTube? |
| 7 | Voice | `voice`, `language.fillers` | Your usual calls to action and sign-off? Words you never say? Filler words to cut? |
| 8 | Publishing | `publish` | Which subtitle files do you upload (spoken language, translations)? Chapters: a few, or one per step for tutorials? Want title options for YouTube's A/B test? Which social networks get a post about each video? |
| 9 | Review | `review` | How much do you want to review: after the rough cut and the fine cut, or only at the end? What do you always do yourself (music, export, posting)? |

For each camera from topic 2, add an entry under `cameras` with its `branch`: `camera-preprocess` (the generic
skill) unless the camera needs its own steps, in which case offer to make `<name>-preprocess` from
`templates/camera-skill/SKILL.md`.

After topic 5, write the caption font and the accent colour into `skills/edits-app/scripts/style.json`
(`fontFamily`, `openingTitle.underline.color`; check the font name with Edits' `listFonts`).

If the creator's editor is not Instagram Edits, say plainly that `edits-app`, `rough-cut` and `fine-cut` drive Edits,
and offer either to rewrite them for the new editor's automation or to have the agent write edit lists the creator
applies by hand.

## 2. What to bring from your local end

End the interview by asking the creator to point you at these, and record each path in the field named:

- **Notes vault** path and one existing video folder, if they have one (`folders.notes`; copy
  `vault-template/Videos/` in if not).
- **Style samples:** 2-4 past scripts, transcripts or links to videos they like (`voice.style_samples`). Paste the
  scripts into `skills/reel-script/references/examples.md`.
- **Gear list or photos** for the setup picture before each shoot (`shoot.gear_list`).
- **Brand:** colours (hex), fonts, logo file (`look.brand_colours`, `look.fonts`, `look.logo`).
- **Music and sound-effect folders** (`sound.music_library`, `sound.sfx_library`).
- **Footage:** where raw footage lands and where exports go (`folders.footage_inbox`, `folders.exports`).
- **Editor projects:** where the editor keeps its projects (`folders.editor_projects`) (for Instagram Edits, check that its automation server is
  on and the token is saved, `edits-app` → Connect).

Then show a short summary of what is set, what is still empty, and which skills will ask about the empty parts
when they need them. Nothing else runs until the creator says go.

## 3. Grow it over time

The setup is never finished. Whenever the creator corrects you or states a preference during any video task
("my light is on the right", "captions at the bottom", "never use that whoosh"):

1. Decide where it belongs: a value (`my-setup.yaml`, the matching field) or a way of working (the skill that owns
   that step, in its rules or a "Lessons" line).
2. Write it there with the date, for example `key_light: "on the right"   # 2027-01-14: creator moved the light`.
3. Tell the creator in one line what you recorded and where, so they can correct it.

Don't record one-off choices for a single video (those go in that project's `NOTES.md`). If a new answer
contradicts an old one, replace the old one instead of keeping both.

Every other skill starts by reading `my-setup.yaml`. When a field it needs is empty, it asks that one question,
writes the answer here, and carries on; it does not run the whole interview again.

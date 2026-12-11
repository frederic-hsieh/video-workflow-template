# video-workflow-template

AI video editing workflow, as a template you tailor to yourself.

A set of agent skills that take a talking-head video from topic to finished upload: research board, script, shoot
plan, footage preprocessing, rough cut, fine cut, captions, sound effects, Reels cut from the long video, and the
posting texts. The agent edits on the Instagram Edits timeline through Edits' built-in automation server; you review
at two checkpoints and add the music.

This is a **template**, not someone's personal setup. Nothing about your gear, look or taste is baked in: it all
lives in one file, `my-setup.yaml`, which your agent fills in by interviewing you on the first run, and keeps adding
to as you correct it. The longer you use it, the more it knows how you work.

## How it works

```
first run ─► onboarding (interview → my-setup.yaml) ─► "what to bring from your computer"

topic ─► episode-board ─► youtube-script / reel-script ─► you shoot
                                                            │
                             which camera? (my-setup: cameras)
                                                            ▼
        camera-preprocess (or your own <camera>-preprocess) + preprocess check
                                                            ▼
  rough-cut ─► Checkpoint 1 ─► fine-cut (+ explainer-plan / explainer-build) ─► Checkpoint 2
                                                            ▼
  you: music, safe zones, export ─► package ─► reels-from-youtube (each Reel back through finish + package)

every correction you make ─► written into my-setup.yaml or the skill it belongs to, with the date
```

The full pipeline drawing is `examples/pipeline.excalidraw` (English, with a Traditional Chinese copy beside it), and
an Obsidian copy is in `vault-template/Videos/`. Open it at [excalidraw.com](https://excalidraw.com) or in Obsidian's
Excalidraw plugin, and edit it to change the pipeline: the `edit` skill reads it back ("update the edit pipeline").

| Skill | Job |
|---|---|
| `onboarding` | First run: interviews you one topic at a time, fills `my-setup.yaml`, then lists what to point it at on your computer. Later: records your corrections |
| `edit` | The router: stages, branch decisions, folders, checkpoints. Start here ("start a video about X", "what's next?") |
| `episode-board` | Research a topic into an image-first Obsidian Canvas board plus a research note |
| `youtube-script` | Shoot and edit plan, teleprompter script, and after the cut the title, description and chapters |
| `reel-script` | A spoken Reel script in your voice; learns from your edits to its drafts |
| `camera-preprocess` | Any camera, phone or screen recorder in `my-setup.yaml`: probe, convert log or HDR, set canvas, colour and export, check sound and picture |
| `rough-cut` | Transcribe, pick takes, drop false starts and fillers, tighten pauses, even the pace; ends at Checkpoint 1 |
| `fine-cut` | Grade, framing, visuals, captions, sound effects, clean-up; ends at Checkpoint 2 |
| `explainer-plan`, `explainer-build` | Optional animated explainer scenes for the 2-3 hardest topics (needs a Remotion kit you provide) |
| `reels-from-youtube` | Cut the finished long video into Reels, reframe to 9:16, cover and posting caption |
| `edits-app` | How to drive Instagram Edits through its MCP server, and its known quirks |

Every stage ends with its own check. On a failure the agent fixes and checks again, and stops to ask you after two
failed rounds.

## What's in the repo

| Path | What |
|---|---|
| `skills/` | The skills. Link them into your agent's skills folder |
| `my-setup.yaml` | **The template you fill in** (or let onboarding fill in). Every personal choice lives here |
| `examples/my-setup.example.yaml` | A filled-in example for a fictional cooking channel, to show the shape of the answers |
| `templates/camera-skill/` | Template for a camera that needs its own preprocess steps (a LUT, a sidecar, a known fault) |
| `vault-template/Videos/` | An Obsidian folder layout to copy into your notes: `AGENTS.md` explaining it, one example episode folder, `Gear/`, `Audio/`, the pipeline drawing and `Open questions.md` |
| `examples/pipeline.excalidraw` | The pipeline drawing |

## Requirements

- **An agent that reads `SKILL.md` skills**: [Claude Code](https://claude.com/claude-code), or another agent that
  supports the same skill folders.
- **An editor the agent can drive.** The skills drive **Instagram Edits for Mac** through its automation server
  (Settings → Automation → Enable Automation Server; see `skills/edits-app/SKILL.md` → Connect). Another editor
  works if it has automation; onboarding offers to rewrite the editing skills for it.
- **ffmpeg / ffprobe** and **Python 3** (Pillow for `check_cuts.py`).
- Optional: **Obsidian** for the episode board and notes (plain folders work too), **Node.js + Playwright** for
  research board captures and rendered covers or cards (with Google Chrome installed, or run
  `npx playwright install chromium` and drop `channel: "chrome"` in `capture_pages.mjs`), a **screen recorder** that keeps click data (for example Screen Studio), **Remotion** for
  explainer scenes (the kit itself is not included).

## Install

```bash
git clone https://github.com/frederic-hsieh/video-workflow-template.git
```

Link each skill into your agent's skills folder (Claude Code: `~/.claude/skills`). Linking, not copying, lets the
skills find `my-setup.yaml` in the clone:

```bash
cd video-workflow-template && for s in skills/*; do ln -s "$PWD/$s" ~/.claude/skills/; done
```

Skill names like `edit` and `onboarding` are generic: run `ls ~/.claude/skills` first, and if one already exists,
rename that folder here before linking (`ln -s` fails on a clash and the loop goes on).

If you use Obsidian, copy `vault-template/Videos/` into your vault (or point onboarding at your existing videos
folder). Then start a new agent session in the clone so it loads the skills.

## First run: set it up by talking to it

Paste this into your agent from inside the cloned folder:

```text
Set up this video workflow for me. Use the onboarding skill.
Read README.md and my-setup.yaml first, then interview me one topic at a time, only about what my-setup.yaml
doesn't answer yet: my cameras and phones, my editor, whether I record my screen, where my notes live,
what I publish (YouTube 16:9, Reels 9:16, both), my language, my caption style, my light, who picks the music,
and how much I want to review. Write each answer into my-setup.yaml as we go.
Then tell me what to point you at on my computer, and record those paths.
Then show me what is set, what is still empty, and which skills you would change for my setup
(for example a camera that needs its own preprocess skill, or a different editor). Change nothing else until I say go.
```

The interview covers, one topic at a time: you and the channel, your tools (cameras, phones, mic, editor, screen
recorder), where things live, what you publish, your look (light, face position, captions, brand), sound, your
voice (CTAs, sign-off, fillers), and how much you want to review.

### What to bring from your computer

Onboarding ends by asking you to point it at these. It records each path in `my-setup.yaml`:

- your notes vault path and an existing video folder, if you have one (`folders.notes`);
- 2-4 past scripts or videos as style samples (`voice.style_samples`; scripts go into
  `skills/reel-script/references/examples.md`);
- a gear list or photos, for the setup picture before each shoot (`shoot.gear_list`);
- brand colours, fonts and logo (`look`);
- your music and sound-effect folders (`sound.music_library`, `sound.sfx_library`);
- where raw footage lands and where exports should go (`folders.footage_inbox`, `folders.exports`);
- where your editor keeps its projects (`folders.editor_projects`).

## It builds up over time

The setup is never finished. When you correct the agent ("my light is on the right", "captions at the bottom",
"never use that whoosh"), it writes the correction, with the date, into `my-setup.yaml` or the skill that owns that
step, and tells you in one line what it recorded. One-off choices for a single video stay in that video's
`NOTES.md`. A skill that needs a value you haven't given asks that one question and saves the answer; it doesn't run
the whole interview again.

## What's not included

- The Remotion explainer kit and card templates (the skills describe what they need).
- Brand assets, music and sound-effect libraries: bring your own.
- Anything that posts or uploads: the workflow never publishes; you do.

## 中文說明

這是一套給 AI agent 用的影片剪輯工作流程（skills）模板：從題目研究、腳本、拍攝規劃，到素材前處理、粗剪、精剪、字幕、音效，再把長片切成 Reels。Agent 透過 Instagram Edits 內建的 automation server（MCP）直接在時間軸上剪，你只要在兩個檢查點看一下，最後自己配樂、輸出、上傳。

裡面沒有任何人的個人設定。你的相機、剪輯軟體、影片格式、字幕樣式、燈光、誰選配樂，全部放在 `my-setup.yaml` 這一個檔案。第一次用的時候，agent 會一題一題問你，把答案寫進去；之後你每次糾正它（例如「燈在我右邊」），它都會連日期一起記下來，越用越懂你。

1. `git clone` 這個 repo，把 `skills/` 裡的資料夾用 symlink 連到你的 agent skills 資料夾（Claude Code 是 `~/.claude/skills`）。
2. 用 Obsidian 的話，把 `vault-template/Videos/` 複製到你的 vault。裡面有 `AGENTS.md` 說明資料夾結構，也有一個範例集數資料夾。
3. 在 Edits for Mac 打開 Settings → Automation → Enable Automation Server，照 `skills/edits-app/SKILL.md` 接上。
4. 把上面「First run」那段 prompt 貼給你的 agent。它會先訪問你，最後告訴你要給它哪些本機資料：vault 路徑、過去的腳本或影片、器材清單、品牌色和字型、音樂與音效資料夾、素材和輸出資料夾、剪輯專案的位置。

需要：Claude Code（或其他會讀 SKILL.md 的 agent）、Mac 版 Instagram Edits（或其他能自動化的剪輯軟體）、ffmpeg、Python 3。Obsidian、螢幕錄影軟體、Remotion 都是選配。

## License

See [LICENSE](LICENSE).

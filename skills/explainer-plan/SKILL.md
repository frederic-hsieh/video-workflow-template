---
name: explainer-plan
description: Plan the full-screen explainer scenes (animated diagrams, charts, documents) for one of the creator's long-form YouTube episodes. Covers which beats get a scene, which layout each uses, the cue words, the real material each needs (screenshots, logos, data with sources), and where the creator stays full-frame. Use when the creator asks to plan explainers, visuals or animations for an episode, from talking points before the shoot or from the transcript after the cut. Not for one floating card or for building and rendering the scenes (use explainer-build).
---

# Explainer plan

Decide what the explainer scenes show before any code. The output is a scene table the creator can approve at a
glance. If the creator has an explainer kit (a Remotion project with layouts and a style guide), read its style
guide first, every time; `explainer-build` describes what such a kit needs. No kit (`look.explainer_kit` empty)? Plan
cards instead, or skip this skill.

Text lives in the episode folder (the `edit` skill → "Folders"), never in a copy elsewhere.

## Inputs

- **After the cut (the default):** the transcript of the picture-locked timeline
  (`<project>/work/transcript-after-cut.json`, from Edits `transcribeClip`). Cue words are picked from what the
  creator actually said, spelled exactly as transcribed. Never ask the creator to say special cue words or reword a
  line.
- **Optional rough plan before the shoot:** from the script (`2-YouTube-script`) and research, only to know which
  material to gather (screenshots, data). Cue words still come from the transcript later.

## Steps

1. **Pick 2-3 topics per episode:** the hardest or most valuable ideas to explain get explainer scenes. Everything
   else stays the creator on camera, with a floating card where a visual helps. Keep the hook, opinions, turns and
   the ending as the creator full-frame.
2. **Group sentences into scenes** of 2-8 sentences each. One scene builds up; it is not one page per sentence.
3. **Pick a layout per scene** from the kit's layout list (for example title, chapter, chart, doc, image, list,
   compare). Neighbouring scenes use different layouts, and the look varies as the kit's `STYLE.md` says (for
   example a theme change between neighbours). A long episode needs a title card and a chapter card per section.
4. **Name the episode-specific thing** in each scene: a real screenshot, a logo or product image, a topic photo
   behind it. If a scene could belong to any channel, rethink it.
5. **List the cue words**: the word where each item enters and gets the light. Prefer nouns and numbers the creator
   says.
6. **List the material and sources** each scene needs. Every on-screen number needs a source line; illustrative
   numbers are marked as illustrative. Never invent quotes. A document scene uses the real page with the exact words.
7. **Write the plan** to the episode folder as the `# Explainer plan` section of `5-Plan`:

   | # | Scene | Sentences (first words) | Layout | Cue words | Episode-specific material | Source | Camera bubble |
   |---|---|---|---|---|---|---|---|

   Under the table, list missing material (screenshots to take, data to find). If no word fits a cue, time the item
   to the nearest phrase or drop it; don't ask for a re-take.
8. **Show it, don't describe it.** When the look of a scene is a choice (layout A or B, colour X or Y), render both
   as keyframes with `explainer-build` and show the images.

Then hand over to `explainer-build`.

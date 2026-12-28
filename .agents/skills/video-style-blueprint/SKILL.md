---
name: video-style-blueprint
description: Turn reference videos into a reusable STYLE_BLUEPRINT.md (camera moves, easing, lighting, pacing, hook timing, captions, sound) so any agent can make new original videos in the same style. Run once per style, then reuse the blueprint for every video.
---
# Video style blueprint

Idea: take it from the user's message (style name + reference folder, default `references/`).

One run per style. Output: `references/STYLE_BLUEPRINT.md` (or `styles/<name>/STYLE_BLUEPRINT.md`).
Reference clips are for study only: never re-upload them and never copy their script, characters, voices or shots into our video. Story, characters and voice are always original.

## Inputs
- 2-3 reference clips in `references/` (mp4). More than 3 only slows you down.
- Optional: user's target platform (vertical 9:16 / horizontal 16:9), resolution, language.

## Steps (prove each with a real command output)
1. **Probe the clips** - `ffprobe`: duration, fps, resolution, audio loudness.
2. **Frames, not opinions** - extract a contact sheet every 0.5-1 s and keyframe strips per shot:
   `ffmpeg -i ref.mp4 -vf "fps=2,scale=320:-1,tile=6x6" -frames:v 1 sheet.jpg` and `ffmpeg -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null -` for cut timestamps.
   Read the sheets yourself (vision): shot length, camera height/angle, lens feel (wide/close), character size in frame, colour palette (take 5 hex swatches), sky/ground colours, where captions sit, on-screen text.
3. **Measure motion** - from 2-3 consecutive frames where the zoom is noticeable: is the camera pushing in or gliding? Estimate px/frame by cropping the same feature in first and last frame. Note easing (hard start vs smooth) and impact moves (shake, zoom punch, flash).
4. **Measure audio** - loudness (`ffmpeg -i ref.mp4 -af loudnorm=print_format=json -f null -` or ebur128), where the hook lands (first cut / first sound in seconds), music BPM if clear, SFX vocabulary (whoosh, riser, boom, ding, record scratch, boing), whether the music ducks under the voice.
5. **Write `STYLE_BLUEPRINT.md`** (keep it under 80 lines, numbers not adjectives):
   - `format`: aspect, fps, resolution, target duration
   - `hook`: what happens in the first 3 s (visual + sound + text)
   - `camera`: allowed moves (glide, push-in %, punch-in, shake, roll), cut rhythm (average shot length), transition types
   - `look`: palette hexes, lighting direction, shading style (flat / toon 3D), outline weight, depth of field, bloom, grade
   - `characters`: proportion (head-heights), body style, face library, animation principles used (squash, anticipation, follow-through)
   - `captions`: font weight, stroke, position, words per card, hold time
   - `sound`: loudness target, music mood/BPM, SFX list + where they land, ducking dB
   - `story`: beat formula (hook, setup, escalation, twist, callback)
   - `do-not-copy`: what stays ours (story, names, faces, voice)
6. **Show the user** the measured facts (table) and the blueprint path. Ask: keep / change?

## Using the blueprint for a new video
- Prompt: `Make a video using @references/STYLE_BLUEPRINT.md in style <name> with this script and this voiceover.`
- First cut is never final: fix in plain English ("camera punch on the word boom", "add boom SFX when he jumps"), re-render only what changed.
- After every finished video: `Update STYLE_BLUEPRINT.md with what worked and what failed above.` The blueprint becomes the style memory.

## Rules
- Numbers with dates and sources (command output or frame index). No "looks cinematic" without a measurement.
- If a clip is missing/corrupt: say so, skip it, never invent measurements.
- Honest scope: a blueprint describes style, not quality - keep expectations realistic.

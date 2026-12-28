---
name: video-3d-cartoon
description: Make a 3D-looking code-animated cartoon video (2D cartoon characters in a painted 3D world OR 3D toon geometry) with Remotion + Three.js + post-processing, lip-sync, dynamic camera, VFX and word-by-word captions. Pure code, no AI video generator. Use for 3D cartoon shorts, comedy skits, explainers and pilots.
---
# 3D cartoon video (Remotion + Three.js, pure code)

Idea: take it from the user's message (topic, duration, language, platform).

Why this works: a real 3D scene (lighting, camera, depth, outlines, shadows) + cartoon characters = it reads as animation, not a slideshow. Everything is code, so a fix re-renders only what changed.

## Engine (free, MIT)
- Base engine: `github.com/ryanmhildan/cartoon-3d-shorts` (derived from `mromidev/claude-animated-shorts`) - Remotion 4 + three 0.187 + @react-three/fiber 8 + postprocessing. Proven example: `src/videos/bridge/`.
- Look modules worth copying into any new scene: `ink.ts` (geometry/depth outlines, `NOINK` layer for sprites), `lensblur.ts` (thin-lens DOF), `grade.ts` (colour grade + tone map), `lensblur` + `BloomEffect` composer in `Bridge.tsx`.
- Headless render on CPU-only PC: system Chrome with `--gl angle` (Remotion `--browser-executable` or renderer API `chromiumOptions: { gl: "angle" }`), set `REMOTION_TMP` to a big drive (bundles copy `public/`).
- Free offline 3D assets: Kenney CC0 kits (GLB) - recolour by material name.

## Pipeline
1. **Script** (comedy first): hook in 3 s, setup, escalation x3, snap/twist, callback. Write for the voice (short punchy lines, 1 speaker per line). Save `script.json` with speakers, text, voice, delivery note.
2. **Voice**: human-like TTS first (see `video-voice-sound`). Generate per-line audio + word timings. The voice sets the pace: every cut and reaction is timed to word timestamps; visual reactions land 0-3 frames before their word.
3. **Shot plan** (`story.ts`-style constants): shots with `a/b` frames, camera keys (pos, look, fov, roll, easing), kicks (decaying flip-shake on impacts), DOF per shot, foreground props. Every hold creeps (push-in >= 0.15%/frame) - no frozen frames.
4. **World**: three.js scene built in code - sky (gradient shader), ground, buildings/props from primitives + painted Canvas2D textures + CC0 GLBs; fog = horizon colour; sun/point lights with shadows; emissives > 1.0 for bloom.
5. **Characters** (our own design - never copy another channel's cast):
   - Option A (proven, fast): Canvas2D `Pen` drawings (600x1000 design canvas, 14-expression face library, blink, walk cycle) billboarded in the 3D world as cards with contact shadows.
   - Option B (more "3D"): real geometry (spheres/capsules/boxes) with toon material (3-step gradient map) + ink-pass outlines; face = animated geometry (eyelids, pupils, brows, mouth). Animate with squash & stretch, anticipation, recoil, follow-through, walk bob/lean/stride, head turns, hand gestures. Keep faces readable at the chosen shot size.
6. **Lip-sync**: mouth-open curve per speaker from the voice audio (RMS envelope -> 0..1 per frame, or viseme timings from word boundaries). Map to jaw/mouth geometry. Blinks 0.5-2.3 s, expression change on punch words.
7. **VFX**: sprites/cards in 3D - confetti, hearts, steam, sweat, speed lines, impact stars, pop-up text cards, light beams, sparkles.
8. **Post**: ink -> lens DOF -> bloom -> tone map -> grade (MSAA 4). Pixel-sized params scale with output height / 1920.
9. **Captions**: word-by-word (1-3 short words), bold rounded font with black stroke, hard swap + 3-frame pop. Hinglish/Latin transliteration if the font has no Devanagari glyphs.
10. **Sound**: see `video-voice-sound` (music hook motif + SFX stems + mix to -14 LUFS, TP -1.5 dB).
11. **Look-check loop**: render stills at 0.4-0.5 scale on key frames, LOOK at them, fix composition/face/readability traps, repeat. Only then final render.
12. **Render**: `npx remotion render <entry> <CompId> out/video.mp4 --codec h264 --crf 16 ...`, mux with `-map 0:v:0 -map 1:a:0` -map 1:a:0 (Remotion writes a silent track), then `video-render-check`.

## Readability traps (verifier rules)
- A prop cut by the frame edge reads as a blob: keep foreground props recognisable.
- Painted signs lit by a side sun go grey - use unlit material for sign faces.
- Face details (eyes/mouth) must stay visible in the shot size you use; don't put them behind foreground.
- Big holds freeze = slideshow; add camera creep and character idle motion.
- 3D toon geometry: avoid noisy tiny parts; thick readable shapes, strong silhouette, big eyes, 2-3 colours per character + 1 accent.

## Scaling renders on GitHub Actions (free)
- Chunk the frame range (e.g. 16 chunks of ~100-250 frames) into a matrix, upload chunks as artifacts, concat in an `assemble` job. Runners lack `ffprobe`: install `ffmpeg` first. Keep workflow files BOM-free.
- Local CPU-only: chunked/resumable rendering (see `output/` logs of our v1) so a crash never loses progress.

## Proof rule
- Done = stills reviewed + final mp4 rendered + QA passed (no black/frozen spans, loudness in target) + contact sheets reviewed. Report real numbers.

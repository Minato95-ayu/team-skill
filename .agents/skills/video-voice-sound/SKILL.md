---
name: video-voice-sound
description: Human-like voice-over (free TTS: Edge-TTS / Kokoro / Chatterbox on free GPU) + word timings + original music with a hook motif + meme-style SFX stingers + final mix (-14 LUFS) for code-animated videos.
---
# Voice + sound for code-animated videos

Idea: take it from the user's message (script lines / audio folder).

## 1. Voice (free first)
| Option | Cost | Quality | How |
|---|---|---|---|
| Edge-TTS (`edge-tts` pip) | free, no key | neural, natural | `hi-IN-MadhurNeural` (male), `hi-IN-SwaraNeural` (female), `en-IN-PrabhatNeural`, `en-IN-NeerjaNeural`; also `en-US-*` for alien robots etc. |
| Kokoro (82M) | free CPU | good English, limited Hindi | `pip install kokoro` |
| Chatterbox Multilingual (Resemble AI, MIT) | free on Kaggle/Colab T4 GPU | most human-like, emotion control, Hindi supported | run notebook on free T4 (Kaggle ~30 GPU h/week, Colab free T4) |
| Piper | free CPU | fast but flat/robotic | last resort only |

- One voice per character (male/female/alien). Vary rate/pitch per line for comedy (e.g. `--rate=-10%`, `--pitch=+20Hz`).
- Edge-TTS gives **WordBoundary** events (word + offset + duration) -> save `words.json` `[{word, start, end}]` directly. No ASR needed.
- Per line: generate `line_XX.mp3`, convert to 48 kHz wav, trim silence, note start/end. Timeline: lines back to back with short gaps (0.15-0.35 s punchline pause 0.5 s).
- **Mouth curve**: for each speaking line compute RMS envelope per video frame (20 ms) -> 0..1 array -> `mouth.json` for lip-sync. Normalize per speaker.

## 2. Music (original, copyright-safe)
- Synthesize in NumPy/Python (no samples needed): drums (kick/snare/hat), bass, plucks/marimba, pads, dhol/tabla-ish hits, brass stabs.
- Structure for a ~45 s pilot: title sting (0-2 s) -> comedy groove (A) -> tension riser -> big hit at the twist -> groove (B) -> sparkle outro -> end sting.
- **Hook motif**: 4-6 note earworm repeated in intro/outro (e.g. title "Ni-ko-la!" sting). Keep music 10-12 dB under the voice; duck with sidechain or simple gain automation.
- Mix target: -14 LUFS integrated, true peak -1.5 dB (ffmpeg `loudnorm` print + measure).

## 3. SFX (memes, all original synth or CC0)
Synth recipes (numpy): vine-boom style sub drop (sine 80->35 Hz + noise tail + reverb), boing (pitch-bent decaying sine ~ "boing" + vibrato), record scratch (band-passed noise sweep down + pitch warble), sad trombone (brass-like detuned saw 3 descending notes), airhorn (stacked square harmonics 440-660 Hz), rimshot (snare + kick + hat), wrong buzzer (square 110 Hz), stadium "ding" (sine 1318 + 2637), whoosh (noise band sweep), riser (noise + rising tone 2 s), sparkle (high arpeggio), slurp (formant noise), crickets (high chirps).
Real CC0 foley: Kenney audio packs, Freesound CC0 (check licence per file).
Event table `sfx_events.json` `[{t, type, gain}]`: land SFX 0-2 frames before the visual hit; use 40-70 events per 45 s for energy (whoosh on cuts, boing on reactions, stingers on punchlines). Avoid pasting long copyrighted meme clips.

## 4. Mix
- Stems: voice.wav, music.wav, sfx.wav -> mix.wav 48 kHz stereo, exact video duration.
- ffmpeg: `-filter_complex "[0:a][1:a]amix=..."` or python add; then `loudnorm=I=-14:TP=-1.5:LRA=11` two-pass or linear gain after measuring.
- QA: `ffmpeg -i mix.wav -af ebur128=peak=true -f null -` -> show integrated LUFS + TP. Silencedetect -> no unintended silent gaps > 1 s.

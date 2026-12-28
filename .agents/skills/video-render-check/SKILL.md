---
name: video-render-check
description: Inspect code-rendered video yourself before showing the user - stills at key frames, contact sheets, black/frozen/duplicate frame scan, loudness and silence QA - then report real numbers.
---
# Video render check (self-inspection before the user sees it)

Idea: take it from the user's message (video path, key frames, expected duration).

## 1. Look at the picture (vision, not trust)
- Extract stills at key beats: `ffmpeg -ss <t> -i final.mp4 -frames:v 1 -vf scale=960:-1 still_<t>.jpg` and READ them.
- Contact sheet every ~1.5-2 s: `ffmpeg -i final.mp4 -vf "fps=1/1.5,scale=384:-1,tile=6x4" -frames:v 1 sheet.jpg` and READ it.
- Check every item: hook readable in first frame? captions correct language/spelling, not cut off, not covering faces? faces/eyes/mouth visible? characters not cropped weirdly? props not cut at frame edge? text on signs readable? colours not blown out/dark?

## 2. Automated scans (ffmpeg / python)
- **Streams:** ffprobe JSON - codec h264 High, 1920x1080, 30 fps, yuv420p, audio aac 48k stereo, duration matches, faststart.
- **Black frames:** `blackdetect=d=0.1:pix_th=0.10` -> 0 segments.
- **Freeze frames:** `freezedetect=n=0.003:d=0.6` -> list; static holds > 0.6 s are a bug in animated videos.
- **Loudness:** `ebur128=peak=true` -> integrated -14 +/- 1 LUFS, true peak <= -1.0 dBTP.
- **Silence:** `silencedetect=n=-45dB:d=1.0` -> none (except intended).
- **Frame count:** expected frames = duration * fps; verify with ffprobe `nb_frames`.
- **Duplicate / pop frames** (optional): sample luma every frame with ffmpeg signalstats; flag sudden single-frame spikes.

## 3. Fix loop (max 3 rounds)
- Map each issue to the owner file (story/camera, scene, voice, mix, captions) and fix the smallest thing; re-render only the affected frames/stills when possible.
- After fix: re-run the same checks and compare numbers.

## 4. Report
- Table: check | target | measured | pass/fail | proof command.
- Say honestly what was not checked (e.g. "watched full video in real time = no; checked 12 stills + 2 sheets").
- Save report next to the video: `qa_report.json` + `qa_sheet.jpg`.

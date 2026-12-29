# Team Skill — turn any idea into a tested project (111 roles)

A portable skill for any AI agent (low or high level). Give it an idea once. It asks 8 quick questions, researches, picks free tools first, plans, builds the smallest working version, tests it, runs QA + security, fixes up to 3 rounds, and writes a report that says what actually works (with proof), what failed, and what was not checked.

Built and maintained by **Ayush Kaushik** ([@Minato95-ayu](https://github.com/Minato95-ayu)).

## What's inside

| Path | What it is |
|---|---|
| `.agents/skills/team/SKILL.md` | The core skill: START, A. ASK, B. BUILD (+ FREE FIRST), C. SHOW, D. CHANGE |
| `.agents/skills/team/roster.md` | All 111 roles (1-101 + Free-First 102-111) and which agent plays them |
| `.agents/skills/team/TEAM_PROMPT.md` | All-in-one copy-paste prompt for any AI agent |
| `.agents/skills/code-check/SKILL.md` | Fast recheck of existing code: fast tools first, tests, then only flagged + changed code |
| `.agents/skills/ui-ux/SKILL.md` | UI design + check: style, shadcn/ui, 60-30-10 colors, contrast, motion, 3D fallback |
| `.agents/skills/deep-project/SKILL.md` | For hard or research-level projects: define, prior work, 3 approaches, riskiest test first, save learnings |
| `.agents/skills/free-compute/SKILL.md` | Picks free CPU, GPU, TPU or VPS for a task, with current limits checked on official pages |
| `.agents/skills/video-style-blueprint/SKILL.md` | Study reference clips frame by frame -> write `STYLE_BLUEPRINT.md` (camera, easing, lighting, pacing, hook timing, sound) once per style, reuse forever |
| `.agents/skills/video-3d-cartoon/SKILL.md` | Make a 3D-looking cartoon video with pure code: Remotion + Three.js world, rigged characters, lip-sync, cameras, VFX, captions |
| `.agents/skills/video-voice-sound/SKILL.md` | Human-like free voice-over (Edge-TTS / Kokoro / Chatterbox on free T4), word timings, hook-motif music, meme SFX, -14 LUFS mix |
| `.agents/skills/video-render-check/SKILL.md` | Inspect your own render before the user sees it: stills, contact sheets, black/freeze scans, loudness, real QA numbers |
| `kb.py` | Offline local knowledge search (SQLite FTS5, no API calls): `add` + `find` |
| `knowledge/` | Trusted notes (`.md` / `.txt`) — 5-10 good sources per project |
| `TEAM_GUIDE.md` | Simple guide: how the team works and how to hand it to an agent (Hinglish) |

## Quick start (any AI agent)

1. Open `.agents/skills/team/TEAM_PROMPT.md`.
2. Replace `<write your idea here>` under `## MY IDEA` with your idea.
3. Copy the whole file and send it to your AI agent, or attach the file.
4. The agent starts at Phase A (8 questions). Answer them — or write `AUTO` under your idea to let it decide the details and start building immediately.
5. At the end, read `.team/report.md` and reply: **keep / change / remove / add**.

## Quick start (skill-aware agents)

The skill lives in the neutral `.agents/skills/team/` folder.

- If your agent reads `.agents/skills/` from the project, clone this repo (or copy the folder) into your project and say: `Use the team skill: <your idea>`.
- Otherwise attach `SKILL.md` + `roster.md` and write your idea.

## How it works

- **A. ASK** — 8 questions asked all at once, once.
- **B. BUILD** — pick only the roles the project needs:
  `scout -> research -> free-first -> market -> architect -> planner -> code one task at a time -> review -> qa -> security -> fix (max 3 rounds)`
- **FREE FIRST** (after research, before architect) — roles 102-111 compare built-in > open source > free tier > paid, with license, limits, and official URL + date. Saved in `.team/choices.md`. The architect must use it.
- **C. SHOW** — `.team/report.md`: how to run it, what works (with proof), what failed, what was not checked, current status, assumptions. Then it asks: keep, change, remove, add?
- **D. CHANGE** — your feedback becomes tasks; only those are redone, and old tests run again.

## Extra skills

### `code-check` — fast recheck of existing code

Say: `code-check skill se is project ko check karo` (or: "use the code-check skill on this project").

1. Run `git status` — check only changed files; whole project only if asked.
2. Fast tools first (whichever fits the language): `ruff check .`, `npx @biomejs/biome check .`, `gitleaks dir .`, `semgrep scan --config auto`, `npm audit`, `pip-audit`.
3. Run existing tests.
4. Then read only the flagged and changed code: logic bugs, missing error handling, duplicate or unused code, slow loops and queries.
5. Report: `severity | file:line | problem | proof | fix`.
6. Fix only after you say yes. One fix, then rerun tests.
Missing tool = write "not checked". Never says "no bugs".

### `ui-ux` — design and check UI

Say: `ui-ux skill se login screen banao` (or: "use the ui-ux skill for the login screen").

1. Ask who uses it, on which device, and which mood — then pick one style.
2. Reuse shadcn/ui before writing components.
3. Colors: 60% background, 30% surface, 10% accent. Text contrast 4.5:1+.
   - Light: bg `#F8FAFC`, text `#0F172A`, button `#2563EB` with white text
   - Dark: bg `#0A0A0A`, text `#F5F5F5`, button `#DC2626` with white text
4. Motion only when it helps. Respect `prefers-reduced-motion`.
5. 3D only if the product needs it. Lazy-load it, give a 2D fallback, test on a low-end phone.
6. Check: mobile width, keyboard use, empty / loading / error states.

### `deep-project` — hard or research-level projects

Say: `deep-project skill use karo. Problem: <your problem>`.

1. Define: problem, success as a number, limits.
2. Search knowledge first: `python kb.py find <words>`
3. Prior work: papers, repos, products. Before saying "new" or "world first", list the closest 5 and the exact difference. If unsure, say "not verified".
4. Give 3 approaches. For each: why it could fail. Pick one.
5. Test the riskiest part first, in the smallest experiment.
6. Build in small steps, each with a test and a measurement.
7. Save what you learned to `knowledge/<topic>.md` with source and date.

Low cost: cheap model for search, code and tests. Strong model only for steps 1, 4, and bugs that failed twice. Send only needed lines, not whole files.

### `kb.py` — local knowledge search

Free, offline, no API calls (Python 3 + SQLite FTS5):

```
python kb.py add knowledge
python kb.py find leader election
```

- `kb.db` is local and gitignored; `add` rebuilds it from scratch, so edited or deleted notes never leave stale text behind.
- Reads only `.md` and `.txt` — convert PDFs to text first.
- **Knowledge sources:** free or self-bought books only (OpenStax, authors' free online books — check the license; no pirated copies), arXiv papers, official docs. Keep 5-10 good sources for the project you are working on, not "all book knowledge".
- Save learnings as `knowledge/<topic>.md` with the source URL and date.

### `free-compute` — free CPU, GPU, TPU or VPS

Say: `free-compute skill use karo. Task: <your task>` — e.g. `free-compute skill use karo. Task: Hindi text se 30 minute audio banana`.

1. Ask if unknown: task, RAM/VRAM needed, hours per week, must it run 24x7, is a card available, is the data private?
2. Try in order: my own computer -> free notebook (batch GPU work) -> free VPS (24x7 CPU work) -> paid, only after you say yes.
3. Check current limits on the official page. Note URL and date.
4. Test with a 5 minute run before a long one.
5. Save checkpoints often; free sessions can stop any time.
6. Report: choice, backup, limit, what happens when it ends.

Never: extra accounts, crypto mining, using a notebook as a server, or uploading secrets / client data.

**Limits checked 2026-12-29 from official pages** — free-tier limits change, so re-check every time:

| Need | Where | Limit / note (checked 2026-12-29) |
|---|---|---|
| GPU | Kaggle | ~30 hours/week, quota resets weekly ([kaggle.com/docs/efficient-gpu-usage](https://www.kaggle.com/docs/efficient-gpu-usage)). Phone verification needed. Long queues reported in December — community reports, verify yourself |
| GPU backup | Google Colab | Limits are not published ([official FAQ](https://research.google.com/colaboratory/faq.html)); free tier runtime max 12 hours |
| TPU | Kaggle | Up to 20 hours/week, max 9 hours in one session ([kaggle.com/docs/tpu](https://www.kaggle.com/docs/tpu)) |
| VPS | Oracle Always Free | AMD: 2 VMs x 1/8 OCPU + 1 GB each; Arm A1: 12 GB memory, 1,500 OCPU-hours + 9,000 GB-hours/month (previously more). Card needed ([oracle.com/cloud/free](https://www.oracle.com/cloud/free/)) |
| Small VPS | Google Cloud e2-micro | 1 always-free instance/month, 1 GB RAM, US regions only, card needed ([cloud.google.com/free](https://cloud.google.com/free)) |

**TTS note:** Edge-TTS runs on CPU — Microsoft's online service makes the voice, no GPU needed. It is an unofficial client, so depending on it in a commercial product is risky. For Chatterbox, run it on a Kaggle T4 — ask if you want that notebook.

### Repos and licenses (checked 2026-12-28 via GitHub API)

| Job | Repo | License / note |
|---|---|---|
| Python check | `astral-sh/ruff` | MIT |
| JS/TS check | `biomejs/biome` | Apache-2.0 |
| Leaked secrets | `gitleaks/gitleaks` | MIT |
| Security patterns | `semgrep/semgrep` | Engine LGPL-2.1; rules have their own licenses |
| UI components | `shadcn-ui/ui` | MIT (also ships its own agent skill) |
| Animation components | `DavidHDev/react-bits` | MIT + Commons Clause: use in apps/products, do not sell or redistribute the components themselves |
| 3D | `mrdoob/three.js`, `pmndrs/react-three-fiber` | MIT |
| Motion | `motiondivision/motion` | MIT |
| Colors | `radix-ui/colors`, `argyleink/open-props` | MIT |

Always open a repo's `LICENSE` file yourself before shipping.

## Rules the team never breaks

- **Truth always:** no lying, no hallucination, no guess presented as fact. Unchecked = "not checked".
- **No "works / done" without proof:** a real test must run and its output must be shown.
- **One small task at a time;** smallest working version first.
- **Free first;** never spend money, merge, deploy, or delete files without asking.
- **Fix rounds: max 3,** then mark as failed in the report.
- **Low token use:** short `.team/` files (~10 lines per role), 1-2 line chat replies, only needed files are read.
- **Company-level comes from gates** (review, QA, security, fix loop, exact report), not from model size — the same model plays every role.

### Video skills — how a video gets made

```
references/ (2-3 clips) -> video-style-blueprint -> STYLE_BLUEPRINT.md  (once per style)
script + voiceover -> video-voice-sound (voice + words.json + mouth curve + music + SFX)
                   -> video-3d-cartoon (scene, characters, shots, captions, render)
                   -> video-render-check (stills, sheets, black/freeze/loudness QA) -> final mp4
update STYLE_BLUEPRINT.md with what worked -> next video is faster
```

Say: `use video-3d-cartoon skill: make a 45 s 3D cartoon pilot about <topic>, Hinglish comedy`.
Engine tested in our pilot (see `muse` project): Remotion + three.js headless render works on a CPU-only PC and on GitHub Actions.

## Output files (`.team/`)

`assumptions.md`, `research.md`, `choices.md`, `market.md`, `architecture.md`, `plan.md`, `qa.md`, `security.md`, `fixes.md`, `report.md`

## Status

First version. The five skills (`team`, `code-check`, `ui-ux`, `deep-project`, `free-compute`) have not been run-tested on a real project yet — start with a small one and share the errors / `report.md` to improve them. `kb.py` was tested on sample notes (`add`, `find`, rebuild after edit — passed). Free-tier limits in this README were checked on official pages on 2026-12-29 and change over time.

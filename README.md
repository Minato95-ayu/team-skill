# Team Skill — turn any idea into a tested project (111 roles)

A portable skill for any AI agent (low or high level). Give it an idea once. It asks 8 quick questions, researches, picks free tools first, plans, builds the smallest working version, tests it, runs QA + security, fixes up to 3 rounds, and writes a report that says what actually works (with proof), what failed, and what was not checked.

Built and maintained by **Ayush Kaushik** ([@Minato95-ayu](https://github.com/Minato95-ayu)).

## What's inside

| Path | What it is |
|---|---|
| `.agents/skills/team/SKILL.md` | The core skill: START, A. ASK, B. BUILD (+ FREE FIRST), C. SHOW, D. CHANGE |
| `.agents/skills/team/roster.md` | All 111 roles (1-101 + Free-First 102-111) and which agent plays them |
| `.agents/skills/team/TEAM_PROMPT.md` | All-in-one copy-paste prompt for any AI agent |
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

## Rules the team never breaks

- **Truth always:** no lying, no hallucination, no guess presented as fact. Unchecked = "not checked".
- **No "works / done" without proof:** a real test must run and its output must be shown.
- **One small task at a time;** smallest working version first.
- **Free first;** never spend money, merge, deploy, or delete files without asking.
- **Fix rounds: max 3,** then mark as failed in the report.
- **Low token use:** short `.team/` files (~10 lines per role), 1-2 line chat replies, only needed files are read.
- **Company-level comes from gates** (review, QA, security, fix loop, exact report), not from model size — the same model plays every role.

## Output files (`.team/`)

`assumptions.md`, `research.md`, `choices.md`, `market.md`, `architecture.md`, `plan.md`, `qa.md`, `security.md`, `fixes.md`, `report.md`

## Status

First version. Not yet fully run-tested on a real project — start with a small one and share the errors / `report.md` to improve it.

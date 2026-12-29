# Team Skill — Guide (kaise kaam karta hai)

> **Short me:** `.agents/skills/team/TEAM_PROMPT.md` kholo, usme apna idea likho, aur poori file kisi bhi AI agent ko ek baar bhej do — wo turant kaam shuru kar dega. Ya `.agents/skills/team/SKILL.md` + `roster.md` attach kar do.

## 1. Ek line me

Idea do -> team 8 sawaal ek saath poochti hai (ya "tum decide karo" pe khud assumptions likh leti hai) -> research -> free tools choose -> market feedback -> architecture + plan -> chhota working version bana ke test -> QA + security -> fix (max 3 rounds) -> `.team/report.md` + "keep / change / remove / add?" -> tumhara jawab tasks me badal ke sirf wahi dobara + purane tests dobara.

## 2. Is folder ki files

| File | Kaam |
|---|---|
| `.agents/skills/team/SKILL.md` | Core skill — START, A ASK, B BUILD (+ FREE FIRST), C SHOW, D CHANGE |
| `.agents/skills/team/roster.md` | 111 roles (1-101 + Free-First 102-111) aur kaun sa role kaun nibhayega |
| `.agents/skills/team/TEAM_PROMPT.md` | All-in-one prompt — kisi bhi AI agent ko ek baar dene ke liye (rules + order + 111 roles + proof format, sab andar) |
| `.agents/skills/code-check/SKILL.md` | Purana code jaldi recheck — fast tools pehle, phir sirf flagged + badla hua code |
| `.agents/skills/ui-ux/SKILL.md` | UI design + check — style, shadcn/ui, 60-30-10 colors, contrast, motion, 3D fallback |
| `.agents/skills/deep-project/SKILL.md` | Mushkil / research-level projects — define, prior work, 3 approaches, riskiest test pehle, learnings save |
| `.agents/skills/free-compute/SKILL.md` | Free CPU/GPU/TPU/VPS chunta hai — official page se limits check karke |
| `kb.py` | Offline local knowledge search (SQLite FTS5, koi API call nahi): `add` + `find` |
| `knowledge/` | Tumhare bharose ke notes (`.md` / `.txt`) — har project ke 5-10 acche sources |
| `TEAM_GUIDE.md` | Ye guide |
| `README.md` | GitHub repo ka parichay + quick start |

## 3. Kaun sa role kaun nibhata hai

Ye sab "hats" (roles) hain — agar agent ke paas alag subagents nahi hain to **Lead khud sab roles ek-ek karke** nibhayega. Agar subagents hain to aise baant do:

- **Lead** = main session -> roles 1-4
- **scout** -> 5-7
- **research-web** -> 8-16 + Free-First 102-111
- **research-papers** -> 17-20
- **research-github** -> 21-27 + Free-First 102-111
- **market** -> 28-37 (simulated opinions — asli users nahi)
- **architect** -> 38-44
- **planner** -> 43-52
- **coder-junior / coder-senior** -> 53-78 (UI, frontend, backend, code quality)
- **reviewer** -> 58, 60, 77 + code quality checks
- **qa** -> 79-88
- **security** -> 89-96
- **finish (meeting)** -> 97-101

Free-First roles 102-111 ke liye alag agent file nahi chahiye — `research-web` / `research-github` hi ye roles bhi nibha lenge.

## 4. Poora flow (step by step)

| Step | Roles | Kya hota hai | File |
|---|---|---|---|
| A. ASK | 1 | 8 sawaal ek message me, phir wait | — |
| B1. Scout | 5-7 | D-drive (agar path diya ho), GitHub, old code reuse check | `.team/research.md` |
| B2. Research | 8-27 | Official docs, web, Wikipedia, competitors, fact-check (2 sources per key claim), videos, papers, GitHub repos (license, health, install scripts, sandbox test) | `.team/research.md` |
| B3. Free-First | 102-111 | Har need ka tool/API/service list -> built-in > open source > free tier > self-host; license, limits, health check; chhota trial; decision | `.team/choices.md` |
| B4. Market | 28-37 | 10 simulated users ki top requests/complaints | `.team/market.md` |
| B5. Architect | 38-44 | Stack, data model, API, risks (choices.md use karke) | `.team/architecture.md` |
| B6. Planner | 43-52 | Task list; Task 1 = smallest working version; har task ka test/proof | `.team/plan.md` |
| B7. Build loop | 53-78 | Ek time pe ek task: code -> review -> test -> done (proof ke saath) | code + `.team/plan.md` |
| B8. QA | 79-88 | Unit, integration, E2E, regression, bad input, edge, concurrency, load, install, user journey | `.team/qa.md` |
| B9. Security | 89-96 | Secrets, login attacks, injection, XSS/CSRF, access control, dependencies, rate limits, data privacy | `.team/security.md` |
| B10. Fix | 97-99 | Bug rank -> fix -> saare purane tests dobara (max 3 rounds) | `.team/fixes.md` |
| C. SHOW | 100-101 | Report + "keep, change, remove, add?" | `.team/report.md` |
| D. CHANGE | Lead | Sirf boli hui cheezein dobara + old tests | updated files |

## 5. Har `.team/` file me kya likha hota hai

- `assumptions.md` — idea, user, platform, must-haves, NOT-have, data, stack, budget, aur "tum decide karo" wale answers.
- `research.md` — har finding ke saath source URL; key claim pe 2 sources.
- `choices.md` — table:

  | Need | Choice | Backup | Cost after free limit | Proof (official URL + date) |
  |---|---|---|---|---|

- `market.md` — top 5 requests, top 3 complaints, kya cut karna hai.
- `architecture.md` — stack, data model, API, risks.
- `plan.md` — task list (goal, files, test/proof, status). Task 1 = smallest working version.
- `qa.md` — jo test sach me chalaye + real output; baaki "not checked".
- `security.md` — 8 checks ka result.
- `fixes.md` — bug rank, fix, retest result (max 3 rounds).
- `report.md` — kaise chalana hai, kya works (proof ke saath), kya fail hua, kya check nahi hua, **aaj ki date pe current status** (kya sach me chal raha hai, kya pending/fail), assumptions, tools + free limits.

## 6. Rules jo team kabhi nahi todti

1. **Jhooth aur hallucination nahi — hamesha active.** Guess ko fact mat bolo. Jo verify nahi kiya wo "not checked"; na pata ho to "I don't know" bolo aur check karo ya poocho. Har number/date/price/limit ka asli source do (file, command output, ya URL + date).
2. **Proof ke bina "done" nahi.** Test chala ke real output dikhao, warna "not checked" likho. Har step pe sach status batao: done (proof ke saath) / chal raha hai / pending / fail, aur aage kya karna hai.
3. **Ek time pe ek task.**
4. **Pehle smallest working version**, test karo, phir features.
5. **Free first:** built-in > open source > free tier > paid. Fit aur safety dekho, sirf price nahi. Official page + date likho.
6. **Sirf in cases me poocho:** paisa/card, file delete, merge/deploy, password/API key, ya sach me blocked. Baaki simple option choose karke `assumptions.md` me likho.
7. **Fix max 3 rounds;** har fix ke baad saare purane tests dobara.
8. **Token guard:** sirf zaroori files padho.
9. **Merge, deploy, paisa, delete** — bina pooche kabhi nahi.

## 7. Low-level agent se bhi company-level kaam — kam token, fast

**Asli funda:** quality model ki "akal" se nahi, **gates** se aati hai. 111 roles ka matlab 111 agents nahi — ye checklists hain jo ek hi agent (chhota/weak model bhi) ek-ek karke nibhata hai. Har gate pe proof maango, to galti pakdi jaati hai.

| Kya | Rule (files me already add hai) |
|---|---|
| **Kam roles** | Sirf project ke liye zaroori roles chalao; baaki report me "skipped + why" likho. Jaise CLI app me UI roles skip. |
| **Kam token** | Token guard: current role ko sirf zaroori files padhni hain. Findings `.team/` me likho aur aage wahi file padho — bade files/context ko baar-baar mat ghaseeto. `.team/` files chhoti: bullets/tables, har role ~10 lines, claim ke saath URL. |
| **Chat chhota** | Har step pe 1-2 line: kya hua, sach status (done/run/pending/fail), aage kya. Poori file chat me dump mat karo — sirf path do. |
| **Fast** | Ek chhota task = ek feature ya ek file + uska test. Bade task ko todo. Sirf independent research roles (scout, web, papers, github) parallel; build hamesha ek-ek karke. |
| **Company-level** | Definition of Done = code + real test output + `plan.md` me proof line. Review → QA → Security → fix (max 3 rounds) → exact report — ye gates skip nahi hote. |
| **Low model ki galti** | Har role ka ek hi kaam, exact output file, proof format. Confusion pe simplest option chuno, `assumptions.md` me likho, aage badho. |
| **Fix limit** | 3 rounds ke baad bhi fail ho to "failed" likho aur aage badho — loop me mat phaso. |

## 8. Kisi bhi AI agent ko kaise do (2 aasan tareeke)

**Tareeka 1 — sabse aasan (kisi bhi agent ke liye, bas paste/attach):**

1. `.agents/skills/team/TEAM_PROMPT.md` kholo.
2. `## MY IDEA` ke neeche `<write your idea here>` ki jagah apna idea likho.
3. Poori file copy karke agent ko bhej do, ya file attach kar do.
4. Agent turant Phase A (8 sawaal) se shuru karega. Jawab do, ya pehle se "AUTO" likh do to bina ruke kaam shuru kar dega.
5. Beech me file edit/command ki permission maange to padh ke allow karo.
6. End me `.team/report.md` padho, phir batao: **keep / change / remove / add**.

**Tareeka 2 — skill style (agar agent files padh sakta hai):**

- Is repo me skill neutral folder `.agents/skills/team/` me rakhi hai (SKILL.md + roster.md). Agar tumhara agent `.agents/skills/` folder padhta hai to repo clone karo (ya folder apne project me copy karo) aur bolo: `"Use the team skill: <idea>"`.
- Ya `.agents/skills/team/` folder (SKILL.md + roster.md) agent ko attach kar do, saath me idea likho.

**Low model / weak agent ke liye tips:**

- Ek baar me ek task do; proof maango.
- Rules bhoolne lage to reply karo: `"Follow TEAM_PROMPT.md rules: one task, real proof, then next."`
- Bina file/terminal tools ke wo code chala ke test nahi kar sakta — "works" ka proof nahi de sakta. Isliye tool-capable agent use karo; model chhota ho to bhi chalega.

## 9. Sach (honest notes)

- Ye setup abhi run karke test nahi hua. Pehla project chhota do. Jahan atke ya error aaye, wo paste karo — usi hisaab se skill sudharenge.
- Free tiers badalte rehte hain -> har project me official page se dobara check hota hai (choices.md me URL + date).
- Agent ka kharcha uspe depend karta hai. Bilkul free/local chahiye to Ollama jaise local model ke saath tool-capable agent use karo (web search/file tools alag se jodne padte hain).

## 10. Extra skills: `code-check` aur `ui-ux`

**`code-check`** — purana code jaldi recheck:

```
code-check skill se is project ko check karo
```

1. `git status` -> sirf badli hui files check karo; poora project tabhi jab bolo.
2. Fast tools pehle (jo language pe fit ho): `ruff check .` / `npx @biomejs/biome check .` / `gitleaks dir .` / `semgrep scan --config auto` / `npm audit` / `pip-audit`.
3. Existing tests chalao.
4. Ab sirf flagged + badla hua code padho: logic bugs, missing error handling, duplicate/unused code, slow loops aur queries.
5. Report: `severity | file:line | problem | proof | fix`.
6. Fix sirf "yes" bolne ke baad; ek fix, phir tests dobara.
Tool missing = "not checked". Kabhi "no bugs" nahi bolega.

**`ui-ux`** — UI banao aur check karo:

```
ui-ux skill se login screen banao
```

1. Poochho: kaun use karega, kaun sa device, kaisa mood -> ek style chuno.
2. Component likhne se pehle shadcn/ui reuse karo.
3. Colors: 60% background, 30% surface, 10% accent; text contrast 4.5:1+.
   - Light: bg `#F8FAFC`, text `#0F172A`, button `#2563EB` + white text
   - Dark: bg `#0A0A0A`, text `#F5F5F5`, button `#DC2626` + white text
4. Motion sirf tab jab madad kare; `prefers-reduced-motion` respect karo.
5. 3D sirf tab jab product ko zaroorat ho; lazy-load, 2D fallback, low-end phone pe test.
6. Check: mobile width, keyboard use, empty / loading / error states.

**Repos + license (2026-12-28 ko GitHub API se check kiya):**

| Kaam | Repo | License / dhyan |
|---|---|---|
| Python check | `astral-sh/ruff` | MIT |
| JS/TS check | `biomejs/biome` | Apache-2.0 |
| Leaked secrets | `gitleaks/gitleaks` | MIT |
| Security patterns | `semgrep/semgrep` | Engine LGPL-2.1; rules ka license alag |
| UI components | `shadcn-ui/ui` | MIT (apni agent skill bhi deta hai) |
| Animation components | `DavidHDev/react-bits` | MIT + Commons Clause: app/product me use karo, components ko bechna/redistribute mat karo |
| 3D | `mrdoob/three.js`, `pmndrs/react-three-fiber` | MIT |
| Motion | `motiondivision/motion` | MIT |
| Colors | `radix-ui/colors`, `argyleink/open-props` | MIT |

Use karne se pehle repo ki `LICENSE` file khud ek baar dekh lo.

## 11. Mushkil projects: `deep-project` skill + local knowledge (`kb.py`)

**Funda:** skill model ka IQ nahi badha sakti. Behtar result sahi knowledge aur jaanch (proof) se aata hai.

**`deep-project`** — hard ya research-level projects ke liye:

```
deep-project skill use karo. Problem: <tumhari problem>
```

1. Define: problem, success ek number me, limits.
2. Pehle knowledge search karo: `python kb.py find <words>`
3. Prior work: papers, repos, products. "new" ya "world first" bolne se pehle closest 5 aur exact difference list karo. Pakka na ho to "not verified" likho.
4. 3 approaches do; har ek ka "why it could fail" likho; ek chuno.
5. Sabse risky part pehle test karo — sabse chhote experiment me.
6. Chhote steps me banao, har step ka test + measurement.
7. Jo seekha wo `knowledge/<topic>.md` me source + date ke saath save karo.

Kam kharcha: search, code, tests ke liye sasta model; strong model sirf steps 1, 4 aur un bugs ke liye jo 2 baar fail ho chuke hain. Sirf zaroori lines bhejo, poori files nahi.

**`kb.py`** — apni local knowledge search (free, offline, koi API call nahi):

```
python kb.py add knowledge
python kb.py find leader election
```

- `kb.db` local hai aur `.gitignore` me hai — `add` har baar scratch se rebuild karta hai, to edit/delete ki hui notes ka purana text nahi bachta.
- Script sirf `.md` aur `.txt` padhti hai — PDF ko pehle text me badalna hoga.
- **Knowledge kahan se:** sirf free ya khud kharidi hui books (OpenStax, authors ki free online books — license dekh ke; pirated copy nahi), arXiv papers, official docs. "Saari book knowledge" nahi — jis project pe kaam ho uske 5-10 acche sources.
- Jo seekha wo `knowledge/<topic>.md` me source URL + date ke saath likho.

**Test note:** `kb.py` sample notes pe chala ke test kiya (add, find, edit ke baad rebuild — sab pass). Pehle Windows pe BOM wali UTF-8 file padhne pe print crash hota tha (`UnicodeEncodeError`); fix kiya — ab file `utf-8-sig` se padhti hai aur output safe hai.

## 12. Free compute: `free-compute` skill

```
free-compute skill use karo. Task: Hindi text se 30 minute audio banana
```

1. Na pata ho to poochho: task, RAM/VRAM, ghante/hafta, 24x7 chahiye ya nahi, card hai ya nahi, data private hai ya nahi.
2. Order: apna computer -> free notebook (batch GPU kaam) -> free VPS (24x7 CPU kaam) -> paid (sirf "yes" bolne ke baad).
3. Limits official page se check karo; URL + date note karo.
4. Lambi run se pehle 5 minute ka test.
5. Checkpoints aksar save karo — free session kabhi bhi band ho sakta hai.
6. Report: choice, backup, limit, khatam hone pe kya hoga.
Kabhi nahi: extra accounts, crypto mining, notebook ko server banana, secrets/client data upload karna.

**Limits check ki gayi 2026-12-29 ko official pages se** (free limits badalte hain — har baar dobara check karo):

| Chahiye | Kahan | Limit / dhyan (2026-12-29) |
|---|---|---|
| GPU | Kaggle | Lagbhag 30 ghante/hafta, har hafta reset ([kaggle.com/docs/efficient-gpu-usage](https://www.kaggle.com/docs/efficient-gpu-usage)). Phone verification. December me lambi queue community reports me — khud verify karo |
| GPU backup | Google Colab | Limit publish nahi hoti ([official FAQ](https://research.google.com/colaboratory/faq.html)); free tier runtime max 12 ghante |
| TPU | Kaggle | 20 ghante/hafta tak, ek session me max 9 ghante ([kaggle.com/docs/tpu](https://www.kaggle.com/docs/tpu)) |
| VPS | Oracle Always Free | AMD: 2 VM x 1/8 OCPU + 1 GB; Arm A1: 12 GB memory, 1,500 OCPU-hours + 9,000 GB-hours/month (pehle se kam). Card chahiye ([oracle.com/cloud/free](https://www.oracle.com/cloud/free/)) |
| Chhota VPS | Google Cloud e2-micro | 1 always-free instance/month, 1 GB RAM, sirf US regions, card chahiye ([cloud.google.com/free](https://cloud.google.com/free)) |

**TTS note:** Edge-TTS CPU pe chal jata hai kyunki awaaz Microsoft ki online service banati hai, GPU nahi chahiye. Wo unofficial client hai, toh commercial product ko uspe tikana risky hai. Chatterbox chahiye toh Kaggle T4 pe chalao; uska notebook chahiye toh bolo.

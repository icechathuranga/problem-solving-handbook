# Systematic Problem Solving — a self-study handbook

A practical, beginner-friendly course in solving problems the disciplined way — the
**5 Whys**, **fishbone (Ishikawa) diagrams**, **Pareto**, decision matrices, mistake-proofing
and the rest — so you stop treating symptoms and start fixing **root causes that stay fixed**.

It's a small static website (plus an audio podcast) you can open in any browser. Built as a
sibling to the Lean Six Sigma course, in the same style.

> **Start here:** open **`index.html`** in a web browser (double-click it). That's the course home.

**Live site:** https://icechathuranga.github.io/problem-solving-handbook/

---

## How the course works

One clear cycle runs through everything — **Define → Understand → Diagnose → Solve → Sustain** —
and every famous method (PDCA, DMAIC, 8D, A3) is just a flavour of it. **17 short lessons** across
**7 modules**, each with four parts:

1. **Listen / read** — the idea in plain, spoken words (or play the audio episode).
2. **Key terms** — every new word defined the first time.
3. **Do this** — a small exercise with a ready-made template or dataset.
4. **Self-check** — three questions with hidden answers.

One ordinary problem — *"customers' orders keep arriving late"* — threads through every lesson, so the
tools connect into a single story. Tick each lesson off on the home page; your progress saves in the browser.

### The curriculum

| Module | Lessons | Focus |
|---|---|---|
| 0 · Foundations | 1–2 | Why we jump to solutions; the cycle & a map of the methods |
| 1 · Define | 3–4 | Sharp problem statements; Is/Is-Not; logic trees |
| 2 · Understand | 5–6 | Go-and-see (gemba); process maps; simple data |
| 3 · Find the Root Cause | 7–10 | **5 Whys · fishbone · Pareto · verifying the cause** |
| 4 · Solve | 11–13 | Generating options; decision matrices; mistake-proofing & FMEA |
| 5 · Implement & Sustain | 14–15 | PDCA pilots; standard work; making it stick |
| 6 · Master It | 16–17 | Choosing the approach (Cynefin); A3/8D; full capstone |

---

## Folder map

- **`index.html`** — the course home page (open this first).
- **`lessons/`** — the 7 lesson pages (your main reading).
- **`podcast.html`** + **`podcast/`** — the audio version: narration scripts (`*.txt`) and MP3s.
- **`tools/`** — 10 fill-in templates (5 Whys, fishbone, Pareto, decision matrix, A3…).
- **`reference/`** — cheat sheets, the method map, glossary, resources, datasets.
- **`datasets/`** — small practice CSVs used in the exercises.
- **`content/`** — the editable HTML source fragments for each page.
- **`assets/`** — shared stylesheet and script.
- **`scripts/`** — `build.py` (regenerates the site) and `gen_audio.py` (regenerates the podcast).
- **`progress-tracker.md`**, **`glossary.md`**, **`resources.md`**, **`cheat-sheets/`** — printable companions.

---

## Editing & rebuilding

The site is generated so the chrome (header, nav, footer) stays consistent across every page.

- **Edit lesson/tool/reference text:** change the fragments in **`content/`**, then rebuild:
  ```bash
  python3 scripts/build.py
  ```
  This regenerates all HTML and `assets/curriculum.js` from the single curriculum defined in `build.py`.
- **Edit the podcast:** change a script in `podcast/*.txt`, then regenerate the audio:
  ```bash
  python3 scripts/gen_audio.py            # only missing/changed files
  python3 scripts/gen_audio.py --force    # all of them
  python3 scripts/gen_audio.py --voice en-US-AndrewNeural   # a different voice
  ```
  Requires [`edge-tts`](https://pypi.org/project/edge-tts/) (`pip install edge-tts`) and `ffmpeg`.

`assets/style.css` and `assets/app.js` are hand-written and stable — the build doesn't touch them.

---

## Credits

Course content and site built with Claude Code. Tool histories were fact-checked; the Jefferson
Memorial "5 Whys" anecdote is presented as a teaching story (it's partly folklore). The running
example is fictional and uses no real company or personal data.

#!/usr/bin/env python3
"""
Build the Systematic Problem Solving static site.

Single source of truth for the curriculum, navigation and page chrome lives here.
Lesson / tool / reference *content* lives as editable HTML fragments under content/
so the prose can be edited without touching this script. Running this script:

    python3 scripts/build.py

regenerates:
    index.html, podcast.html
    lessons/*.html, tools/*.html, reference/*.html
    assets/curriculum.js   (window.SPS_MODULES, consumed by assets/app.js)

It never touches assets/style.css or assets/app.js (hand-written, stable).
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

SITE_TITLE = "Systematic Problem Solving"
BRAND_SHORT = "SPS"
BRAND_FULL = "Problem Solving"
FOOTER = ('A self-study course in systematic problem solving. Work through one lesson '
          'at a time; your progress saves in this browser. ')

# ---------------------------------------------------------------- curriculum
# w = global lesson number (1..17) == audio episode number.
MODULES = [
 dict(n=0, name="Foundations", phase="Start", span="Lessons 1–2",
      file="lessons/00-foundations.html", eps=[
   dict(w=1, t="Why we jump to solutions — and what it costs",
        d="The instinct to fix fast, the traps it springs, and what “systematic” really buys you."),
   dict(w=2, t="The problem-solving cycle & a map of the methods",
        d="One clear cycle — and where PDCA, DMAIC, 8D, A3 and Cynefin fit on it."),
 ]),
 dict(n=1, name="Define the Problem", phase="Define", span="Lessons 3–4",
      file="lessons/01-define.html", eps=[
   dict(w=3, t="Write a sharp problem statement",
        d="Turn a vague complaint into a precise, measurable gap — with 5W2H and SMART."),
   dict(w=4, t="Sharpen & scope it: Is / Is-Not and logic trees",
        d="Pin down exactly where the problem is and isn’t, then break it into testable parts."),
 ]),
 dict(n=2, name="Understand the Situation", phase="Understand", span="Lessons 5–6",
      file="lessons/02-understand.html", eps=[
   dict(w=5, t="Go and see: map the process as it really is",
        d="Gemba, a simple process map, and spotting where the problem is actually born."),
   dict(w=6, t="Get the facts: simple data that tells the truth",
        d="Stratification, check sheets and run charts — enough data to stop guessing."),
 ]),
 dict(n=3, name="Find the Root Cause", phase="Diagnose", span="Lessons 7–10",
      file="lessons/03-root-cause.html", eps=[
   dict(w=7, t="The 5 Whys, done properly",
        d="Drill from symptom to root cause — and dodge the five traps that make it “5 opinions”."),
   dict(w=8, t="The Fishbone (Ishikawa) diagram",
        d="Organise every possible cause by category so you never overlook a whole class."),
   dict(w=9, t="Pareto: finding the vital few",
        d="The 80/20 rule in action — aim your effort where most of the problem lives."),
   dict(w=10, t="Verify the cause (don’t just believe it)",
        d="Fault trees, checking causes against data, and combining the tools to confirm the real driver."),
 ]),
 dict(n=4, name="Solve", phase="Solve", span="Lessons 11–13",
      file="lessons/04-solve.html", eps=[
   dict(w=11, t="Generate options: diverge before you converge",
        d="Brainstorming that works, SCAMPER and “how might we” — widen before you choose."),
   dict(w=12, t="Choose wisely: decision matrices & trade-offs",
        d="Impact/effort and weighted scoring — pick the countermeasure, not the band-aid."),
   dict(w=13, t="De-risk the fix: mistake-proofing & FMEA",
        d="Poka-yoke and a light risk check so the fix can’t quietly fail."),
 ]),
 dict(n=5, name="Implement & Sustain", phase="Sustain", span="Lessons 14–15",
      file="lessons/05-implement.html", eps=[
   dict(w=14, t="Plan, pilot, do: PDCA in action",
        d="Small safe tests, clear action plans, and learning before you scale."),
   dict(w=15, t="Make it stick: standardise & hand off",
        d="Lock the gain in with standard work, a check, and a named owner."),
 ]),
 dict(n=6, name="Master It", phase="Apply", span="Lessons 16–17",
      file="lessons/06-master.html", eps=[
   dict(w=16, t="Choosing your approach + the A3 story",
        d="Match the method to the problem (Cynefin), and tell it on one page with A3 and 8D."),
   dict(w=17, t="Capstone: run a problem end to end",
        d="A full worked case from symptom to sustained fix — then your own."),
 ]),
]

# tools: (slug, icon, title, tag, desc)
TOOLS = [
 ("problem-statement","🎯","Problem Statement","Define","Turn a complaint into a measurable gap (5W2H + SMART)."),
 ("is-is-not","🔎","Is / Is-Not","Define","Bound the problem by what it is — and isn’t."),
 ("logic-tree","🌳","Logic Tree","Define","Break a big problem into MECE, testable branches."),
 ("5-whys","❓","5 Whys","Diagnose","Drill from symptom to root cause, step by step."),
 ("fishbone","🐟","Fishbone","Diagnose","Organise every possible cause by category."),
 ("pareto","📊","Pareto","Diagnose","Find the vital few causes behind most of the problem."),
 ("decision-matrix","⚖️","Decision Matrix","Solve","Score options against weighted criteria."),
 ("impact-effort","🧭","Impact / Effort","Solve","Sort ideas into quick wins vs. big bets."),
 ("pdca","🔁","PDCA Plan","Sustain","Plan a small, safe test of your fix."),
 ("a3","📄","A3 One-Pager","Apply","Tell the whole story on a single page."),
]

# reference: (slug, icon, title, desc)
REF = [
 ("roadmap","🧭","The Roadmap","The whole method on one page."),
 ("method-map","🗺️","Method Map","PDCA vs DMAIC vs 8D vs A3 vs OODA — and when to use each."),
 ("rca-toolkit","🧰","Root-Cause Toolkit","Which root-cause tool to reach for, when."),
 ("cognitive-traps","🧠","Cognitive Traps","The biases that derail problem solving."),
 ("glossary","📖","Glossary","Every term in plain words."),
 ("resources","🔗","Resources","Reputable free books, articles and references."),
 ("datasets","🧮","Practice Datasets","Small CSVs used in the exercises."),
]

TOTAL = sum(len(m["eps"]) for m in MODULES)

# ---------------------------------------------------------------- chrome
def nav_html(p):
    out = ['<details class="nav"><summary>☰ Contents</summary><div class="nav-menu">']
    out.append('<h5>Course</h5>')
    out.append(f'<a href="{p}index.html">Home / curriculum</a>')
    out.append(f'<a href="{p}podcast.html">🎧 Podcast (audio)</a>')
    out.append('<h5>Lessons</h5>')
    for m in MODULES:
        out.append(f'<a href="{p}{m["file"]}">{m["n"]} · {m["name"]}</a>')
    out.append('<h5>Templates</h5>')
    for slug,icon,title,tag,desc in TOOLS:
        out.append(f'<a href="{p}tools/{slug}.html">{title}</a>')
    out.append('<h5>Reference</h5>')
    for slug,icon,title,desc in REF:
        out.append(f'<a href="{p}reference/{slug}.html">{title}</a>')
    out.append('</div></details>')
    return "".join(out)

def header_html(p):
    return (
      '<a class="skip" href="#main">Skip to content</a>'
      '<header class="bar"><div class="wrap bar-in">'
      f'<a class="brand" href="{p}index.html"><span class="belt"></span>'
      f'<span class="label"><b>{BRAND_SHORT}</b> {BRAND_FULL}</span></a>'
      '<div class="bar-prog"><div class="track"><div class="fill" id="fill"></div></div>'
      '<div class="prog-txt" id="progTxt">0 / '+str(TOTAL)+' lessons</div></div>'
      + nav_html(p) +
      '<button class="icon-btn" id="theme" title="Toggle light / dark" aria-label="Toggle theme">◐</button>'
      '</div></header>'
    )

def footer_html(p):
    return ('<footer><div class="wrap"><p>' + SITE_TITLE + ' — ' + FOOTER +
            f'<a href="{p}index.html">Back to the curriculum</a>.</p></div></footer>')

def page(p, title, body, page_href, page_title):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{p}assets/style.css">
</head>
<body>
{header_html(p)}
{body}
{footer_html(p)}
<script src="{p}assets/curriculum.js"></script>
<script>window.SPS_PAGE={json.dumps({"href": page_href, "title": page_title})};</script>
<script src="{p}assets/app.js"></script>
</body>
</html>
"""

def frag(path):
    fp = os.path.join(CONTENT, path)
    if not os.path.exists(fp):
        return f'<p style="color:var(--warn)">[missing content fragment: {path}]</p>'
    with open(fp, encoding="utf-8") as f:
        return f.read().strip()

def wrap_prose(p, inner):
    return (f'<main class="wrap" id="main"><article class="prose">'
            f'<a class="lead-back" href="{p}index.html">← Course home</a>\n{inner}\n'
            f'</article></main>')

def write(relpath, text):
    fp = os.path.join(ROOT, relpath)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(text)
    return relpath

# ---------------------------------------------------------------- pages
def build_curriculum_js():
    data = [dict(n=m["n"], name=m["name"], phase=m["phase"], span=m["span"],
                 file=m["file"], eps=[dict(w=e["w"], t=e["t"], d=e["d"]) for e in m["eps"]])
            for m in MODULES]
    js = "/* generated by scripts/build.py — do not edit by hand */\nwindow.SPS_MODULES=" + \
         json.dumps(data, ensure_ascii=False) + ";\n"
    return write("assets/curriculum.js", js)

def build_index():
    steps = ["Define","Understand","Diagnose","Solve","Sustain"]
    srow = "".join(f'<i class="{"on" if i==2 else ""}"></i>' for i in range(len(steps)))
    tool_cards = "".join(
        f'<a class="card" href="tools/{slug}.html"><h4>{icon} {title}</h4>'
        f'<p>{desc}</p></a>' for slug,icon,title,tag,desc in TOOLS)
    ref_cards = "".join(
        f'<a class="card" href="reference/{slug}.html"><h4>{icon} {title}</h4>'
        f'<p>{desc}</p></a>' for slug,icon,title,desc in REF)
    body = f"""<main class="wrap" id="main">
  <section class="hero">
    <div class="steps-row" aria-hidden="true" title="Define · Understand · Diagnose · Solve · Sustain">{srow}</div>
    <div class="eyebrow">Self-study course · work at your own pace</div>
    <h1>Systematic problem&nbsp;solving,<br>from symptom to root cause</h1>
    <p class="lede">A practical course in solving problems the disciplined way — the 5 Whys, fishbone diagrams, Pareto and the rest — so you stop treating symptoms and start fixing root causes that stay fixed. In plain language, with a worked example running the whole way through.</p>
    <div class="cta-row">
      <a class="btn primary" href="lessons/00-foundations.html">Start Lesson 1 →</a>
      <a class="btn" href="podcast.html">🎧 Listen to the course</a>
      <a class="btn" href="reference/roadmap.html">The roadmap</a>
      <span id="continue"></span>
    </div>
    <div class="facts">
      <div class="fact"><b>{TOTAL}</b><span>short lessons</span></div>
      <div class="fact"><b>{len(MODULES)}</b><span>modules</span></div>
      <div class="fact"><b>{len(TOOLS)}</b><span>tools you’ll use</span></div>
      <div class="fact"><b>1</b><span>problem you’ll solve</span></div>
    </div>
  </section>
  <hr class="div">
  <section>
    <div class="sec-head"><div class="eyebrow">The rhythm</div><h2>How each lesson works</h2>
      <p>Every lesson has the same four parts, so you never feel lost. No special software — a notebook or a spreadsheet is plenty.</p></div>
    <div class="steps">
      <div class="step"><div class="num">01</div><h4>Listen / read</h4><p>The idea in plain, spoken words. Read it, or play the audio episode.</p></div>
      <div class="step"><div class="num">02</div><h4>Key terms</h4><p>Every new word defined the first time you meet it. Nothing assumed.</p></div>
      <div class="step"><div class="num">03</div><h4>Do this</h4><p>A small hands-on exercise with a ready-made template or dataset.</p></div>
      <div class="step"><div class="num">04</div><h4>Self-check</h4><p>Three quick questions with hidden answers, so you know it stuck.</p></div>
    </div>
  </section>
  <section>
    <div class="callout"><div class="eyebrow">The worked example</div>
      <h3>“Our customers’ orders keep arriving late”</h3>
      <p>One ordinary problem threads through every lesson. You’ll watch it move from a vague complaint, to a measured gap, to a verified root cause, to a fix that holds — so the tools connect into one story instead of feeling like a random toolbox. The exercises then let you run the same path on a problem of your own.</p></div>
  </section>
  <section>
    <div class="sec-head"><div class="eyebrow">The curriculum</div><h2>{TOTAL} lessons, {len(MODULES)} modules</h2>
      <p>Open a module to see its lessons, or click its name to start reading. Tick each lesson as you finish — your progress saves automatically and follows you to every page.</p></div>
    <div id="curriculum"></div>
    <p style="margin-top:14px; font-size:12.5px; color:var(--faint)">Progress is stored only in this browser on this device. <button class="reset" id="reset">Reset all progress</button></p>
  </section>
  <section>
    <div class="sec-head"><div class="eyebrow">Fill-in tools</div><h2>Templates</h2>
      <p>Open a template, copy it, and use it on your own problem. Each links back to the lesson that explains it.</p></div>
    <div class="grid2">{tool_cards}</div>
  </section>
  <section>
    <div class="sec-head"><div class="eyebrow">Reference</div><h2>Cheat sheets &amp; more</h2>
      <p>One-page references, every term defined, reputable further reading, and the practice data.</p></div>
    <div class="grid3">{ref_cards}</div>
  </section>
</main>"""
    return write("index.html", page("", SITE_TITLE, body, "index.html", "Home"))

def build_podcast():
    rows = []
    rows.append('<article class="prose"><a class="lead-back" href="index.html">← Course home</a>'
                '<h1>🎧 The Podcast</h1>'
                '<p>Every lesson of the course as an audio episode — listen on the go, then open the '
                'lesson to do the exercise. Each episode is the lesson rewritten for the ear, read by '
                'a natural neural voice. Episodes that aren’t generated yet show as '
                '<strong>coming soon</strong> and start playing automatically once added.</p>')
    rows.append('<div class="pod-playbar"><button class="btn primary" id="play-all" type="button" aria-pressed="false">▶&nbsp; Play all episodes</button><span class="pod-nowplaying" id="now-playing" hidden></span></div>')
    # intro episode
    rows.append('<div class="pod-group"><h3>Welcome</h3>'
                '<div class="pod-ep"><div class="pod-head"><span class="pod-num">Intro</span>'
                '<a class="pod-title" href="lessons/00-foundations.html">Welcome &amp; how the course works</a></div>'
                '<div class="audio-block"><span class="audio-label">🎧 Listen</span>'
                '<audio controls preload="metadata" src="podcast/00-intro.mp3"></audio></div></div></div>')
    for m in MODULES:
        eps = []
        for e in m["eps"]:
            num = f'{e["w"]:02d}'
            eps.append(
                f'<div class="pod-ep"><div class="pod-head"><span class="pod-num">Episode {e["w"]}</span>'
                f'<a class="pod-title" href="{m["file"]}#ep-{e["w"]}">{e["t"]}</a></div>'
                f'<div class="audio-block"><span class="audio-label">🎧 Listen</span>'
                f'<audio controls preload="metadata" src="podcast/episode-{num}.mp3"></audio></div></div>')
        rows.append(f'<div class="pod-group"><h3>Module {m["n"]} · {m["name"]}</h3>' + "".join(eps) + '</div>')
    rows.append("</article>")
    body = '<main class="wrap" id="main">' + "".join(rows) + "</main>"
    return write("podcast.html", page("", "Podcast · " + SITE_TITLE, body, "podcast.html", "Podcast"))

def build_lessons():
    made = []
    for m in MODULES:
        href = m["file"]                       # lessons/xx.html
        slug = os.path.splitext(os.path.basename(href))[0]
        inner = frag(f"lessons/{slug}.html")
        body = wrap_prose("../", inner)
        made.append(write(href, page("../", f'{m["name"]} · {SITE_TITLE}', body, href, m["name"])))
    return made

def build_simple(group, items):
    """group in {'tools','reference'}; items list of (slug, ..., title, ...) with title at a known spot."""
    made = []
    for it in items:
        slug = it[0]
        title = it[2]
        inner = frag(f"{group}/{slug}.html")
        body = wrap_prose("../", inner)
        href = f"{group}/{slug}.html"
        made.append(write(href, page("../", f"{title} · {SITE_TITLE}", body, href, title)))
    return made

def main():
    made = []
    made.append(build_curriculum_js())
    made.append(build_index())
    made.append(build_podcast())
    made += build_lessons()
    made += build_simple("tools", TOOLS)
    made += build_simple("reference", REF)
    print(f"Built {len(made)} files:")
    for r in made:
        print("  ", r)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generates every animated SVG used by README.md.

Run from the repo root:  python3 scripts/build_assets.py
Output goes to assets/. All SVGs are self-contained (no external fonts/images),
so GitHub renders them (and their animations) when embedded with <img>.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
(ASSETS / "cards").mkdir(parents=True, exist_ok=True)
(ASSETS / "sections").mkdir(parents=True, exist_ok=True)

SANS = "ui-sans-serif,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,monospace"

CYAN, VIOLET, PINK, GREEN = "#22d3ee", "#a78bfa", "#f472b6", "#34d399"


def write(path: Path, svg: str) -> None:
    path.write_text(svg.strip() + "\n", encoding="utf-8")
    print("wrote", path.relative_to(ROOT))


# --------------------------------------------------------------------------
# HEADER BANNER
# --------------------------------------------------------------------------
def header() -> str:
    roles = [
        "Data Scientist",
        "AI Engineer",
        "Computer Vision Builder",
        "LLM & Multi-Agent Systems",
    ]
    role_els = "\n".join(
        f'<text class="role" style="animation-delay:{i * 3}s" x="64" y="214">{escape(r)}</text>'
        for i, r in enumerate(roles)
    )
    particles = []
    pts = [(120, 60, 4.0), (310, 30, 5.5), (520, 70, 3.5), (700, 40, 6.0),
           (860, 90, 4.5), (940, 40, 5.0), (610, 20, 7.0), (210, 110, 5.0),
           (780, 20, 4.2), (40, 30, 6.5)]
    for i, (x, y, d) in enumerate(pts):
        particles.append(
            f'<circle cx="{x}" cy="{y}" r="2" fill="#fff" opacity=".5">'
            f'<animate attributeName="cy" values="{y};{y - 18};{y}" dur="{d}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values=".15;.8;.15" dur="{d}s" repeatCount="indefinite"/></circle>'
        )
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 300" width="1000" height="300" role="img" aria-label="Parva Shah — Data Scientist and AI Engineer">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#070b17"/><stop offset=".55" stop-color="#101336"/><stop offset="1" stop-color="#1b1042"/>
    </linearGradient>
    <linearGradient id="name" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox">
      <stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PINK}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-0.4 0;0.4 0;-0.4 0" dur="8s" repeatCount="indefinite"/>
    </linearGradient>
    <radialGradient id="b1"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".55"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
    <radialGradient id="b2"><stop offset="0" stop-color="{CYAN}" stop-opacity=".45"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
    <radialGradient id="b3"><stop offset="0" stop-color="{PINK}" stop-opacity=".4"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".045"/>
    </pattern>
    <clipPath id="clip"><rect width="1000" height="300" rx="22"/></clipPath>
    <linearGradient id="wave1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}" stop-opacity=".0"/><stop offset=".5" stop-color="{VIOLET}" stop-opacity=".35"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></linearGradient>
  </defs>
  <style>
    .role{{font:600 30px {SANS};fill:#e6e9f5;opacity:0;animation:role 12s infinite}}
    @keyframes role{{0%{{opacity:0;transform:translateY(12px)}}4%{{opacity:1;transform:translateY(0)}}22%{{opacity:1;transform:translateY(0)}}26%{{opacity:0;transform:translateY(-12px)}}100%{{opacity:0}}}}
    .hello{{font:500 15px {MONO};fill:{CYAN};letter-spacing:.5px}}
    .nm{{font:800 84px {SANS};letter-spacing:-2px}}
    .chip{{font:500 13px {MONO};fill:#cbd5ff}}
    @keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
    .dot{{animation:pulse 1.6s infinite}}
  </style>
  <g clip-path="url(#clip)">
    <rect width="1000" height="300" fill="url(#bg)"/>
    <rect width="1000" height="300" fill="url(#grid)"/>
    <circle r="190" fill="url(#b1)"><animate attributeName="cx" values="130;260;130" dur="14s" repeatCount="indefinite"/><animate attributeName="cy" values="60;140;60" dur="14s" repeatCount="indefinite"/></circle>
    <circle r="210" fill="url(#b2)"><animate attributeName="cx" values="860;700;860" dur="17s" repeatCount="indefinite"/><animate attributeName="cy" values="70;180;70" dur="17s" repeatCount="indefinite"/></circle>
    <circle r="170" fill="url(#b3)"><animate attributeName="cx" values="520;640;520" dur="19s" repeatCount="indefinite"/><animate attributeName="cy" values="300;230;300" dur="19s" repeatCount="indefinite"/></circle>
    {''.join(particles)}
    <g>
      <path d="M0 262 Q125 232 250 262 T500 262 T750 262 T1000 262 T1250 262 T1500 262 V300 H0Z" fill="url(#wave1)">
        <animateTransform attributeName="transform" type="translate" values="0 0;-500 0" dur="12s" repeatCount="indefinite"/>
      </path>
      <path d="M0 274 Q125 252 250 274 T500 274 T750 274 T1000 274 T1250 274 T1500 274 V300 H0Z" fill="url(#wave1)" opacity=".7">
        <animateTransform attributeName="transform" type="translate" values="-500 0;0 0" dur="9s" repeatCount="indefinite"/>
      </path>
    </g>
    <text class="hello" x="64" y="82">&gt; hello, world. i'm</text>
    <text class="nm" x="60" y="164" fill="url(#name)">Parva Shah</text>
    {role_els}
    <g transform="translate(64 240)">
      <rect width="262" height="30" rx="15" fill="#ffffff" fill-opacity=".07" stroke="#ffffff" stroke-opacity=".12"/>
      <circle class="dot" cx="18" cy="15" r="4.5" fill="{GREEN}"/>
      <text class="chip" x="32" y="19.5">open to internships / full-time</text>
    </g>
    <g transform="translate(350 240)">
      <rect width="250" height="30" rx="15" fill="#ffffff" fill-opacity=".07" stroke="#ffffff" stroke-opacity=".12"/>
      <text class="chip" x="16" y="19.5">MS Data Science · Univ. of Houston</text>
    </g>
  </g>
  <rect x=".5" y=".5" width="999" height="299" rx="22" fill="none" stroke="#ffffff" stroke-opacity=".1"/>
</svg>'''


# --------------------------------------------------------------------------
# TERMINAL (typewriter, loops)
# --------------------------------------------------------------------------
def terminal() -> str:
    W, H, T = 900, 310, 22.0  # T = loop length (s)
    cw = 8.4  # monospace char width at 14px (approx, used for clip steps)
    # (is_command, text)
    lines = [
        (True, "whoami"),
        (False, "parva shah  |  data scientist & ai engineer"),
        (True, "cat education.txt"),
        (False, "M.S. Engineering Data Science @ University of Houston (2025-27)"),
        (True, "ls ~/projects | wc -l"),
        (False, "16   # CV, LLM agents, RAG, ML, full-stack"),
        (True, "cat now.md"),
        (False, "legal ai intern @ porter hedges. building local-first AI. open to work."),
    ]
    y0, lh = 96, 26
    start = 0.6
    els, defs = [], []
    t = start
    for i, (cmd, txt) in enumerate(lines):
        prefix = "$ " if cmd else ""
        full = prefix + txt
        n = len(full)
        dur = max(0.5, n * 0.05) if cmd else 0.35
        wfull = n * cw + 6
        # discrete typing animation expressed as keyTimes over the loop
        steps = min(n, 40)
        vals, keys = ["0"], ["0"]
        for s in range(steps + 1):
            tt = (t + dur * s / steps) / T
            vals.append(f"{wfull * s / steps:.1f}")
            keys.append(f"{min(tt, 0.985):.4f}")
        vals += [f"{wfull:.1f}", "0"]
        keys += ["0.985", "1"]
        # SMIL needs keyTimes strictly non-decreasing and start at 0; ensure first step key >= 0
        keys[1] = f"{max(0.0, float(keys[1]) - 0.0001):.4f}"
        defs.append(
            f'<clipPath id="c{i}"><rect x="40" y="{y0 + i * lh - 18}" height="24" width="0">'
            f'<animate attributeName="width" values="{";".join(vals)}" keyTimes="{";".join(keys)}" '
            f'calcMode="discrete" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>'
        )
        cls = "cmd" if cmd else "out"
        if cmd:
            els.append(
                f'<text class="{cls}" x="40" y="{y0 + i * lh}" clip-path="url(#c{i})" xml:space="preserve">'
                f'<tspan class="ps">$ </tspan>{escape(txt)}</text>'
            )
        else:
            els.append(
                f'<text class="{cls}" x="40" y="{y0 + i * lh}" clip-path="url(#c{i})" xml:space="preserve">{escape(txt)}</text>'
            )
        t += dur + (0.5 if cmd else 0.9)
    # blinking cursor line
    cy = y0 + len(lines) * lh
    els.append(
        f'<text class="cmd" x="40" y="{cy}"><tspan class="ps">$ </tspan>'
        f'<tspan>&#9608;<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></tspan></text>'
    )
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Terminal typing a short introduction: Parva Shah, data scientist and AI engineer, MS at University of Houston, 16 projects, open to work.">
  <defs>
    <linearGradient id="tb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1424"/><stop offset="1" stop-color="#0a0e1a"/></linearGradient>
    <linearGradient id="glow" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
    {''.join(defs)}
  </defs>
  <style>
    .cmd{{font:500 14px {MONO};fill:#e6edf3}}
    .ps{{fill:{GREEN}}}
    .out{{font:400 14px {MONO};fill:#9db0ff}}
    .ttl{{font:500 12px {MONO};fill:#7d8590}}
  </style>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="url(#tb)" stroke="url(#glow)" stroke-opacity=".55"/>
  <path d="M1 44H{W - 1}" stroke="#ffffff" stroke-opacity=".07"/>
  <circle cx="26" cy="23" r="6" fill="#ff5f56"/><circle cx="46" cy="23" r="6" fill="#ffbd2e"/><circle cx="66" cy="23" r="6" fill="#27c93f"/>
  <text class="ttl" x="{W / 2}" y="27" text-anchor="middle">parva@houston: ~/about</text>
  {''.join(els)}
</svg>'''


# --------------------------------------------------------------------------
# STAT RINGS
# --------------------------------------------------------------------------
def stats() -> str:
    # (big, small, caption, ring_fraction or None, color)
    tiles = [
        ("125/190", "", "NIST FRVT global rank\n(face recognition, internship)", None, CYAN),
        ("94.8", "%", "Drone detector mAP@0.5\n(YOLOv8n, 272-image val set)", 0.948, VIOLET),
        ("98.8", "%", "Plate detection precision\n& recall (IoU 0.5)", 0.988, PINK),
        ("~20", "s", "Multi-agent pipeline:\ntopic to cited article", None, GREEN),
    ]
    tw, gap, x0 = 222, 16, 0
    out, defs = [], []
    for i, (big, small, cap, frac, col) in enumerate(tiles):
        x = x0 + i * (tw + gap)
        cx, cy, r = x + 62, 82, 44
        circ = 2 * 3.14159265 * r
        delay = i * 0.25
        if frac is not None:
            ring = (
                f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" '
                f'stroke-dasharray="{circ:.1f}" stroke-dashoffset="{circ:.1f}" transform="rotate(-90 {cx} {cy})">'
                f'<animate attributeName="stroke-dashoffset" from="{circ:.1f}" to="{circ * (1 - frac):.1f}" dur="1.6s" begin="{delay}s" fill="freeze" calcMode="spline" keySplines=".2 .8 .2 1" keyTimes="0;1"/></circle>'
            )
        else:
            ring = (
                f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" '
                f'stroke-dasharray="14 10" opacity=".9"><animateTransform attributeName="transform" type="rotate" '
                f'from="0 {cx} {cy}" to="360 {cx} {cy}" dur="14s" repeatCount="indefinite"/></circle>'
            )
        cap_lines = cap.split("\n")
        cap_svg = "".join(
            f'<text class="cap" x="{x + 18}" y="{160 + j * 17}">{escape(c)}</text>' for j, c in enumerate(cap_lines)
        )
        size = 17 if len(big) > 5 else 21
        out.append(f'''
  <g>
    <rect x="{x}" y="0" width="{tw}" height="200" rx="16" fill="#0d1117" stroke="{col}" stroke-opacity=".35"/>
    <rect x="{x}" y="0" width="{tw}" height="200" rx="16" fill="url(#sheen{i})"/>
    <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#ffffff" stroke-opacity=".08" stroke-width="7"/>
    {ring}
    <text x="{cx}" y="{cy + 10}" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="{size}" fill="#fff">{big}<tspan font-size="12" fill="{col}">{small}</tspan>
      <animate attributeName="opacity" from="0" to="1" dur=".8s" begin="{delay}s" fill="freeze"/></text>
    {cap_svg}
  </g>''')
        defs.append(
            f'<linearGradient id="sheen{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{col}" stop-opacity=".12"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient>'
        )
    W = 4 * tw + 3 * gap
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 200" width="{W}" height="200" role="img" aria-label="Highlights: NIST FRVT rank 125 of 190, drone detector mAP 94.8 percent, plate detection precision and recall 98.8 percent, about 20 second multi-agent pipeline.">
  <defs>{''.join(defs)}</defs>
  <style>.cap{{font:500 12.5px {SANS};fill:#9aa4b2}}</style>
  {''.join(out)}
</svg>'''


# --------------------------------------------------------------------------
# SECTION TITLES + DIVIDER
# --------------------------------------------------------------------------
def section_title(label: str, kicker: str, color: str) -> str:
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 64" width="1000" height="64" role="img" aria-label="{escape(label)}">
  <defs>
    <linearGradient id="u" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient>
  </defs>
  <style>
    .k{{font:500 13px {MONO};fill:{color};letter-spacing:2px}}
    .t{{font:800 30px {SANS};fill:#e6edf3;letter-spacing:-.5px}}
  </style>
  <text class="k" x="4" y="20">{escape(kicker)}</text>
  <text class="t" x="2" y="52">{escape(label)}</text>
  <rect x="2" y="60" width="0" height="3" rx="1.5" fill="url(#u)">
    <animate attributeName="width" values="0;996;996;0" keyTimes="0;.35;.85;1" dur="7s" repeatCount="indefinite"/>
  </rect>
</svg>'''


def divider() -> str:
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 20" width="1000" height="20" role="presentation">
  <defs>
    <linearGradient id="d" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="0" y="9" width="1000" height="2" fill="url(#d)" opacity=".5"/>
  <circle r="4" cy="10" fill="#fff"><animate attributeName="cx" values="0;1000" dur="5s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.9;1" dur="5s" repeatCount="indefinite"/></circle>
  <circle r="10" cy="10" fill="{VIOLET}" opacity=".35"><animate attributeName="cx" values="0;1000" dur="5s" repeatCount="indefinite"/></circle>
</svg>'''


# --------------------------------------------------------------------------
# PROJECT CARDS
# --------------------------------------------------------------------------
CATS = {
    "genai": ("GENAI / LLM", VIOLET),
    "cv": ("COMPUTER VISION", CYAN),
    "ml": ("ML & DATA", GREEN),
    "web": ("FULL-STACK", PINK),
}

# slug, category, title, (desc line 1, desc line 2), chips, metric
PROJECTS = [
    ("centsible-ai", "genai", "Centsible AI",
     ("Local-first finance advisor: upload a statement,", "chat with an LLM that sees your real numbers."),
     ["Ollama", "ChromaDB", "Flask", "React"], "100% local · no third-party API"),
    ("nexus-agents", "genai", "Nexus Multi-Agent Platform",
     ("Researcher → Analyst → Writer agents turn a", "topic into a cited, publish-ready article."),
     ["Gemini", "React 19", "TypeScript", "Tailwind"], "~20 s end-to-end pipeline"),
    ("legal-analyzer", "genai", "Legal Document Analyzer",
     ("Contract risk scan, cited Q&A over the document", "and a downloadable PDF report. Runs locally."),
     ["FastAPI", "Qdrant", "fastembed", "Ollama"], "19 clause rules · 25 test contracts"),
    ("resume-evaluator", "genai", "AI Resume Evaluator",
     ("Explainable resume-vs-JD scoring across five", "weighted components, with gaps and action items."),
     ["Flask", "Streamlit", "SBERT", "Docker"], "~150-skill taxonomy · ATS checks"),
    ("docsum-ai", "genai", "DocSum AI",
     ("Upload PDF/DOCX: get a summary, keywords, entities", "and ask questions about each document."),
     ["Gemini", "Flask", "Flask-Login", "SQLite"], "Map-reduce for long documents"),
    ("recipe-chatbot", "genai", "Recipe Chatbot",
     ("Conversational recipe search with diet, course and", "time filters, scaling and substitutions."),
     ["Flask", "TF-IDF", "TheMealDB", "Gemini"], "~4,200 recipes · retrieval-based"),

    ("drone-detection", "cv", "Drone Detection System",
     ("Fine-tuned YOLOv8n single-class detector for", "images and video; trained weights included."),
     ["YOLOv8", "PyTorch", "OpenCV", "Ultralytics"], "mAP@0.5 0.948 · ~28 FPS on video"),
    ("plate-recognition", "cv", "Number Plate Recognition",
     ("YOLOv8 plate detection plus EasyOCR/Tesseract", "reading on images, video and webcam."),
     ["YOLOv8", "EasyOCR", "OpenCV", "PyTorch"], "98.8% precision & recall @ IoU 0.5"),
    ("driver-monitoring", "cv", "Driver Monitoring System",
     ("Webcam drowsiness, yawn and distraction alerts", "from 478 face landmarks, with live analytics."),
     ["MediaPipe", "OpenCV", "Streamlit", "pytest"], "EAR/MAR + head pose · 57 tests"),

    ("churn", "ml", "Customer Churn Prediction",
     ("Churn probability and risk level from a web form,", "backed by a retrainable ML model."),
     ["XGBoost", "scikit-learn", "Flask", "Chart.js"], "Trained model included"),
    ("song-rec", "ml", "Song Recommendation System",
     ("Hybrid collaborative + content-based filtering", "with Spotify integration and listening analytics."),
     ["scikit-learn", "Flask", "Spotify API", "Bootstrap"], "Hybrid recommender"),
    ("economic-indicators", "ml", "Economic Indicators Dashboard",
     ("Compare GDP, inflation and unemployment across", "countries with interactive time-series."),
     ["Streamlit", "Plotly", "World Bank API", "Pandas"], "Live World Bank data"),
    ("data-viz-app", "ml", "Data Visualization App",
     ("Upload CSV/XLSX, preprocess, get chart", "recommendations and export your visuals."),
     ["Flask", "Plotly", "SQLite", "Pandas"], "5 chart types · 64 MB uploads"),
    ("f1-job-hunter", "ml", "F-1 Job Hunter",
     ("Pulls public job boards, filters for OPT-friendly", "roles and writes a daily Markdown digest."),
     ["Python", "Playwright", "SQLite", "Greenhouse"], "~9,500 postings scanned in ~80 s"),

    ("crm-tool", "web", "CRM Tool",
     ("Contacts, a Kanban deal pipeline, tasks and a", "live dashboard in one full-stack app."),
     ["FastAPI", "React 19", "Tailwind", "SQLAlchemy"], "REST API with pytest suite"),
    ("task-board", "web", "Real-time Task Board",
     ("Trello-style boards with drag-and-drop; every", "open window syncs instantly over WebSockets."),
     ["React", "Flask-SocketIO", "SQLAlchemy", "Tailwind"], "Moves persist and sync live"),
]


def card(idx: int, slug: str, cat: str, title: str, desc, chips, metric: str) -> str:
    label, col = CATS[cat]
    W, H = 440, 200
    # chips layout
    cx, chip_svg = 24, []
    for c in chips:
        w = len(c) * 6.6 + 18
        chip_svg.append(
            f'<rect x="{cx:.1f}" y="128" width="{w:.1f}" height="24" rx="12" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-opacity=".35"/>'
            f'<text class="chip" x="{cx + w / 2:.1f}" y="144" text-anchor="middle" fill="{col}">{escape(c)}</text>'
        )
        cx += w + 8
    delay = (idx % 6) * 0.7
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(title)} — {escape(desc[0] + ' ' + desc[1])}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#111827"/><stop offset="1" stop-color="#0b0f1a"/></linearGradient>
    <linearGradient id="bd" x1="0" y1="0" x2="{W}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{col}" stop-opacity=".15"/><stop offset=".5" stop-color="{col}"/><stop offset="1" stop-color="{col}" stop-opacity=".15"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-{W} 0;{W} 0" dur="5s" begin="{delay}s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <clipPath id="cp"><rect width="{W}" height="{H}" rx="16"/></clipPath>
    <radialGradient id="gl" cx="1" cy="0" r="1"><stop offset="0" stop-color="{col}" stop-opacity=".22"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>
  </defs>
  <style>
    .tag{{font:600 10.5px {MONO};letter-spacing:1.6px;fill:{col}}}
    .idx{{font:700 12px {MONO};fill:#ffffff;fill-opacity:.22}}
    .ttl{{font:700 20px {SANS};fill:#f3f6fb;letter-spacing:-.3px}}
    .dsc{{font:400 13px {SANS};fill:#9aa4b2}}
    .chip{{font:500 11px {MONO}}}
    .met{{font:600 12px {MONO};fill:#c9d1d9}}
  </style>
  <g clip-path="url(#cp)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#gl)"/>
    <rect x="-140" y="0" width="140" height="{H}" fill="url(#sh)" transform="skewX(-20)">
      <animate attributeName="x" values="-200;{W + 120}" dur="6s" begin="{delay}s" repeatCount="indefinite"/>
    </rect>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="15.5" fill="none" stroke="url(#bd)" stroke-width="1.6"/>
  <rect x="24" y="22" width="3" height="12" rx="1.5" fill="{col}"/>
  <text class="tag" x="34" y="32">{escape(label)}</text>
  <text class="idx" x="{W - 24}" y="32" text-anchor="end">{idx + 1:02d}</text>
  <text class="ttl" x="24" y="68">{escape(title)}</text>
  <text class="dsc" x="24" y="92">{escape(desc[0])}</text>
  <text class="dsc" x="24" y="110">{escape(desc[1])}</text>
  {''.join(chip_svg)}
  <path d="M24 166H{W - 24}" stroke="#ffffff" stroke-opacity=".08"/>
  <circle cx="30" cy="182" r="3.5" fill="{col}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>
  <text class="met" x="42" y="186">{escape(metric)}</text>
  <text class="met" x="{W - 24}" y="186" text-anchor="end" fill-opacity=".5" style="fill:{col}">view repo &#8594;</text>
</svg>'''


def main() -> None:
    write(ASSETS / "header.svg", header())
    write(ASSETS / "terminal.svg", terminal())
    write(ASSETS / "stats.svg", stats())
    write(ASSETS / "divider.svg", divider())
    for name, kicker, color in [
        ("about", "01 / ABOUT", CYAN),
        ("projects", "02 / PROJECTS", VIOLET),
        ("toolkit", "03 / TOOLKIT", GREEN),
        ("journey", "04 / JOURNEY", PINK),
        ("activity", "05 / ACTIVITY", CYAN),
        ("connect", "06 / CONNECT", VIOLET),
    ]:
        titles = {
            "about": "About me", "projects": "Things I've built", "toolkit": "Toolkit",
            "journey": "Education & experience", "activity": "GitHub activity", "connect": "Let's connect",
        }
        write(ASSETS / "sections" / f"{name}.svg", section_title(titles[name], kicker, color))
    for i, p in enumerate(PROJECTS):
        write(ASSETS / "cards" / f"{p[0]}.svg", card(i, *p))


if __name__ == "__main__":
    main()

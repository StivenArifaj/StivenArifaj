# Regenerates assets/*.svg. Usage: python3 scripts/build_assets.py assets
import random, os, sys
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
random.seed(7)
V, P, C, BG = "#A78BFA", "#FF6B9D", "#22D3EE", "#030014"
SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

def bg(w, h, uid):
    return f'''<defs>
  <radialGradient id="g1{uid}" cx="15%" cy="10%" r="60%"><stop offset="0" stop-color="{V}" stop-opacity=".35"/><stop offset="1" stop-color="{V}" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2{uid}" cx="90%" cy="100%" r="55%"><stop offset="0" stop-color="{P}" stop-opacity=".25"/><stop offset="1" stop-color="{P}" stop-opacity="0"/></radialGradient>
  <linearGradient id="bd{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{V}" stop-opacity=".7"/><stop offset=".5" stop-color="{V}" stop-opacity=".08"/><stop offset="1" stop-color="{P}" stop-opacity=".6"/></linearGradient>
  <pattern id="dots{uid}" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#fff" opacity=".07"/></pattern>
  <filter id="glow{uid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="{BG}"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="url(#dots{uid})"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="url(#g1{uid})"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="url(#g2{uid})"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="none" stroke="url(#bd{uid})" stroke-width="1.5"/>'''

# ---------- header: name + live neural net ----------
W, H = 1200, 380
layers = [3, 5, 5, 3]
xs = [770, 880, 990, 1100]
nodes = [[(xs[i], 190 + (j - (n - 1) / 2) * 62) for j in range(n)] for i, n in enumerate(layers)]
edges = "".join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>' for i in range(3) for a in nodes[i] for b in nodes[i + 1])
pulses = ""
for k in range(22):
    path = [random.choice(L) for L in nodes]
    d = "M" + " L".join(f"{x},{y:.0f}" for x, y in path)
    col = random.choice([V, P, C])
    pulses += f'<circle r="5.5" fill="{col}" filter="url(#glowh)" opacity="0"><animateMotion dur="2.6s" begin="{k*0.33:.2f}s" repeatCount="indefinite" path="{d}"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="2.6s" begin="{k*0.33:.2f}s" repeatCount="indefinite"/></circle>'
nodesvg = ""
for i, L in enumerate(nodes):
    for j, (x, y) in enumerate(L):
        b = f"{(i * 0.35 + j * 0.2) % 2.4:.2f}s"
        nodesvg += (f'<circle cx="{x}" cy="{y:.0f}" r="16" fill="{V}" opacity="0"><animate attributeName="opacity" values="0;.35;0" dur="2.4s" begin="{b}" repeatCount="indefinite"/><animate attributeName="r" values="10;20;10" dur="2.4s" begin="{b}" repeatCount="indefinite"/></circle>'
                    f'<circle cx="{x}" cy="{y:.0f}" r="9" fill="#0d0826" stroke="url(#nodeg)" stroke-width="2.5"/>')
chips, cx = "", 72
for t in ["AI Platforms", "Mobile Apps", "Systems"]:
    w = len(t) * 10.5 + 34
    chips += f'<rect x="{cx}" y="282" width="{w:.0f}" height="36" rx="18" fill="{V}" fill-opacity=".1" stroke="{V}" stroke-opacity=".45"/><text x="{cx + w/2:.0f}" y="306" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="600" fill="#DDD6FE">{t}</text>'
    cx += w + 12
header = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Stiven Arifaj, Junior AI Engineer at Datamax Albania">
<title>Stiven Arifaj | Junior AI Engineer @ Datamax Albania</title>
{bg(W, H, "h")}
<defs>
  <linearGradient id="name" x1="0" y1="0" x2="600" y2="0" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#F5F3FF"/><stop offset=".45" stop-color="{V}"/><stop offset="1" stop-color="{P}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-200 0;200 0;-200 0" dur="8s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="nodeg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{V}"/><stop offset="1" stop-color="{P}"/></linearGradient>
</defs>
<text x="72" y="104" font-family="{MONO}" font-size="20" fill="{V}">&gt; hello world, i'm<tspan fill="{P}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>_</tspan></text>
<text x="68" y="186" font-family="{SANS}" font-size="78" font-weight="800" letter-spacing="-1.5" fill="url(#name)">Stiven Arifaj</text>
<text x="72" y="240" font-family="{SANS}" font-size="28" font-weight="500" fill="#E2E8F0">Junior AI Engineer <tspan fill="{V}">@</tspan> Datamax Albania</text>
{chips}
<text x="1100" y="352" text-anchor="end" font-family="{MONO}" font-size="14" fill="#64748B">model.forward(ideas) → products</text>
<g stroke="{V}" stroke-opacity=".16" stroke-width="1">{edges}</g>
{pulses}
{nodesvg}
</svg>'''
open(f"{OUT}/header.svg", "w").write(header)

# ---------- terminal: typed whoami ----------
W, H, FS, CW, LH = 1000, 410, 19, 11.45, 31
script = [
    ("cmd", "whoami"),
    ("out", [("Stiven Arifaj", "#F5F3FF"), (" · Junior AI Engineer @ Datamax Albania · Tirana", "#94A3B8")]),
    ("cmd", "cat focus.txt"),
    ("out", [("→ ", P), ("AI platforms &amp; LLM agents that do real work", "#E2E8F0")]),
    ("out", [("→ ", P), ("Mobile apps people actually use", "#E2E8F0")]),
    ("out", [("→ ", P), ("Systems: backends, pipelines, the boring parts that matter", "#E2E8F0")]),
    ("cmd", "echo $STATUS"),
    ("out", [("learning fast, shipping faster ", C), ("🚀", C)]),
]
t, y, body, clips = 0.6, 108, "", ""
for idx, (kind, val) in enumerate(script):
    if kind == "cmd":
        n = len(val)
        vals = ";".join(f"{(2 + i) * CW + 4:.1f}" for i in range(n + 1))
        dur = n * 0.06
        clips += f'<clipPath id="c{idx}"><rect x="36" y="{y-24}" width="0" height="34"><animate attributeName="width" values="0;{vals}" calcMode="discrete" dur="{dur+0.06:.2f}s" begin="{t:.2f}s" fill="freeze"/></rect></clipPath>'
        body += f'<g clip-path="url(#c{idx})"><text x="40" y="{y}" font-family="{MONO}" font-size="{FS}"><tspan fill="{P}" font-weight="700">❯</tspan><tspan fill="#F5F3FF"> {val}</tspan></text></g>'
        t += dur + 0.35
    else:
        spans = "".join(f'<tspan fill="{c}">{s}</tspan>' for s, c in val)
        body += f'<text x="40" y="{y}" font-family="{MONO}" font-size="{FS}" opacity="0">{spans}<animate attributeName="opacity" to="1" dur=".01s" begin="{t:.2f}s" fill="freeze"/></text>'
        t += 0.18
        if idx + 1 < len(script) and script[idx + 1][0] == "cmd":
            y += 14; t += 0.4
    y += LH
body += f'<rect x="40" y="{y-20}" width="11" height="22" fill="{V}" opacity="0"><animate attributeName="opacity" values="0;1;0" dur="1s" begin="{t:.2f}s" repeatCount="indefinite"/></rect>'
term = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal: whoami. Stiven Arifaj, Junior AI Engineer at Datamax Albania. Focus: AI platforms and LLM agents, mobile apps, systems.">
<title>whoami: Stiven Arifaj</title>
{bg(W, H, "t")}
<defs>{clips}</defs>
<line x1="1" y1="52" x2="{W-1}" y2="52" stroke="#fff" stroke-opacity=".06"/>
<circle cx="32" cy="27" r="7" fill="#FF5F57"/><circle cx="56" cy="27" r="7" fill="#FEBC2E"/><circle cx="80" cy="27" r="7" fill="#28C840"/>
<text x="{W/2}" y="32" text-anchor="middle" font-family="{MONO}" font-size="14" fill="#64748B">stiven@datamax: ~</text>
{body}
</svg>'''
open(f"{OUT}/terminal.svg", "w").write(term)

# ---------- project cards ----------
cards = {
    "protai": ("ProtAI", "AI SECURITY", ["Security &amp; safety layer for AI agents: policy", "engine, tool gateway, injection defense, DLP."], ["Python", "LLM Agents", "AI Safety"], V),
    "mediflow": ("MediFlow", "MOBILE · AI", ["Privacy-first, AI-assisted medication manager", "for iOS &amp; Android: scan, schedule, remind."], ["Flutter", "Supabase", "ML Kit"], C),
    "fincity": ("Vale FinCity", "3RD · STARTUP CITY 7", ["Gamified financial literacy for teens: a virtual", "city, stock simulator and budgeting."], ["Flutter", "Dart", "Firebase"], P),
    "portfolio": ("stivenarifaj.com", "3D WEB", ["My portfolio: an immersive 3D site with", "WebGL scenes and scroll-driven motion."], ["Next.js", "Three.js", "GSAP"], "#FBBF24"),
}
for key, (name, tag, desc, tech, acc) in cards.items():
    W, H = 600, 230
    tw = len(tag) * 8.4 + 26
    chips, cx = "", 32
    for s in tech:
        w = len(s) * 9 + 26
        chips += f'<rect x="{cx}" y="172" width="{w:.0f}" height="30" rx="15" fill="{acc}" fill-opacity=".1" stroke="{acc}" stroke-opacity=".4"/><text x="{cx+w/2:.0f}" y="192" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{acc}">{s}</text>'
        cx += w + 10
    lines = "".join(f'<text x="32" y="{118 + i*26}" font-family="{SANS}" font-size="18" fill="#94A3B8">{l}</text>' for i, l in enumerate(desc))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{name}: {' '.join(desc)}">
<title>{name}</title>
{bg(W, H, key)}
<rect x="32" y="34" width="6" height="36" rx="3" fill="{acc}"><animate attributeName="opacity" values="1;.35;1" dur="2.5s" repeatCount="indefinite"/></rect>
<text x="52" y="64" font-family="{SANS}" font-size="30" font-weight="700" fill="#F5F3FF">{name}</text>
<rect x="{W-32-tw:.0f}" y="36" width="{tw:.0f}" height="28" rx="14" fill="{acc}" fill-opacity=".14"/>
<text x="{W-32-tw/2:.0f}" y="55" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="{acc}">{tag}</text>
{lines}
{chips}
<text x="{W-32}" y="196" text-anchor="end" font-family="{SANS}" font-size="22" fill="{acc}">↗</text>
</svg>'''
    open(f"{OUT}/card-{key}.svg", "w").write(svg)
print("ok")

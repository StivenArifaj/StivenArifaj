# Regenerates assets/*.svg. Usage: python3 scripts/build_assets.py assets
import math, os, random, sys
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
random.seed(11)

INK, PANEL, LINE, PAPER, MUTE, AMBER, TEAL = "#0A0C0F", "#0E1216", "#1E252D", "#E8E4DA", "#7D8790", "#E8A54B", "#6FA8A0"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

def frame(w, h):
    return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="{PANEL}" stroke="{LINE}"/>'

def mono(x, y, s, size=13, fill=MUTE, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'

# ---------- header: a training-run panel with a self-drawing learning curve ----------
W, H = 1200, 380
px0, px1, py0, py1 = 660, 1140, 92, 300          # plot box
def curve(offset, noise):
    pts = []
    for i in range(140):
        t = i / 139
        v = 0.06 + 0.86 * math.exp(-4.2 * t) + offset * (0.4 + t) + random.gauss(0, noise * (0.25 + math.exp(-2 * t)))
        pts.append((px0 + t * (px1 - px0), py1 - min(max(v, 0.01), 1) * (py1 - py0)))
    return pts
train, val = curve(0, 0.018), curve(0.035, 0.008)
def d(pts): return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
def length(pts): return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
LT, LV = length(train), length(val)
hx, hy = train[-1]

grid = "".join(f'<line x1="{px0}" y1="{py1 - f*(py1-py0):.0f}" x2="{px1}" y2="{py1 - f*(py1-py0):.0f}"/>' for f in (0, .25, .5, .75, 1))
grid += "".join(f'<line x1="{px0 + f*(px1-px0):.0f}" y1="{py0}" x2="{px0 + f*(px1-px0):.0f}" y2="{py1}"/>' for f in (0, .25, .5, .75, 1))
yl = "".join(mono(px0 - 10, py1 - f * (py1 - py0) + 4, f"{f:.1f}".rstrip("0").rstrip(".") if f else "0", 13, "#4A535C", "end") for f in (0, .5, 1))

header = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Stiven Arifaj, Junior AI engineer at Datamax Albania">
<title>Stiven Arifaj | Junior AI engineer at Datamax Albania</title>
<rect width="{W}" height="{H}" rx="10" fill="{INK}"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="none" stroke="{LINE}"/>
<line x1="0" y1="52" x2="{W}" y2="52" stroke="{LINE}"/>
{mono(40, 32, 'run / <tspan fill="' + PAPER + '">stiven-arifaj</tspan>', 16)}
<circle cx="262" cy="27" r="4" fill="{AMBER}"><animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle>
{mono(274, 32, "training", 16, AMBER)}
{mono(W-40, 32, "TIRANA  41.33°N 19.82°E", 15, MUTE, "end", 'letter-spacing="1.5"')}

<text x="38" y="178" font-family="{SANS}" font-size="68" font-weight="600" letter-spacing="-2" fill="{PAPER}">Stiven Arifaj</text>
<text x="40" y="224" font-family="{SANS}" font-size="24" fill="#B9B4AA">Junior AI engineer at Datamax Albania</text>
{mono(40, 268, 'AI platforms <tspan fill="' + AMBER + '">/</tspan> mobile apps <tspan fill="' + AMBER + '">/</tspan> systems', 16, MUTE)}
{mono(40, 340, 'epoch <tspan fill="' + PAPER + '">2026</tspan>   lr <tspan fill="' + PAPER + '">high</tspan>   batch <tspan fill="' + PAPER + '">ship daily</tspan>', 15, "#4A535C")}

{mono(px0, 78, "learning_curve", 15, MUTE)}
<line x1="{px1-170}" y1="74" x2="{px1-150}" y2="74" stroke="{AMBER}" stroke-width="2"/>{mono(px1-144, 78, "train", 14)}
<line x1="{px1-80}" y1="74" x2="{px1-60}" y2="74" stroke="{TEAL}" stroke-width="2" stroke-dasharray="4 3"/>{mono(px1, 78, "val", 14, MUTE, "end")}
<g stroke="#161B21" stroke-width="1">{grid}</g>
{yl}
{mono(px1, py1 + 22, "steps →", 13, "#4A535C", "end")}
<path d="{d(val)}" fill="none" stroke="{TEAL}" stroke-width="1.5" stroke-dasharray="4 3" opacity=".75"/>
<path d="{d(train)}" fill="none" stroke="{AMBER}" stroke-width="2.2" stroke-linejoin="round" stroke-dasharray="{LT:.0f}" stroke-dashoffset="{LT:.0f}">
  <animate attributeName="stroke-dashoffset" from="{LT:.0f}" to="0" dur="3.6s" begin=".3s" fill="freeze" calcMode="spline" keySplines=".3 0 .2 1" keyTimes="0;1"/>
</path>
<g opacity="0"><animate attributeName="opacity" to="1" dur=".3s" begin="3.9s" fill="freeze"/>
  <circle cx="{hx:.1f}" cy="{hy:.1f}" r="4" fill="{AMBER}"/>
  <circle cx="{hx:.1f}" cy="{hy:.1f}" r="4" fill="none" stroke="{AMBER}"><animate attributeName="r" values="4;14" dur="1.8s" begin="3.9s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="1.8s" begin="3.9s" repeatCount="indefinite"/></circle>
  {mono(hx - 12, hy - 14, "loss 0.042", 15, AMBER, "end")}
</g>
</svg>'''
open(f"{OUT}/header.svg", "w").write(header)

# ---------- terminal ----------
W, H, FS, CW, LH = 1000, 410, 19, 11.45, 31
script = [
    ("cmd", "whoami"),
    ("out", [("Stiven Arifaj", PAPER), (" · Junior AI engineer @ Datamax Albania · Tirana", MUTE)]),
    ("cmd", "cat focus.txt"),
    ("out", [("- ", AMBER), ("AI platforms &amp; LLM agents that do real work", PAPER)]),
    ("out", [("- ", AMBER), ("Mobile apps people actually use", PAPER)]),
    ("out", [("- ", AMBER), ("Systems: backends, pipelines, the boring parts that matter", PAPER)]),
    ("cmd", "echo $STATUS"),
    ("out", [("learning fast, shipping faster", AMBER)]),
]
t, y, body, clips = 0.6, 108, "", ""
for idx, (kind, val) in enumerate(script):
    if kind == "cmd":
        n = len(val)
        vals = ";".join(f"{(2 + i) * CW + 4:.1f}" for i in range(n + 1))
        dur = n * 0.06
        clips += f'<clipPath id="c{idx}"><rect x="36" y="{y-24}" width="0" height="34"><animate attributeName="width" values="0;{vals}" calcMode="discrete" dur="{dur+0.06:.2f}s" begin="{t:.2f}s" fill="freeze"/></rect></clipPath>'
        body += f'<g clip-path="url(#c{idx})"><text x="40" y="{y}" font-family="{MONO}" font-size="{FS}"><tspan fill="{AMBER}">$</tspan><tspan fill="{PAPER}"> {val}</tspan></text></g>'
        t += dur + 0.35
    else:
        spans = "".join(f'<tspan fill="{c}">{s}</tspan>' for s, c in val)
        body += f'<text x="40" y="{y}" font-family="{MONO}" font-size="{FS}" opacity="0">{spans}<animate attributeName="opacity" to="1" dur=".01s" begin="{t:.2f}s" fill="freeze"/></text>'
        t += 0.18
        if idx + 1 < len(script) and script[idx + 1][0] == "cmd":
            y += 14; t += 0.4
    y += LH
body += f'<rect x="40" y="{y-20}" width="11" height="22" fill="{AMBER}" opacity="0"><animate attributeName="opacity" values="0;1;0" dur="1s" begin="{t:.2f}s" repeatCount="indefinite"/></rect>'
term = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal: whoami. Stiven Arifaj, Junior AI engineer at Datamax Albania. Focus: AI platforms and LLM agents, mobile apps, systems.">
<title>whoami: Stiven Arifaj</title>
<rect width="{W}" height="{H}" rx="10" fill="{INK}"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="none" stroke="{LINE}"/>
<defs>{clips}</defs>
<line x1="0" y1="52" x2="{W}" y2="52" stroke="{LINE}"/>
<circle cx="32" cy="27" r="5" fill="#2A323B"/><circle cx="50" cy="27" r="5" fill="#2A323B"/><circle cx="68" cy="27" r="5" fill="#2A323B"/>
{mono(W/2, 32, "~/stiven — zsh", 13, MUTE, "middle")}
{body}
</svg>'''
open(f"{OUT}/terminal.svg", "w").write(term)

# ---------- project cards ----------
cards = {
    "protai": ("ProtAI", "AI SECURITY", ["Security &amp; safety layer for AI agents: policy", "engine, tool gateway, injection defense, DLP."], ["Python", "LLM agents", "AI safety"]),
    "mediflow": ("MediFlow", "MOBILE · HEALTH AI", ["Privacy-first, AI-assisted medication manager", "for iOS &amp; Android: scan, schedule, remind."], ["Flutter", "Supabase", "ML Kit"]),
    "fincity": ("Vale FinCity", "FINTECH · 3RD AT STARTUP CITY 7", ["Gamified financial literacy for teens: a virtual", "city, stock simulator and budgeting."], ["Flutter", "Dart", "Firebase"]),
    "portfolio": ("stivenarifaj.com", "3D WEB", ["My portfolio: an immersive 3D site with", "WebGL scenes and scroll-driven motion."], ["Next.js", "Three.js", "GSAP"]),
}
for key, (name, tag, desc, tech) in cards.items():
    W, H = 600, 230
    stack = f' <tspan fill="#3A434D">/</tspan> '.join(tech)
    lines = "".join(f'<text x="32" y="{132 + i*26}" font-family="{SANS}" font-size="17" fill="{MUTE}">{l}</text>' for i, l in enumerate(desc))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{name}: {' '.join(desc)}">
<title>{name}</title>
{frame(W, H)}
<line x1="32" y1="1" x2="88" y2="1" stroke="{AMBER}" stroke-width="2"/>
{mono(32, 46, tag, 12, AMBER, "start", 'letter-spacing="1.5"')}
<text x="{W-32}" y="50" text-anchor="end" font-family="{SANS}" font-size="20" fill="{MUTE}">↗</text>
<text x="31" y="92" font-family="{SANS}" font-size="30" font-weight="600" letter-spacing="-.5" fill="{PAPER}">{name}</text>
{lines}
{mono(32, 202, stack, 14, "#B9B4AA")}
</svg>'''
    open(f"{OUT}/card-{key}.svg", "w").write(svg)
print("ok")

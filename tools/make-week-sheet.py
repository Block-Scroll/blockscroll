"""Builds the one-page 'A week of a little less' roadmap as print-ready HTML.

A road winds down the sheet and the seven days float either side of it. Every
line is drawn twice with a little random wobble, the way a pen goes over a shape
twice on a tablet, but it stays real vector art, so the PDF is small and sharp.
"""
import base64, math, random, pathlib, re, urllib.request

HERE = pathlib.Path(__file__).parent
random.seed(20261224)                      # same drawing every run

W, H = 210, 297                            # A4 portrait, in millimetres

INK = "#23222b"
RED = "#d93c2b"
HILITE = "#ffd9a8"
ROAD = "#efebe2"
FAINT = "#b9b4ab"
PAPER = "#fcfaf6"


def fonts():
    """Caveat, from Google Fonts, fetched once. It is under the Open Font Licence,
    so it may be embedded in the PDF and handed on with it."""
    d = HERE / "fonts"
    d.mkdir(exist_ok=True)
    if all((d / f"caveat-{w}.ttf").exists() for w in (400, 600, 700)):
        return
    get = lambda u: urllib.request.urlopen(
        urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (Windows NT 6.1)"}), timeout=30).read()
    css = get("https://fonts.googleapis.com/css2?family=Caveat:wght@400..700").decode()
    for w, url in re.findall(r"font-weight: (\d+);\s*src: url\((https://[^)]+\.ttf)\)", css):
        (d / f"caveat-{w}.ttf").write_bytes(get(url))
        print(f"  fetched caveat-{w}.ttf")


fonts()


# ---- pen -------------------------------------------------------------------

def _wob(a):
    return random.uniform(-a, a)


def line(x1, y1, x2, y2, a=0.42):
    dx, dy = x2 - x1, y2 - y1
    s = min(1.0, math.hypot(dx, dy) / 55 + 0.45)
    a *= s
    return (f"M{x1+_wob(a/2):.2f},{y1+_wob(a/2):.2f} "
            f"C{x1+dx*.33+_wob(a):.2f},{y1+dy*.33+_wob(a):.2f} "
            f"{x1+dx*.67+_wob(a):.2f},{y1+dy*.67+_wob(a):.2f} "
            f"{x2+_wob(a/2):.2f},{y2+_wob(a/2):.2f}")


def smooth(pts, close=False):
    """Catmull-Rom through the points, written out as beziers."""
    p = list(pts)
    p = [p[-1]] + p + [p[0], p[1]] if close else [p[0]] + p + [p[-1]]
    d = f"M{p[1][0]:.2f},{p[1][1]:.2f}"
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        d += (f" C{p1[0]+(p2[0]-p0[0])/6:.2f},{p1[1]+(p2[1]-p0[1])/6:.2f}"
              f" {p2[0]-(p3[0]-p1[0])/6:.2f},{p2[1]-(p3[1]-p1[1])/6:.2f}"
              f" {p2[0]:.2f},{p2[1]:.2f}")
    return d + (" Z" if close else "")


def ring(cx, cy, r, a=0.3, n=15):
    """A circle drawn by hand: it starts late and closes past where it began."""
    t0, t1 = random.uniform(-0.3, 0.1), 2 * math.pi + random.uniform(0.15, 0.5)
    pts = [(cx + (r + _wob(a)) * math.cos(t0 + (t1 - t0) * i / n),
            cy + (r + _wob(a)) * math.sin(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]
    return smooth(pts)


def stroke(d, col=INK, w=0.42, op=1.0, dash=None, cap="round", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" '
            f'stroke-opacity="{op}" stroke-linecap="{cap}" stroke-linejoin="round"{extra}/>')


def twice(fn, col=INK, w=0.42):
    return stroke(fn(), col, w) + stroke(fn(), col, w * 0.78, 0.55)


# ---- the road --------------------------------------------------------------

TOP, BOT, MID, SWING, HALF = 70, 248, 105, 15.5, 6.0
STOPS = 7


def road_x(t):
    return MID + SWING * math.sin(-math.pi / 2 + 6 * math.pi * t)


def road_y(t):
    return TOP + (BOT - TOP) * t


def edges():
    """The two kerbs, found by stepping sideways from the centre line."""
    left, right, centre = [], [], []
    n, over = 240, 0.055
    for i in range(n + 1):
        t = -over + (1 + 2 * over) * i / n
        x, y = road_x(t), road_y(t)
        dx = SWING * 6 * math.pi * math.cos(-math.pi / 2 + 6 * math.pi * t)
        dy = BOT - TOP
        L = math.hypot(dx, dy)
        nx, ny = -dy / L, dx / L
        centre.append((x, y))
        left.append((x + nx * HALF, y + ny * HALF))
        right.append((x - nx * HALF, y - ny * HALF))
    return left, right, centre


# ---- the sheet -------------------------------------------------------------

DAYS = [
    ("Switch it on",      "Block Scroll shuts Reels, Shorts and TikTok the moment they open."),
    ("Watch the reach",   "Notice the pull when a feed closes. You needn't fight it yet."),
    ("Hand over one app", "Give the app you open without thinking to the App Blocker."),
    ("Rest on purpose",   "Take five minutes, chosen. Block Scroll starts again on its own."),
    ("Shut one website",  "The one that takes the evening goes in the Site Blocker."),
    ("See the week",      "The Habit Tracker shows where the hours actually went."),
    ("Keep what helped",  "Let the rest go. Next week starts a little lighter."),
]

svg, html = [], []
left, right, centre = edges()

# the road: a pale surface, two drawn kerbs, a dashed line down the middle
svg.append(stroke(smooth(left + right[::-1], close=True), "none", 0, 1, fill=ROAD))
svg.append(stroke(smooth(left), FAINT, 0.45, 0.95))
svg.append(stroke(smooth(right), FAINT, 0.45, 0.95))
svg.append(stroke(smooth(centre), "#ffffff", 0.95, 1, dash="3.6 4.6"))

# heading
svg.append(twice(lambda: line(20, 38.6, 120, 38.3, 0.5), RED, 0.9))
svg.append(stroke(line(20.5, 40.4, 107, 40.1, 0.6), RED, 0.5, 0.45))
html.append('<div class="t1">A week of a little less</div>')
html.append('<div class="t2">Seven days, one road, with Block Scroll</div>')

for i, (title, body) in enumerate(DAYS):
    t = i / (STOPS - 1)
    x, y = road_x(t), road_y(t)
    last = i == STOPS - 1
    col = RED if last else INK
    on_left = x < MID                      # road swung left, so the card sits right

    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="7.2" fill="{PAPER}"/>')
    svg.append(twice(lambda cx=x, cy=y: ring(cx, cy, 7.1, 0.32), col, 0.5))
    html.append(f'<div class="num{" r" if last else ""}" '
                f'style="left:{x-6.5:.2f}mm;top:{y-5.6:.2f}mm">{i+1}</div>')

    cx = 130 if on_left else 16
    html.append(f'<div class="dt{" r" if last else ""}" style="left:{cx}mm;top:{y-10.4:.2f}mm">{title}</div>')
    html.append(f'<div class="db" style="left:{cx}mm;top:{y-3.4:.2f}mm">{body}</div>')

    if last:
        svg.append(stroke(line(cx + 0.4, y - 7.4, cx + 36, y - 7.6, 0.4), HILITE, 6.2, 0.6))

# the end of the road, and the thought to leave on
html.append('<div class="note">Change takes a while, and an evening off is not a failure.</div>')

svg.append(stroke(line(20, 275.5, 190, 275.2, 0.5), FAINT, 0.4, 0.8))
html.append('<div class="f1">blockscroll.app</div>')
html.append('<div class="f2">Block Scroll for Android &middot; on Google Play</div>')


def font(w):
    b = base64.b64encode((HERE / "fonts" / f"caveat-{w}.ttf").read_bytes()).decode()
    return (f"@font-face{{font-family:Caveat;font-style:normal;font-weight:{w};"
            f"src:url(data:font/ttf;base64,{b}) format('truetype')}}")


(HERE / "roadmap.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>A week of a little less</title>
<style>
{''.join(font(w) for w in (400, 600, 700))}
@page {{ size: A4 portrait; margin: 0; }}
* {{ box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
html, body {{ margin: 0; padding: 0; }}
body {{ width: {W}mm; height: {H}mm; position: relative; overflow: hidden;
        background: {PAPER}; font-family: Caveat, cursive; color: {INK}; }}
svg {{ position: absolute; inset: 0; width: {W}mm; height: {H}mm; }}
div {{ position: absolute; }}
.t1 {{ left: 19mm; top: 19mm; font-size: 15.4mm; font-weight: 700; letter-spacing: .01em; line-height: 1; }}
.t2 {{ left: 20mm; top: 42.6mm; font-size: 6.4mm; font-weight: 400; color: #5d5950; }}
.num {{ width: 13mm; text-align: center; font-size: 7mm; font-weight: 700; }}
.num.r {{ color: {RED}; }}
.dt {{ width: 64mm; font-size: 6.4mm; font-weight: 700; line-height: 1; }}
.dt.r {{ color: {RED}; }}
.db {{ width: 64mm; font-size: 4.75mm; font-weight: 400; line-height: 1.2; color: #4a463f; }}
.note {{ left: 0; top: 261mm; width: {W}mm; text-align: center; font-size: 6mm;
         font-weight: 600; color: {RED}; }}
.f1 {{ left: 20mm; top: 278mm; font-size: 5.6mm; font-weight: 700; }}
.f2 {{ left: 20mm; top: 284.4mm; font-size: 4.2mm; font-weight: 400; color: #6d685f; }}
</style></head><body>
<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{''.join(svg)}</svg>
{''.join(html)}
</body></html>""", encoding="utf-8")
print("roadmap.html written")

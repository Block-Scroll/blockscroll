"""Builds the one-page 'A week of a little less' roadmap as print-ready HTML.

Every line is drawn twice with a little random wobble, the way a pen goes over a
shape twice on an iPad. It stays real vector art, so the PDF is small and sharp.
"""
import base64, math, random, pathlib, re, urllib.request

HERE = pathlib.Path(__file__).parent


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
random.seed(20261222)                      # same drawing every run

MM = 1                                     # the SVG works in millimetres
W, H = 210, 297                            # A4 portrait

INK = "#23222b"
RED = "#d93c2b"
HILITE = "#ffd9a8"
FAINT = "#b9b4ab"


# ---- pen -------------------------------------------------------------------

def _wob(a):
    return random.uniform(-a, a)


def line(x1, y1, x2, y2, a=0.42):
    """One pen stroke from A to B, bowed slightly off true."""
    dx, dy = x2 - x1, y2 - y1
    s = min(1.0, math.hypot(dx, dy) / 55 + 0.45)
    a *= s
    return (f"M{x1+_wob(a/2):.2f},{y1+_wob(a/2):.2f} "
            f"C{x1+dx*.33+_wob(a):.2f},{y1+dy*.33+_wob(a):.2f} "
            f"{x1+dx*.67+_wob(a):.2f},{y1+dy*.67+_wob(a):.2f} "
            f"{x2+_wob(a/2):.2f},{y2+_wob(a/2):.2f}")


def _smooth(pts, close=False):
    """Catmull-Rom through the points, written out as beziers."""
    p = list(pts)
    if close:
        p = [p[-1]] + p + [p[0], p[1]]
    else:
        p = [p[0]] + p + [p[-1]]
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
    return _smooth(pts)


def box(x, y, w, h, a=0.4, over=0.7):
    """Four strokes that overshoot at the corners, like a quick sketched frame."""
    o = lambda: random.uniform(0, over)
    return [line(x - o(), y, x + w + o(), y, a), line(x + w, y - o(), x + w, y + h + o(), a),
            line(x + w + o(), y + h, x - o(), y + h, a), line(x, y + h + o(), x, y - o(), a)]


def wave(x1, y1, x2, y2, amp=1.1, n=9):
    """A loose freehand curve: used for the spine running down the page."""
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append((x1 + (x2 - x1) * t + math.sin(t * math.pi * 2.1) * amp + _wob(.3),
                    y1 + (y2 - y1) * t + _wob(.3)))
    return _smooth(pts)


def stroke(d, col=INK, w=0.42, op=1.0, dash=None, cap="round"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:.2f}" '
            f'stroke-opacity="{op}" stroke-linecap="{cap}" stroke-linejoin="round"{extra}/>')


def twice(d_fn, col=INK, w=0.42):
    """A shape gone over twice, the second pass lighter."""
    return stroke(d_fn(), col, w) + stroke(d_fn(), col, w * 0.78, 0.55)


# ---- the sheet -------------------------------------------------------------

DAYS = [
    ("Turn it on",
     "Install Block Scroll and switch it on in Accessibility. Leave the four feeds blocked."),
    ("Notice the reach",
     "When a feed closes, notice what you were reaching for. You don't have to do anything yet."),
    ("Choose one app",
     "Add the app you open without deciding to. One is plenty for now."),
    ("Take a break on purpose",
     "Use a five minute break deliberately. Watching on purpose feels different from drifting."),
    ("Close one website",
     "Put the site that takes your evening into the Site Blocker. Just the one."),
    ("Look back",
     "Where did this week actually go? The Habit Tracker adds it up for you on Premium."),
    ("Keep what worked",
     "Turn off what didn't help, keep what did. Next week is the same week, a little lighter."),
]

svg, html = [], []

# --- heading
svg.append(twice(lambda: line(20, 38.6, 120, 38.3, 0.5), RED, 0.9))
svg.append(stroke(line(20.5, 40.4, 107, 40.1, 0.6), RED, 0.5, 0.45))
html.append('<div class="t1">A week of a little less</div>')
html.append('<div class="t2">Seven small steps with Block Scroll</div>')

# a tick box for the whole week, top right
svg += [stroke(d, INK, 0.45) for d in box(176, 24, 13, 13, 0.45)]
html.append('<div class="wk">week<br>done</div>')

# --- the spine the days hang from
svg.append(stroke(wave(30, 57, 30, 240, 1.3), FAINT, 0.5, 0.85, dash="2.6 3.4"))

TOP, STEP = 64, 28.6
for i, (title, body) in enumerate(DAYS):
    y = TOP + i * STEP
    last = i == len(DAYS) - 1
    col = RED if last else INK

    svg.append(f'<circle cx="30" cy="{y:.2f}" r="6.1" fill="#fcfaf6"/>')
    svg.append(twice(lambda cy=y, c=col: ring(30, cy, 6.2, 0.33), col, 0.48))
    html.append(f'<div class="num{" r" if last else ""}" style="top:{y-5.4:.2f}mm">{i+1}</div>')

    svg += [stroke(d, INK, 0.4, 0.9) for d in box(176, y - 4.6, 9.2, 9.2, 0.38, 0.55)]
    html.append(f'<div class="dt" style="top:{y-7.6:.2f}mm">{title}</div>')
    html.append(f'<div class="db" style="top:{y-1.3:.2f}mm">{body}</div>')

    if last:   # highlighter swept under the last line
        svg.append(stroke(line(43.4, y - 3.5, 101, y - 3.7, 0.4), HILITE, 6.4, 0.6, cap="round"))

# --- the closing note, with an arrow up to day seven
svg.append(stroke(_smooth([(50, 258.5), (39.5, 255), (35.5, 250.5), (30.8, 244.2)]), RED, 0.5, 0.9))
svg.append(stroke(line(30.8, 244.2, 34.4, 247.9, 0.25), RED, 0.5, 0.9))
svg.append(stroke(line(30.8, 244.2, 29.4, 249.6, 0.25), RED, 0.5, 0.9))
html.append('<div class="note">Change takes a while, and an evening off is not a failure.</div>')

# --- foot
svg.append(stroke(line(20, 275.5, 190, 275.2, 0.5), FAINT, 0.4, 0.8))
html.append('<div class="f1">blockscroll.app</div>')
html.append('<div class="f2">Free on Google Play &middot; Android &middot; print it, or tick it on your phone</div>')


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
        background: #fcfaf6; font-family: Caveat, cursive; color: {INK}; }}
svg {{ position: absolute; inset: 0; width: {W}mm; height: {H}mm; }}
div {{ position: absolute; }}
.t1 {{ left: 19mm; top: 19mm; font-size: 15.4mm; font-weight: 700; letter-spacing: .01em; line-height: 1; }}
.t2 {{ left: 20mm; top: 42.6mm; font-size: 6.4mm; font-weight: 400; color: #5d5950; }}
.wk {{ left: 176mm; top: 25.6mm; width: 13mm; text-align: center; font-size: 3.5mm;
       font-weight: 600; line-height: 1.12; color: #6d685f; }}
.num {{ left: 23.8mm; width: 12.4mm; text-align: center; font-size: 6.6mm; font-weight: 700; }}
.num.r {{ color: {RED}; }}
.dt {{ left: 42.5mm; width: 130mm; font-size: 7mm; font-weight: 700; line-height: 1; }}
.db {{ left: 43mm; width: 129mm; font-size: 5.3mm; font-weight: 400; line-height: 1.22; color: #4a463f; }}
.note {{ left: 52mm; top: 254mm; font-size: 6.2mm; font-weight: 600; color: {RED}; }}
.f1 {{ left: 20mm; top: 278mm; font-size: 5.6mm; font-weight: 700; }}
.f2 {{ left: 20mm; top: 284.4mm; font-size: 4.2mm; font-weight: 400; color: #6d685f; }}
</style></head><body>
<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{''.join(svg)}</svg>
{''.join(html)}
</body></html>""", encoding="utf-8")
print("roadmap.html written")

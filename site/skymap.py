"""The map of the sky for the page. Used by build.py. Stars: Bright Star Catalogue, 5th edition (source/stars.csv: ra, dec, magnitude).
Hammer projection: equal areas stay equal. East is left, as we see it from the ground. Middle: right ascension 180."""
import csv, html, math, pathlib, random
R = 176.0                       # units; one degree in the middle is R*pi/180 = 3.07 units
CX, CY = 520, 262
STARS = [tuple(map(float, r)) for r in csv.reader((pathlib.Path(__file__).parent / 'source/stars.csv').open())]
def xy(ra, dec, mid=180):
    l, b = math.radians((ra - mid + 180) % 360 - 180), math.radians(dec)
    k = math.sqrt(2 / (1 + math.cos(b) * math.cos(l / 2)))
    return CX - R * 2 * k * math.cos(b) * math.sin(l / 2), CY - R * k * math.sin(b)
def path(pts): return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
def edge(side): return [xy(180 + side * 179.999, d) for d in range(-90, 91, 3)]
SIZES = ((-9, 1.5, 6.2), (1.5, 2.5, 4.6), (2.5, 3.5, 3.4), (3.5, 4.5, 2.3), (4.5, 5.51, 1.5))
def dots(proj, keep=lambda x, y: True, grow=1):
    out = ''
    for lo, hi, w in SIZES:
        p = [proj(r, d) for r, d, m in STARS if lo <= m < hi]
        p = [q for q in p if q and keep(*q)]
        out += f'<path stroke-width="{w * grow:.1f}" d="' + ''.join(f'M{x:.0f} {y:.0f}h0' for x, y in p) + '"/>'
    return f'<g class="st" fill="none" stroke="#f4f1e4" stroke-linecap="round">{out}</g>'
def milky():
    """The middle line of the Milky Way: galactic latitude 0, J2000."""
    a0, d0, l0 = math.radians(192.85948), math.radians(27.12825), math.radians(122.93192)
    seg, segs, last = [], [], None
    for i in range(0, 361, 2):
        l = math.radians(i)
        d = math.asin(math.cos(d0) * math.cos(l0 - l))
        a = a0 + math.atan2(math.sin(l0 - l), -math.sin(d0) * math.cos(l0 - l))
        p = xy(math.degrees(a) % 360, math.degrees(d))
        if last and abs(p[0] - last[0]) > 200: segs.append(seg); seg = []
        seg.append(p); last = p
    return ''.join(path(s) for s in segs + [seg] if len(s) > 1)
def area(x): return math.pi * x['size'] ** 2 if x['shape'] == 'circle' else x['size'] ** 2
def share(looks): return 4 * math.pi * (180 / math.pi) ** 2 / sum(map(area, looks))   # the sky is this many times larger
def where(x): return tuple(map(float, x['place'].split()))
SIDES = {'r': (21, 0, '.36em', 'start'), 'l': (-21, 0, '.36em', 'end'), 'b': (0, 20, '.74em', 'middle'), 'a': (0, -20, '0', 'middle'),
         'rb': (15, 12, '.74em', 'start'), 'lb': (-15, 12, '.74em', 'end'), 'ra': (15, -12, '0', 'start'), 'la': (-15, -12, '0', 'end')}   # where a number stands beside its ring, the best first
def box(x, y, side, text, size, wide=.56):
    """The space a number takes, a little too large."""
    dx, dy, em, anchor = SIDES[side]; w, h = len(text) * wide * size, .74 * size
    x0 = x + dx - {'start': 0, 'end': w, 'middle': w / 2}[anchor]; y0 = y + dy - {'.36em': h / 2, '.74em': 0, '0': h}[em]; return x0, y0, x0 + w, y0 + h
def meet(a, b, air=2): return a[0] < b[2] + air and b[0] < a[2] + air and a[1] < b[3] + air and b[1] < a[3] + air
def places(spots, texts, fixed, wish=()):
    """Finds a side for each number, so that it touches no other number, ring or degree. fixed: the degrees of a wide window. wish: the degrees of a phone, kept free where that is possible.
    52 and 34 are the sizes of the numbers in style.css (phone, tablet); a smaller letter needs less space at the same side."""
    B = [{s: box(x, y, s, t, 52) for s in SIDES} for (x, y), t in zip(spots, texts)]; ring = [(x - 16, y - 16, x + 16, y + 16) for x, y in spots]; n = range(len(spots))
    own = [{s: k + 20 * sum(meet(b, f) for f in wish) + 1000 * (b[0] < 0 or b[2] > 1040 or b[1] < 0 or b[3] > 524) + 100 * sum(meet(b, ring[j], 0) for j in n if j != i) + 100 * sum(meet(box(*spots[i], s, texts[i], 34), f) for f in fixed) for k, (s, b) in enumerate(B[i].items())} for i in n]
    cost = lambda now, i, s: own[i][s] + 100 * sum(meet(B[i][s], B[j][now[j]]) for j in n if j != i)
    best, dice = None, random.Random(1)   # the same map each time
    for go in range(60):
        now = [dice.choice(list(SIDES)) if go else 'r' for _ in n]; old = None
        while now != old:
            old = now[:]
            for i in n: s = min(SIDES, key=lambda s: cost(now, i, s)); now[i] = s if cost(now, i, s) < cost(now, i, now[i]) else now[i]
        c = sum(cost(now, i, now[i]) for i in n)
        if best is None or c < best[0]: best = c, now
    bad = [texts[i] for i in n if cost(best[1], i, best[1][i]) >= 100]; assert not bad, f'these numbers on the map touch something: {bad}'
    return best[1]
BELOW, ABOVE = (14, 54), (-50, -10)
def degree(ra, up, down): x, w = xy(ra, 0)[0], 46 * .5 * (len(str(ra)) + .7) / 2; return x - w, CY + up, x + w, CY + down
def sky(looks):
    grid = ''.join(path([xy(ra, d) for d in range(-90, 91, 5)]) for ra in range(15, 360, 15)) + ''.join(path([xy(.001 + a * 359.998 / 72, d) for a in range(73)]) for d in range(-75, 90, 15))
    rim = path(edge(1) + edge(-1)[::-1]) + 'Z'
    marks = ''
    spots = [xy(*where(x)) for x in looks]
    ringed = [(x - 17, y - 17, x + 17, y + 17) for x, y in spots]; high = lambda x, y: (x - 26, y - 28, x + 26, y - 2)
    lats = [(d, *next(p for ra in (240, 225, 210, 195, 255, 165) for p in [xy(ra, d)] if not any(meet(high(*p), b) for b in ringed))) for d in (-60, -30, 30, 60)]   # the degrees north and south, where no ring stands
    side = places(spots, [str(x['look']) for x in looks], [high(x, y) for _, x, y in lats], [degree(ra, *BELOW) for ra in (60, 180)])
    taken = [box(*spots[i], side[i], str(x['look']), 52) for i, x in enumerate(looks)] + ringed
    for i, x in enumerate(looks):
        px, py = xy(*where(x)); hit = max(40, min([86] + [math.dist((px, py), q) / 2 for q in spots if q != (px, py)]))   # as large as a finger, without covering the next look
        r = (x['size'] if x['shape'] == 'circle' else x['size'] / 2) * R * math.pi / 180
        dx, sy, dy, anchor = SIDES[side[i]]; ty = py + sy
        marks += (f'<a href="looks/{x["look"]}.html" aria-label="Look {x["look"]}: {html.escape(x["title"])}"><circle class="hit" fill="none" pointer-events="all" cx="{px:.1f}" cy="{py:.1f}" r="{hit:.0f}"/><circle class="ring" fill="none" stroke="#ffd25e" stroke-width="2.5" cx="{px:.1f}" cy="{py:.1f}" r="15"/>'
                  f'<circle class="true" fill="#ffd25e" cx="{px:.1f}" cy="{py:.1f}" r="{r:.2f}"/><text class="no" fill="#ffd25e" font-size="28" x="{px + dx:.1f}" y="{ty:.1f}" dy="{dy}" text-anchor="{anchor}">{x["look"]}</text></a>')
    lab = ''
    for near_ in ((60, 45, 75, 90), (180, 165, 195, 150, 210), (300, 285, 315, 270, 330)):   # one of these lines, below the equator or above it, where nothing else stands
        free = [(ra, dy) for ra in near_ for at, dy in ((BELOW, '1.1em'), (ABOVE, '-.35em')) if not any(meet(degree(ra, *at), b) for b in taken)]
        if free: ra, dy = free[0]; lab += f'<text class="deg" fill="#b9c9ea" font-size="17" x="{xy(ra, 0)[0]:.0f}" y="{CY}" dy="{dy}" text-anchor="middle">{ra}°</text>'
    lab += ''.join(f'<text class="deg lat" fill="#b9c9ea" font-size="17" x="{x:.0f}" y="{y:.0f}" dy="-.3em" text-anchor="middle">{f"{d:+d}".replace("-", "−")}°</text>' for d, x, y in lats)
    return (f'<svg class="map" viewBox="0 0 1040 524" role="group" aria-label="Map of the whole sky with a grid and the {len(looks)} places we looked at"><clipPath id="oval"><path d="{rim}"/></clipPath><path class="sky" fill="#0b1540" d="{rim}"/><path class="grid" fill="none" stroke="#33508c" d="{grid}"/>'
            f'<g clip-path="url(#oval)"><path class="way w1" fill="none" stroke="#8fa4ea" stroke-width="46" opacity=".13" d="{(w := milky())}"/><path class="way w2" fill="none" stroke="#8fa4ea" stroke-width="20" opacity=".17" d="{w}"/></g>{dots(xy)}<path class="rim" fill="none" stroke="#7fa6c9" stroke-width="2.5" d="{rim}"/>{lab}{marks}</svg>')
NAMES = (('Betelgeuse', 88.79, 7.41, 'end'), ('Bellatrix', 81.28, 6.35, 'start'), ('Belt of Orion', 84.05, -1.2, 'end'), ('Rigel', 78.63, -8.2, 'start'))
def near(x, half=16):
    """One look in its true size, with the stars around it. Gnomonic projection; the page is 2*half degrees wide in the middle."""
    ra0, d0 = map(math.radians, where(x)); W = 1040; H = 860; Y0 = 230; k = W / 2 / math.tan(math.radians(half))
    def g(ra, dec):
        a, d = math.radians(ra), math.radians(dec); c = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(a - ra0)
        if c < .5: return None
        return W / 2 - k * math.cos(d) * math.sin(a - ra0) / c, Y0 - k * (math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(a - ra0)) / c
    keep = lambda X, Y: 0 < X < W and 0 < Y < H
    r0, r1 = round(math.degrees(ra0) / 5) * 5, round(math.degrees(d0) / 5) * 5
    lines = [[g(r0 + i, d) for d in range(r1 - 30, r1 + 16)] for i in range(-25, 26, 5)] + [[g(r0 + i, d) for i in range(-25, 26)] for d in range(r1 - 30, r1 + 16, 5)]
    names = ''.join(f'<text class="deg" fill="#b9c9ea" font-size="17" x="{g(a, d)[0] + (18 if t == "start" else -18):.0f}" y="{g(a, d)[1]:.0f}" dy=".36em" text-anchor="{t}">{n}</text>' for n, a, d, t in NAMES)
    r = k * math.tan(math.radians(x['size'] if x['shape'] == 'circle' else x['size'] / 2))
    return (f'<svg class="map near" viewBox="0 0 {W} {H}" role="img" aria-label="Look {x["look"]} in its true size: a small gold circle above the star Bellatrix in Orion">'
            f'<rect class="sky" fill="#0b1540" width="{W}" height="{H}"/><path class="grid" fill="none" stroke="#33508c" d="{"".join(map(path, lines))}"/>{dots(g, keep, 2)}<circle class="ring" fill="none" stroke="#ffd25e" stroke-width="2.5" cx="{W / 2}" cy="{Y0}" r="{r:.1f}"/>{names}'
            f'<text class="no" fill="#ffd25e" font-size="28" x="{W / 2 + r + 10:.0f}" y="{Y0}" dy=".36em">look {x["look"]}</text></svg>')

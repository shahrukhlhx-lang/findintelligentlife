"""Draws the evidence figures for looks 1 to 5 and writes the numbers behind them.

    python trials/random/figures.py            all looks
    python trials/random/figures.py 3 1        only looks 3 and 1
    python trials/random/figures.py links      opens every public address once and notes the answer in index.json

Needs numpy, scipy, astropy, matplotlib, pillow (and brotli, or the fonts of the page are replaced by a standard one).
Every plot is drawn from a CSV in site/looks/evidence/look-0N/. If the downloaded archive data are in data/random/,
the CSV is made again from them first; without them the CSV that is already there is used. The pictures of the sky
always need the plates; plate() names the public address of each one.
Nothing is smoothed. Where numbers are averaged or left out, the figure, its caption or the CSV says so.
"""
import csv, datetime, glob, io, json, os, sys, tempfile, time, urllib.parse, urllib.request, warnings
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from PIL import Image
warnings.filterwarnings('ignore')

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
RAW = os.path.join(ROOT, 'data', 'random')
OUT = os.path.join(ROOT, 'site', 'looks', 'evidence')
DAY = '30 December 2026'
BG, CHALK, GOLD, LINE, SOFT = '#0a1f2b', '#f6f9f5', '#ffd25e', '#5d8b9a', '#8fb7cb'
INDEX = []

# ---------------------------------------------------------------- style
def fonts():
    """The page's own font, with figures of equal height; else matplotlib's standard font."""
    try:
        from fontTools.ttLib import TTFont
        for w in (400, 700):
            f = TTFont(os.path.join(ROOT, 'site', 'public', 'fonts', f'alegreya-sans-{w}.woff2')); f.flavor = None
            for t in f['cmap'].tables:
                for c, g in list(t.cmap.items()):
                    if 0x30 <= c <= 0x39 and g + '.tf' in f.getGlyphOrder(): t.cmap[c] = g + '.tf'
            for n in f['name'].names:
                if n.nameID in (1, 16): n.string = 'FilSans'
            f['OS/2'].usWeightClass = w
            p = os.path.join(tempfile.mkdtemp(), f'fil{w}.ttf'); f.save(p)
            e = fm.FontEntry(fname=p, name='FilSans', style='normal', variant='normal', weight=w, stretch='normal', size='scalable')
            fm.fontManager.ttflist.append(e)
        return ['FilSans', 'DejaVu Sans']
    except Exception as err:
        print('page font not used:', err); return ['DejaVu Sans']

plt.rcParams.update({
    'font.family': fonts(), 'font.size': 9.2, 'text.color': CHALK, 'axes.labelcolor': CHALK, 'axes.edgecolor': LINE,
    'axes.facecolor': BG, 'figure.facecolor': BG, 'savefig.facecolor': BG, 'xtick.color': LINE, 'ytick.color': LINE,
    'xtick.labelcolor': CHALK, 'ytick.labelcolor': CHALK, 'axes.spines.top': False, 'axes.spines.right': False,
    'axes.linewidth': .8, 'lines.linewidth': 1, 'svg.fonttype': 'path', 'svg.hashsalt': 'fil', 'axes.unicode_minus': True,
    'xtick.labelsize': 8.6, 'ytick.labelsize': 8.6, 'path.simplify': False})

def panels(heights, top=20, gap=63, bottom=44, left=56, right=14, share=()):
    """Panels under each other. All measures in units of the page: the figure is 320 wide."""
    n = len(heights); H = top + sum(heights) + gap * (n - 1) + bottom
    f = plt.figure(figsize=(3.2, H / 100)); A = []; y = H - top
    for i, h in enumerate(heights):
        y -= h; A.append(f.add_axes([left / 320, y / H, (320 - left - right) / 320, h / H])); y -= gap
    return f, A

def head(a, t, x=None):
    """Heading over a panel, starting at the left edge of the figure."""
    b = a.get_position(); f = a.figure; H = f.get_figheight() * 100
    f.text((6 / 320) if x is None else x, b.y1 + 6 / H, t, weight=700, size=9.4, va='bottom', ha='left')

def pts(a, x, y, e=None, c=SOFT, m='o', s=2.4, label=None, fill=True, z=2, alpha=1):
    a.errorbar(x, y, yerr=e, fmt=m, ms=s, mfc=c if fill else 'none', mec=c, mew=.7, ecolor=c, elinewidth=.6, capsize=0, label=label, zorder=z, alpha=alpha, ls='none')

def legend(a, **k):
    k = {'loc': 'best', **k}
    l = a.legend(frameon=True, facecolor=BG, edgecolor='none', framealpha=.85, fontsize=8.4, handletextpad=.3, borderpad=.2, labelspacing=.25, **k)
    return l

def year(mjd): return 2000 + (np.asarray(mjd, float) - 51544.5) / 365.25
def cal(mjd, day=False):
    """Calendar date of an MJD, not a rounded decimal year."""
    d = datetime.date(1858, 11, 17) + datetime.timedelta(days=float(mjd)); return f'{d.day} {d:%B %Y}' if day else f'{d:%b %Y}'
def gaia_mjd(t): return np.asarray(t, float) + 55197.0          # Gaia time is days after JD 2455197.5
def years(a, x0, x1, step=1):
    a.set_xlim(x0, x1); a.set_xticks(np.arange(np.ceil(x0), x1, step)); a.set_xlabel('Year')

def save(f, look, name, photo=False):
    d = os.path.join(OUT, f'look-{look:02d}'); os.makedirs(d, exist_ok=True)
    for x in ('svg', 'webp'):
        p = os.path.join(d, f'{name}.{x}')
        if os.path.exists(p): os.remove(p)
    # Line drawings were svg until 31 December 2026: there bold and normal letters of the page font share their names and get mixed. Now lossless webp.
    b = io.BytesIO(); f.savefig(b, format='png', dpi=300); im = Image.open(b).convert('RGB'); fn = f'{name}.webp'
    if photo:
        for q in (84, 76, 68, 60, 50, 40):
            if q < 60 and im.width > 720: im = im.resize((720, round(im.height * .75)), Image.LANCZOS)
            im.save(os.path.join(d, fn), quality=q, method=6)
            if os.path.getsize(os.path.join(d, fn)) < 150000: break
    else: im.save(os.path.join(d, fn), lossless=True, method=6)
    plt.close(f); return fn, im.width, im.height

# ---------------------------------------------------------------- numbers
def table(look, name, make=None):
    """Writes the numbers (if the raw data are here) and gives them back as read from the CSV."""
    p = os.path.join(OUT, f'look-{look:02d}', f'{name}.csv'); os.makedirs(os.path.dirname(p), exist_ok=True)
    if make and os.path.isdir(RAW):
        h, rows = make()
        with open(p, 'w', newline='') as o: w = csv.writer(o, lineterminator='\n'); w.writerow(h); w.writerows(rows)
    r = list(csv.DictReader(open(p))); d = {}
    for k in r[0]:
        v = [x[k] for x in r]
        try: d[k] = np.array([float(x) if x != '' else np.nan for x in v])
        except ValueError: d[k] = np.array(v)
    return d

def raw(p):
    return list(csv.DictReader(open(os.path.join(RAW, p))))

def gaia_curve(pattern, sid):
    """Gaia DR4 brightness in the G band for one source: time, flux, error of the flux (electrons per second)."""
    for p in sorted(glob.glob(os.path.join(RAW, pattern))):
        z = np.load(p); m = z['sid'] == int(sid)
        if m.any():
            t, f, e = z['t'][m], z['f'][m], z['e'][m]; k = np.isfinite(t) & np.isfinite(f) & np.isfinite(e) & (f > 0); j = np.argsort(t[k])
            return t[k][j], f[k][j], e[k][j]
    raise SystemExit(f'no Gaia curve for {sid}')

def scan_angle(fn, t, ra, de):
    """Direction in which Gaia passed over the place at each time (Gaia DR4 commanded_scan_law), degrees from north to east."""
    r = raw(fn); T, A, R, D = (np.array([float(x[k + f]) for f in '12' for x in r]) for k in ('bjd_fov', 'scan_angle_fov', 'ra_fov', 'dec_fov'))
    s = np.hypot((R - ra) * np.cos(np.radians(de)), D - de); o = []
    for x in t:
        m = np.flatnonzero((abs(T - x) < .03) & (s < .6)); o.append(A[m[s[m].argmin()]] % 180 if len(m) else np.nan)
    return np.array(o)

def ztf(p, band=None, good=True):
    return [x for x in raw(p) if (band is None or x['filtercode'] == band) and (not good or int(x['catflags']) == 0)]

# ---------------------------------------------------------------- pictures of the sky
PLATES = {  # name: file, address
    'blue 1976': ('s3/stsci_poss2ukstu_blue.gif', 'https://archive.stsci.edu/cgi-bin/dss_search?v=poss2ukstu_blue&r=211.9296&d=-46.6585&e=J2000&h=60&w=60&f=fits'),
    'infrared 1982': ('s3/stsci_poss2ukstu_ir.gif', 'https://archive.stsci.edu/cgi-bin/dss_search?v=poss2ukstu_ir&r=211.9296&d=-46.6585&e=J2000&h=60&w=60&f=fits'),
    'red 1993': ('s3/stsci_poss2ukstu_red.gif', 'https://archive.stsci.edu/cgi-bin/dss_search?v=poss2ukstu_red&r=211.9296&d=-46.6585&e=J2000&h=60&w=60&f=fits'),
    'red 1955': ('ev/poss1_red_10.fits', 'https://archive.stsci.edu/cgi-bin/dss_search?v=poss1_red&r=184.5204&d=40.1603&e=J2000&h=10&w=10&f=fits'),
    'red 1989': ('ev/poss2ukstu_red_10.fits', 'https://archive.stsci.edu/cgi-bin/dss_search?v=poss2ukstu_red&r=184.5204&d=40.1603&e=J2000&h=10&w=10&f=fits')}
_P = {}
def plate(k):
    from astropy.io import fits; from astropy.wcs import WCS
    if k not in _P: h = fits.open(os.path.join(RAW, PLATES[k][0]))[0]; _P[k] = (h.data.astype(float), WCS(h.header))
    return _P[k]

def cut(k, ra, de, w, h, n):
    """Cut-out of a plate, north up, east left; w and h in arcsec, n pixels wide. Brightness scale: arcsinh of the plate's own values."""
    from scipy.ndimage import map_coordinates
    d, W = plate(k); m = int(n * h / w); x, y = np.meshgrid(np.linspace(w / 2, -w / 2, n), np.linspace(h / 2, -h / 2, m))
    p = W.all_world2pix(np.c_[(ra + x / 3600 / np.cos(np.radians(de))).ravel(), (de + y / 3600).ravel()], 0)
    v = map_coordinates(d, [p[:, 1].reshape(m, n), p[:, 0].reshape(m, n)], order=1, mode='constant', cval=np.nan)
    b = np.median(d); s = 1.48 * np.median(abs(d - b)); return np.clip(np.arcsinh((v - b + 2 * s) / (3 * s)) / np.arcsinh(60), 0, 1)

def sky(f, box, k, ra, de, w, title, bar=None):
    """Puts a cut-out into the box (x, y from the top, width, height; units of the page). Axes are arcsec east and north of the place."""
    H = f.get_figheight() * 100; x, y, bw, bh = box; h = w * bh / bw
    a = f.add_axes([x / 320, 1 - (y + bh) / H, bw / 320, bh / H]); a.imshow(cut(k, ra, de, w, h, int(bw * 3)), cmap='gray', vmin=0, vmax=1, extent=[w / 2, -w / 2, -h / 2, h / 2], interpolation='bilinear', aspect='auto')
    a.set_xticks([]); a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]
    f.text(x / 320, 1 - (y - 5) / H, title, weight=700, size=9.2, va='bottom')
    if bar:
        L, t = bar; x0 = w / 2 - .05 * w; y0 = -h / 2 + 11 * h / bh
        a.plot([x0, x0 - L], [y0, y0], color=CHALK, lw=1.6, solid_capstyle='butt'); a.text(x0 - L - .02 * w, y0, t, va='center', ha='left', size=8.6, bbox=dict(fc='#000000', ec='none', alpha=.6, pad=1))
    return a

def mark(a, x, y, r, L=None, n=None, c=GOLD):
    """Four short strokes around a place, so that nothing is painted over it."""
    L = L or r * .8
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): a.plot([x + dx * r, x + dx * (r + L)], [y + dy * r, y + dy * (r + L)], color=c, lw=1.5, solid_capstyle='butt')
    if n: a.text(x - (r + L) * 1.1, y + r * .5, n, color=c, weight=700, size=12, va='bottom', ha='left', bbox=dict(fc='#000000', ec='none', alpha=.65, pad=1.2))

# ---------------------------------------------------------------- credits (words of the archives; see notes on rights)
CC = 'https://creativecommons.org/licenses/by-nc-sa/4.0/'
UK = 'Digitized Sky Survey, STScI. Digitized image copyright (c) 1976-1993 jointly by the UK SERC/PPARC (now the Science and Technology Facilities Council). Used under CC BY-NC-SA 4.0. Cut out and marked by us.'
AAO = 'Digitized Sky Survey, STScI. Digitized image copyright (c) 1993-2004 by the Anglo-Australian Observatory Board. Used under CC BY-NC-SA 4.0. Cut out and marked by us.'
POSS1 = 'Digitized Sky Survey, STScI. Digitized image copyright (c) 1984-2004 by the Association of Universities for Research in Astronomy, Inc. Used under CC BY-NC-SA 4.0. Cut out and marked by us.'
POSS2 = 'Digitized Sky Survey, STScI. Digitized image copyright (c) 1993-2003 by the California Institute of Technology. Used under CC BY-NC-SA 4.0. Cut out and marked by us.'
GAIA = 'Data: ESA/Gaia/DPAC, CC BY-NC 3.0 IGO. Figure: findintelligentlife'
ZTF_ = 'Data: ZTF, IRSA. Figure: findintelligentlife'
NEO = 'Data: NEOWISE, IRSA. Figure: findintelligentlife'
TESS = 'Data: TESS, MAST at STScI. Figure: findintelligentlife'
def src(archive, release, obj, day=DAY, url=(), link_note=None, later=None):
    """later: what was fetched only after the look, for the figure."""
    return dict(archive=archive, release=release, object=obj, downloaded=day, added_later=bool(later), **({'added_later_note': later} if isinstance(later, str) else {}), url=[url] if isinstance(url, str) else list(url), link_note=link_note)
Q = urllib.parse.quote
def HIPS(h, ra, de, fov, n): return f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips={Q(h)}&width={n}&height={n}&projection=TAN&coordsys=icrs&format=jpg&ra={ra}&dec={de}&fov={fov:.6g}'
def TAP(q): return 'https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=' + Q(q)
CURVES = 'The curves come from the bulk files of Gaia DR4, because the direct address for single curves answered with error 500 all day. The address given leads to the entry of the source.'
def S_dss(*p): return [src('Digitized Sky Survey, MAST at STScI', PL[k], 'plate ' + k, url=PLATES[k][1], later=k in ('red 1955', 'red 1989')) for k in p]
def S_gaia(*ids, what='epoch photometry', later=None): return src('ESA Gaia Archive', 'Gaia DR4, ' + what, ', '.join('Gaia DR4 ' + i for i in ids), url=TAP(f"SELECT source_id,ra,dec,parallax,pmra,pmdec,ruwe,phot_g_mean_mag,phot_variable_best_class FROM gaiadr4.gaia_source WHERE source_id IN ({','.join(ids)})"), link_note=CURVES if 'epoch' in what else None, later=later)
def S_field(look, what): ra, de = FIELD[look]; return src('ESA Gaia Archive', 'Gaia DR4, ' + what, f'sources within 0.5 degree of {ra} {de:+}', url=TAP(f"SELECT source_id,ra,dec,parallax,pmra,pmdec,phot_g_mean_mag FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},0.5))"), link_note=CURVES if 'epoch' in what else None)
def S_scan(ra, de): return src('ESA Gaia Archive', 'Gaia DR4, commanded_scan_law', f'passes over {ra} {de:+}', url=[], link_note='No direct link: the query needs a waiting job at the Gaia archive. Table gaiadr4.commanded_scan_law, rows where the middle of field of view 1 or 2 is within 0.6 degree of the place.', later=True)
def S_ztf(ra, de): return src('NASA/IPAC Infrared Science Archive', 'ZTF light curves, public release of the day', f'object at {ra} {de:+}', url=f'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20{ra}%20{de}%200.0005&FORMAT=CSV&BAD_CATFLAGS_MASK=32768', later='Asked for during the look and fetched a second time with the same question for the figure; the first copy was not kept.' if ra in (183.4521, 184.4370, 184.5204) else None)
def S_neo(ra, de, rad=.0008, w1=None): return src('NASA/IPAC Infrared Science Archive', 'NEOWISE single exposures, 2024 release', f'object at {ra} {de:+}' if not w1 else f'sources brighter than W1 = {w1} within {rad} degree of {ra} {de:+}', url='https://irsa.ipac.caltech.edu/TAP/sync?FORMAT=csv&QUERY=' + Q(f"SELECT {'TOP 100 ' if w1 else ''}ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,qual_frame FROM neowiser_p1bs_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},{rad}))=1" + (f' AND w1mpro<{w1}' if w1 else '')), link_note='The address gives the first 100 rows only; take out TOP 100 for all (about 7 MB).' if w1 else None)
def S_vsx(name, t): return src('AAVSO VSX', 'as online', f'{name}, {t}', url='https://vsx.aavso.org/index.php?view=api.object&format=json&ident=' + Q(name))
PL = {'blue 1976': 'UK Schmidt blue plate J2273, 1 May 1976, 55 minutes', 'infrared 1982': 'UK Schmidt infrared plate I7793, 10 June 1982, 90 minutes',
      'red 1993': 'UK Schmidt red plate OR15511, 20 April 1993, 50 minutes', 'red 1955': 'Palomar red plate E1367, 24 March 1955, 50 minutes', 'red 1989': 'Palomar red plate SF02322, 6 March 1989, 90 minutes'}

_G = 'Gaia DR4 '
OBJECT = {(1, 1): _G + '1535995345751862272', (1, 2): ', '.join(_G + i for i in ('1536303037208629376', '1536303037208629120', '1536303037208629248')), (1, 3): _G + '1533272748800372608',
          (2, 1): '1SWASP J025624.03+363832.7 (name in VSX)', (2, 2): 'No single object: 182 quiet stars of the field, listed in 2-stars.csv', (2, 3): _G + '140728898420995584',
          (3, 1): 'No catalogue entry; seen only on UK Schmidt plate J2273', (3, 2): _G + '6095958997182416384; ASASSN-V J140824.01-463548.4 (VSX)', (3, 3): 'ESO 271- G 018 (NED)',
          (4, 1): _G + '5683274590639538048', (4, 2): _G + '5683319842414951936', (4, 3): _G + '5682895564070486912',
          (5, 1): _G + '3337193269780968064 (the star shown); all 32 in 1-rhythms.csv', (5, 2): _G + '3337274461842505216; HD 243635; TIC 365689775; WISEA J052602.25+075254.0 (NED)', (5, 3): None}
def entry(look, odd, saved, caption, alt, sources, credit, csvs=(), carries=None, note=None, kind='redrawn', **more):
    fn, w, h = saved
    if len(caption.split()) > 40: print('CAPTION TOO LONG', len(caption.split()), caption)
    d = f'look-{look:02d}/'; e = dict(look=look, odd=odd, kind=kind, file=d + fn, width=w, height=h, caption=caption, alt=alt, sources=[{k: v for k, v in x.items() if k not in ('url', 'link_note')} for x in sources], source_links=[dict(what=x['archive'] + ', ' + x['release'] + ', ' + x['object'], url=u) for x in sources for u in x['url']], credit=credit)
    if any(x['added_later'] for x in sources): e['added_later'] = [x['archive'] + ', ' + x['release'] + ', ' + x['object'] for x in sources if x['added_later']]
    ln = [f"{x['archive']}: {x['link_note']}" for x in sources if x.get('link_note')]
    if ln: e['link_note'] = ' '.join(dict.fromkeys(ln))
    if any('CC BY-NC-SA' in c for c in credit): e['licence'] = CC
    e['numbers'] = [d + c + '.csv' for c in csvs]
    if carries: e['carries_the_cause'] = carries
    if kind == 'redrawn' and odd: e['object'] = OBJECT[look, odd] or sources[0]['object']
    if note: e['note'] = note
    INDEX.append({**e, **more})

def opened(path):
    """First time the agent opened this picture, from the kept list; None if it is not there."""
    t = [x['time_utc'] for x in csv.DictReader(open(os.path.join(ROOT, 'trials', 'random', 'kept', 'pictures-opened-01-05.csv'))) if x['file'].endswith('/data/random/' + path)]
    return min(t) if t else None
def original(look, odd, path, name, caption, alt, sources, credit, when, size=None, photo=False, box=None, **k):
    """A working picture of the look. Only size and format are changed; hidden data are dropped. The label comes from the kept list of opened pictures."""
    im = Image.open(os.path.join(RAW, path)).convert('RGB'); d = os.path.join(OUT, f'look-{look:02d}'); os.makedirs(d, exist_ok=True); full = im.size
    t = opened(path); label = f'Seen by the agent during the look, 30 December 2026, {t[11:16]} UTC' if t else 'Made during the look, not opened by the agent'
    if size and im.width > size: im = im.resize((size, round(im.height * size / im.width)), Image.LANCZOS)
    im = Image.frombytes('RGB', im.size, im.tobytes()); fn = f'original-{name}.webp'; p = os.path.join(d, fn)
    if photo:
        for q in (80, 70, 60, 50, 42, 34, 26):
            im.save(p, quality=q, method=6)
            if os.path.getsize(p) < 120000: break
    else: im.save(p, lossless=True, method=6)
    entry(look, odd, (fn, im.width, im.height), caption, alt, sources, credit, kind='original', label=label, when=when if t else None, opened_utc=t, original_size=list(full), **k)

# ================================================================ look 3
def look3():
    f = plt.figure(figsize=(3.2, 3.42)); a = sky(f, (0, 22, 320, 320), 'red 1993', 211.9296, -46.6585, 3600, 'Look 3: the square degree', (600, '10 arcmin'))
    P = ((212.0865, -46.4848, '1'), (212.0998, -46.5973, '2'), (212.5154, -46.2237, '3')); c = np.cos(np.radians(-46.6585))
    for r, d, n in P: mark(a, (r - 211.9296) * np.cos(np.radians(d)) * 3600, (d + 46.6585) * 3600, 70, 70, n)
    table(3, 'overview', lambda: (['number', 'ra_deg', 'dec_deg', 'what'], [(n, r, d, w) for (r, d, n), w in zip(P, ('line, plate of 1976 only', 'star bright in the infrared', 'ragged cloud'))]))
    entry(3, 0, save(f, 3, 'overview', True), 'The square degree of look 3 on the red photograph of 20 April 1993. Marked: 1 the place of the line of 1976, 2 the star that was bright in the infrared, 3 the ragged cloud.',
          'Photograph of a field crowded with stars. Three places are marked with numbers: 1 above the middle, a little left; 2 just left of the middle; 3 near the top left corner, beside the brightest star.', S_dss('red 1993'), [AAO], ['overview'])

    # --- 1 the line
    def line():
        from scipy.ndimage import map_coordinates; from scipy.optimize import curve_fit
        d, w = plate('blue 1976'); sc = 3600 / 2119; c = np.cos(np.radians(46.4848)); g = lambda s, a, m, k, b: a * np.exp(-.5 * ((s - m) / k) ** 2) + b
        E = [((200 - 148) * .45, (200 - 305) * .45), ((200 - 232) * .45, (200 - 152) * .45)]
        Q = np.array([w.all_world2pix([[212.0865 + a / 3600 / c, -46.4848 + b / 3600]], 0)[0] for a, b in E]); u = Q[1] - Q[0]; L = np.hypot(*u); u /= L; n = np.array([-u[1], u[0]]); s = np.arange(-7, 7.01, .25); R = []
        for q in np.linspace(-.06, 1.06, 15):
            prof = np.mean([map_coordinates(d, [(Q[0] + u * (L * q + j))[1] + n[1] * s, (Q[0] + u * (L * q + j))[0] + n[0] * s], order=1) for j in np.linspace(-1.2, 1.2, 5)], 0)
            p, _ = curve_fit(g, s, prof, [prof.max() - np.median(prof), s[prof.argmax()], 1, np.median(prof)])
            R.append((round(q * L * sc, 2), round(p[1] * sc, 2), round(abs(p[2]) * 2.355 * sc, 2), round(p[0]), 'on the line' if 0 < q < 1 else 'beyond the end, not drawn'))
        return ['along_arcsec', 'offset_from_straight_arcsec', 'width_fwhm_arcsec', 'height_above_sky_plate_units', 'use'], R
    def stars():
        from scipy.optimize import curve_fit
        d, _ = plate('blue 1976'); sc = 3600 / 2119; g = lambda s, a, m, k, b: a * np.exp(-.5 * ((s - m) / k) ** 2) + b; m = np.median(d); r = []
        for yy in range(30, 2080):
            if len(r) > 200: break
            for xx in range(30, 2080, 7):
                if d[yy, xx] == d[yy - 1:yy + 2, xx - 1:xx + 2].max() and 1500 < d[yy, xx] - m < 4000:
                    for q in (d[yy, xx - 6:xx + 7], d[yy - 6:yy + 7, xx]):
                        try: p, _ = curve_fit(g, np.arange(-6, 7), q, [2500, 0, 1, m])
                        except Exception: continue
                        if abs(p[1]) < 1: r.append(abs(p[2]) * 2.355 * sc)
        return ['cuts_measured', 'width_quarter_below_arcsec', 'width_middle_arcsec', 'width_three_quarters_below_arcsec'], [(len(r), *np.round(np.percentile(r, [25, 50, 75]), 2))]
    t = table(3, 'line-of-1976', line); st = table(3, 'line-of-1976-weak-stars', stars); k = t['use'] == 'on the line'; t = {q: v[k] for q, v in t.items()}
    H = 22 + 200 + 30 + 150 + 30 + 84 + 52 + 84 + 44; f = plt.figure(figsize=(3.2, H / 100)); q = (212.0865, -46.4848 - 12 / 3600)
    a = sky(f, (0, 22, 320, 200), 'blue 1976', *q, 200, 'Blue, 1 May 1976: the line, probably a flaw', (30, '30 arcsec'))
    for x, y, dx, dy in ((30, -31, 13, 0), (-21, 32, -13, 0)): a.annotate('', (x, y), (x + dx, y + dy), arrowprops=dict(arrowstyle='-|>', color=GOLD, lw=1.4, shrinkA=0, shrinkB=0))
    sky(f, (0, 252, 157, 150), 'infrared 1982', *q, 132, 'Infrared, 1982: no line'); sky(f, (163, 252, 157, 150), 'red 1993', *q, 132, 'Red, 1993: no line')
    y0 = 22 + 200 + 30 + 150 + 30
    a = f.add_axes([44 / 320, 1 - (y0 + 84) / H, 268 / 320, 84 / H]); a.axhline(0, color=LINE, lw=.8); a.plot(t['along_arcsec'], t['offset_from_straight_arcsec'], 'o', color=GOLD, ms=4)
    a.set_ylim(-.5, 3); a.set_ylabel('Offset (arcsec)'); head(a, 'Slightly bent: distance from a straight line')
    a = f.add_axes([44 / 320, 1 - (y0 + 84 + 52 + 84) / H, 268 / 320, 84 / H]); lo, md, hi = (st[z][0] for z in ('width_quarter_below_arcsec', 'width_middle_arcsec', 'width_three_quarters_below_arcsec'))
    a.axhspan(lo, hi, color=SOFT, alpha=.28, lw=0); a.axhline(md, color=SOFT, lw=1, ls='--'); a.text(79, hi + .1, f'weak stars, middle half of {int(st["cuts_measured"][0])} cuts', ha='right', va='bottom', size=8.4, color=SOFT)
    a.plot(t['along_arcsec'], t['width_fwhm_arcsec'], 'o', color=GOLD, ms=4); a.set_ylim(0, 4.6); a.set_ylabel('Width (arcsec)'); a.set_xlabel('Place along the line (arcsec)'); head(a, 'About as thin as a weak star')
    entry(3, 1, save(f, 3, '1-line-of-1976', True), 'The line is on one plate, not on two later ones in other colours. It is slightly bent and thin. Probably a flaw of plate or scan; an asteroid is not ruled out. Not settled.',
          f'Three photographs of the same place. In 1976 a thin bright line about 78 arcsec long runs through the stars, its ends marked with arrows. In 1982 and 1993 it is absent. Two plots below: the line bows by up to {t["offset_from_straight_arcsec"].max():.1f} arcsec from straight, and its width is {t["width_fwhm_arcsec"].min():.1f} to {t["width_fwhm_arcsec"].max():.1f} arcsec, near that of weak stars.',
          S_dss('blue 1976', 'infrared 1982', 'red 1993'), [UK, AAO], ['line-of-1976', 'line-of-1976-weak-stars'], 'no',
          'Not settled. The figure shows that the line exists once, is bent and is thin. It does not show what made it. The straight line runs between the two ends, set by eye. The width is measured with a bell curve at 13 places; no error bars were calculated. A blue plate of another year (SuperCOSMOS) also shows nothing, but is not shown because its rights are not clear.')

    # --- 2 the red giant
    def mira():
        s = '6095958997182416384'; t_, fl, e = gaia_curve('ev/lc_6095958997182416384.npz', s)
        m = -2.5 * np.log10(fl); g = 12.65885; m = m - (-2.5 * np.log10(np.mean(fl))) + g
        return ['gaia_time_days', 'year', 'g_magnitude', 'error_magnitude'], [(f'{a:.4f}', f'{year(gaia_mjd(a)):.4f}', f'{b:.4f}', f'{1.0857 * c / d:.4f}') for a, b, c, d in zip(t_, m, e, fl)]
    t = table(3, 'red-giant-gaia', mira); H = 22 + 200 + 30 + 150 + 30 + 130 + 44; f = plt.figure(figsize=(3.2, H / 100)); q = (212.0998, -46.5973)
    for b, k, w, n in (((0, 22, 320, 200), 'infrared 1982', 176, 'Infrared, 10 June 1982: very bright'), ((0, 252, 157, 150), 'blue 1976', 132, 'Blue, 1976: weak'), ((163, 252, 157, 150), 'red 1993', 132, 'Red, 1993: weak')):
        a = sky(f, b, k, *q, w, n, (30, '30 arcsec') if w == 176 else None); mark(a, 0, 0, 14 if w == 176 else 10, 10)
    a = f.add_axes([44 / 320, 44 / H, 268 / 320, 130 / H]); pts(a, t['year'], t['g_magnitude'], t['error_magnitude'], GOLD, s=3); a.invert_yaxis(); years(a, 2014.3, 2020.3); a.set_ylabel('Gaia G (magnitude)'); head(a, f'Why: it swells and shrinks ({len(t["year"])} measurements)')
    P = 1 / .0031127400140780804
    entry(3, 2, save(f, 3, '2-red-giant', True), f'The star is brightest on the infrared plate. Gaia later saw it rise and fall by {np.ptp(t["g_magnitude"]):.1f} magnitudes, about every {P:.0f} days: a pulsating red giant, listed as a Mira star. Up means brighter.',
          f'Three photographs of the same place. The marked star outshines everything in the infrared of 1982 and is an ordinary weak star in the blue of 1976 and the red of 1993. Below, brightness from January 2015 to January 2020 goes up and down in five to six large, regular waves.',
          S_dss('infrared 1982', 'blue 1976', 'red 1993') + [S_gaia('6095958997182416384', what='epoch photometry and long-period variables', later=True), S_vsx('ASASSN-V J140824.01-463548.4', 'period 317 days')], [UK, AAO, GAIA], ['red-giant-gaia'], 'yes',
          'The brightness curve was fetched after the look, for this figure. Gaia gives 321.3 days, VSX 317 days. The plates have different colours and dates, so colour and pulsation both add to the difference between them. Magnitudes are set so that the mean light equals the Gaia mean of 12.66.')

    # --- 3 the galaxy
    H = 22 + 230 + 30 + 157; f = plt.figure(figsize=(3.2, H / 100)); q = (212.5154, -46.2237)
    for b, k, w, n in (((0, 22, 320, 230), 'blue 1976', 230, 'Blue, 1 May 1976'), ((0, 282, 157, 157), 'infrared 1982', 165, 'Infrared, 1982'), ((163, 282, 157, 157), 'red 1993', 165, 'Red, 1993')):
        a = sky(f, b, k, *q, w, n, (60, '1 arcmin') if w == 230 else None); s = 1
        for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)): a.plot([sx * 34, sx * 34, sx * 24], [sy * 42 + 4, sy * 52 + 4, sy * 52 + 4], color=GOLD, lw=1.5)
    table(3, 'galaxy', lambda: (['name', 'ra_deg', 'dec_deg', 'redshift', 'source'], [('ESO 271- G 018', 212.5154, -46.2237, 0.0088, 'NED, read on 30 December 2026; position as marked in the look')]))
    entry(3, 3, save(f, 3, '3-galaxy', True), 'The cloud is on all three plates, soft and larger than any star, so it is a real object and no flaw of one plate. The NED list knows it at this place as the galaxy ESO 271-G 018.',
          'Three photographs of the same place. Inside four marks lies a soft upright patch of light, about one and a half arcmin tall and brightest in the middle. It is clear in the blue and the red and faint in the infrared.', S_dss('blue 1976', 'infrared 1982', 'red 1993') + [src('NED', 'as online', 'ESO 271- G 018', url='https://ned.ipac.caltech.edu/byname?objname=ESO%20271-%20G%20018')], [UK, AAO], ['galaxy'], 'partly',
          'The pictures carry that it is real and not a star. That it is a galaxy rests on the list (redshift 0.0088), not on our picture.')

    # --- the pictures as they were seen
    s3 = S_dss('blue 1976', 'infrared 1982', 'red 1993'); cr = [UK, AAO]
    original(3, 0, 's3/all.jpg', 'whole-field', 'The first picture the agent opened: three plates in one, infrared shown as red, red as green, blue as blue. It saw odd colours and shapes here first.', 'A square field full of small stars in many tints. A blue star with a bluish smudge above it stands near the top left corner.', s3, cr, 'first look', size=1100, photo=True)
    for j in range(3):
        for i in range(3):
            original(3, 0, f's3/t{j}{i}.jpg', f'part-{j}{i}', f'Part {j * 3 + i + 1} of 9 of the same picture ({("top", "middle", "bottom")[j]} row, {("left", "middle", "right")[i]}). The agent looked at all nine by eye.', f'One ninth of the coloured field: many stars, {("top", "middle", "bottom")[j]} row, {("left", "middle", "right")[i]} part.', s3, cr, 'first look', size=800, photo=True)
    original(3, 0, 's3/z.png', 'five-spots', 'Five spots enlarged. Columns: blue 1976, infrared 1982, red 1993. Rows: the line, the galaxy, the red giant, and two marks on the plate of 1982 that were not counted.', 'Fifteen small photographs in five rows and three columns. The line is in the first column only; a dash and a black worm are in the middle column only.', s3, cr, 'first look', size=900, photo=True)
    original(3, 1, 's3/st.png', 'line-pixels', 'The line in the single picture points of the 1976 plate, used to measure its width.', 'A coarse black and white enlargement: a thin slanting line between round stars.', S_dss('blue 1976'), [UK], 'after the first look')

# ---------------------------------------------------------------- helpers for looks 1, 2, 4 and 5
FIELD = {1: (183.9667, 40.4095), 2: (44.0717, 36.7428), 4: (139.5519, -15.8850), 5: (81.0716, 7.7861)}
def overview(look, P, small=(), title='', caption='', alt='', credit=()):
    """The field on the red photographs of the Digitized Sky Survey (picture service of CDS), with the circle and the marks."""
    ra0, de0 = FIELD[look]; f = plt.figure(figsize=(3.2, 3.42)); a = f.add_axes([0, 0, 1, 320 / 342]); R = 33
    a.imshow(np.asarray(Image.open(os.path.join(RAW, 'ev', f'dss_{look}.jpg')).convert('L')), cmap='gray', extent=[R, -R, -R, R], interpolation='lanczos'); a.set_axis_off(); a.set_xlim(R, -R); a.set_ylim(-R, R)
    f.text(6 / 320, 1 - 16 / 342, title, weight=700, size=9.4); w = np.linspace(0, 2 * np.pi, 200); a.plot(30 * np.cos(w), 30 * np.sin(w), color=CHALK, lw=1, ls=(0, (4, 3)))
    a.plot([31, 21], [-31, -31], color=CHALK, lw=1.6, solid_capstyle='butt'); a.text(20.4, -31, '10 arcmin', va='center', size=8.6, bbox=dict(fc='#000000', ec='none', alpha=.6, pad=1))
    X = lambda r, d: ((r - ra0) * np.cos(np.radians(de0)) * 60, (d - de0) * 60)
    for r, d in small: x, y = X(r, d); a.plot(x, y, 'o', mfc='none', mec=GOLD, mew=1, ms=5)
    for r, d, n in P: x, y = X(r, d); mark(a, x, y, 1.1, 1.3, n)
    table(look, 'overview', lambda: (['number', 'ra_deg', 'dec_deg'], [('centre', ra0, de0)] + [(n, r, d) for r, d, n in P] + [('1', f'{r:.5f}', f'{d:.5f}') for r, d in small]))
    entry(look, 0, save(f, look, 'overview', True), caption, alt, [src('Digitized Sky Survey through CDS hips2fits', 'DSS2 red', f'field around {ra0} {de0:+}', url=HIPS('CDS/P/DSS2/red', ra0, de0, 1.1, 1000), later=True)], list(credit) + ['Picture cut out by the service hips2fits, provided by CDS.'], ['overview'], note='The background picture was fetched for this figure; the agent did not look at it during the look. It is put together from plates, so it has no single date.')

def flux_vs(look, name, sid, pattern, scan, ra, de):
    def make():
        t, fl, e = gaia_curve(pattern, sid); md = np.median(fl); an = scan_angle(scan, t, ra, de)
        return ['gaia_time_days', 'year', 'light_relative_to_median', 'error', 'direction_of_pass_deg'], [(f'{x:.4f}', f'{year(gaia_mjd(x)):.4f}', f'{y / md:.5f}', f'{z / md:.5f}', f'{q:.1f}') for x, y, z, q in zip(t, fl, e, an)]
    return table(look, name, make)
def ztf_rel(look, name, path, bands=('zg', 'zr')):
    def make():
        R = []
        for o in sorted({(x['filtercode'], x['oid']) for x in ztf(path)}):
            if o[0] not in bands: continue
            q = [x for x in ztf(path, o[0]) if x['oid'] == o[1]]
            R += [(o[0], o[1], x['mjd'][:11], f'{float(x["mag"]):.3f}', f'{float(x["magerr"]):.3f}', f'{float(x["chi"]):.2f}') for x in q]
        return ['band', 'ztf_object', 'mjd', 'magnitude', 'error_magnitude', 'misfit_chi'], R
    t = table(look, name, make); t['year'] = year(t['mjd']); m = t['magnitude']   # light: each ZTF series divided by its own median
    t['light_relative_to_median'] = 10 ** (-.4 * (m - np.array([np.median(m[t['ztf_object'] == o]) for o in t['ztf_object']]))); return t
SCAN_NOTE = 'The panel with the direction was tried afterwards, for this figure; it was not part of the look. The direction comes from the planned path of Gaia, folded to 0-180 degrees.'

# ================================================================ look 1
def look1():
    overview(1, ((183.4521, 40.6640, '1'), (184.4370, 40.6603, '2'), (184.5204, 40.1603, '3')), title='Look 1: the circle', credit=[POSS2],
             caption='The circle of look 1, one degree wide, on old red photographs. Marked: 1 the star with two levels of light, 2 the place with three entries, 3 the fastest star.',
             alt='Photograph of a thin field of stars with a dashed circle. Mark 1 is at the upper right edge, 2 at the upper left, 3 at the lower left.')
    # --- 1
    t = flux_vs(1, '1-gaia', '1535995345751862272', 's1/lc_*.npz', 'ev/scan1a.csv', 183.4521, 40.6640); z = ztf_rel(1, '1-ztf', 'ev/z_183.4521.csv')
    f, A = panels((110, 90, 120)); a, b, c = A
    pts(a, t['year'], t['light_relative_to_median'], t['error'], GOLD); years(a, 2014.3, 2025.6, 2); head(a, f'Why it seemed odd: Gaia, {len(t["year"])} measurements')
    for q, m, l in (('zg', 's', 'green'), ('zr', 'o', 'red')): k = z['band'] == q; pts(b, z['year'][k], z['light_relative_to_median'][k], None, SOFT, m, 1.6, l, fill=q == 'zr')
    years(b, 2014.3, 2025.6, 2); head(b, f'The same star in ZTF, {len(z["year"])} measurements'); legend(b, loc='lower left', markerscale=2.2)
    pts(c, t['direction_of_pass_deg'], t['light_relative_to_median'], t['error'], GOLD); c.set_xlim(0, 180); c.set_xticks(range(0, 181, 45)); c.set_xlabel('Direction in which Gaia passed (degrees)'); head(c, 'Checked afterwards: Gaia again, by direction')
    for x in A: x.set_ylim(.3, 1.2); x.set_ylabel('Light (median = 1)')
    d = t['direction_of_pass_deg']; L = t['light_relative_to_median']; hi = (d > 30) & (d < 95)
    entry(1, 1, save(f, 1, '1-two-levels'), 'Gaia sees two levels, ZTF only one. The level depends on the direction in which Gaia passed over the star, not on the time. That is what two close stars do to Gaia; one star alone would not.',
          f'Three plots. Gaia light jumps between about 0.6 and 1.05 from 2014 to 2019. ZTF light stays near 1 from 2018 to 2025. Sorted by direction, all {hi.sum()} Gaia values between 30 and 95 degrees lie above {L[hi].min():.2f}, and nearly all others near 0.6 or lower.',
          [S_gaia('1535995345751862272'), S_scan(183.4521, 40.6640), S_ztf(183.4521, 40.6640)], [GAIA, ZTF_], ['1-gaia', '1-ztf'], 'yes', SCAN_NOTE + ' No picture separates the two stars. ZTF error bars (about 0.015) are in the CSV and not drawn.')
    # --- 2
    ids = ('1536303037208629376', '1536303037208629120', '1536303037208629248')
    def motion():
        r = [x for x in raw('s1/g.csv') if x['pmra'] not in ('', 'null')]; return ['source_id', 'motion_east_mas_per_year', 'error_east', 'motion_north_mas_per_year', 'error_north'], [('Gaia DR4 ' + x['source_id'] if x['source_id'] in ids else 'field star', *(f'{float(x[k]):.2f}' for k in ('pmra', 'pmra_error', 'pmdec', 'pmdec_error'))) for x in r]
    m = table(1, '2-motions', motion); t = flux_vs(1, '2-gaia', ids[0], 's1/lc_*.npz', 'ev/scan1b.csv', 184.4370, 40.6603); z = ztf_rel(1, '2-ztf', 'ev/z_184.4370.csv', ('zr',))
    f, A = panels((170, 100, 110)); a, b, c = A; k = m['source_id'] == 'field star'; E, N = m['motion_east_mas_per_year'], m['motion_north_mas_per_year']
    a.plot(E[k], N[k], '.', color=SOFT, ms=2, mew=0); out = int((k & ((abs(E) > 170) | (N > 70) | (N < -100))).sum())
    for i, s in enumerate(ids): j = m['source_id'] == 'Gaia DR4 ' + s; a.errorbar(E[j], N[j], m['error_north'][j], m['error_east'][j], fmt='Ds^'[i], color=GOLD, ms=5, elinewidth=1); a.annotate('ABC'[i], (E[j][0], N[j][0]), (9, 5), textcoords='offset points', color=GOLD, weight=700, ha='center')
    a.set_xlim(170, -170); a.set_ylim(-100, 70); a.set_yticks([-100, -50, 0, 50]); a.set_xlabel('Motion to the east (mas per year)'); a.set_ylabel('To the north (mas/yr)'); head(a, 'Why it seemed odd: three motions, one spot')
    pts(b, z['year'], z['light_relative_to_median'], z['error_magnitude'] / 1.0857, SOFT, 's', 1.6, f'ZTF red ({len(z["year"])})'); pts(b, t['year'], t['light_relative_to_median'], t['error'], GOLD, label=f'Gaia, entry A ({len(t["year"])})', z=3); years(b, 2014.3, 2025.6, 2); legend(b, loc='upper right', markerscale=2); head(b, 'Gaia jumps, ZTF is steady')
    pts(c, t['direction_of_pass_deg'], t['light_relative_to_median'], t['error'], GOLD); c.set_xlim(0, 180); c.set_xticks(range(0, 181, 45)); c.set_xlabel('Direction in which Gaia passed (degrees)'); head(c, 'Checked afterwards: Gaia by direction')
    for x in (b, c): x.set_ylim(.3, 1.65); x.set_ylabel('Light (median = 1)')
    entry(1, 2, save(f, 1, '2-three-entries'), 'Three Gaia entries (A, B, C) within 0.3 arcsec claim different motions. The light of A changes with the direction of Gaia\'s pass, while ZTF is steady. That fits two close stars listed three times.',
          'Three plots. First, motions of the field stars as a cloud near zero, with entries A, B and C to one side and apart from each other. Second, Gaia light of A jumps between 0.95 and 1.45 while ZTF light stays near 1. Third, sorted by direction, the Gaia light forms one smooth hump between 40 and 95 degrees.',
          [S_gaia(*ids, what='source table and epoch photometry'), S_scan(184.4370, 40.6603), S_ztf(184.4370, 40.6603)], [GAIA, ZTF_], ['2-motions', '2-gaia', '2-ztf'], 'yes', SCAN_NOTE + f' Entries: A {ids[0]}, B {ids[1]}, C {ids[2]}. {out} field stars with larger motions lie outside the first plot and are in the CSV. That there are two stars and not more is an inference.')
    # --- 3
    def track():
        from scipy.optimize import curve_fit
        star = '1533272748800372608'; G = [x for x in raw('s1/g.csv') if x['pmra'] not in ('', 'null') and abs(float(x['ra']) - 184.5204) < .11 and abs(float(x['dec']) - 40.1603) < .083 and (float(x['phot_g_mean_mag'] or 99) < 19.5 or x['source_id'] == star)]; R = []
        def fit(d, W, ra, de, n=5):
            """Middle of a star near a place, from a round bell curve fitted to 11 x 11 picture points."""
            x, y = W.all_world2pix([[ra, de]], 0)[0]; X, Y = round(float(x)), round(float(y))
            if min(X, Y) < n or X >= d.shape[1] - n or Y >= d.shape[0] - n: return None
            c = d[Y - n:Y + n + 1, X - n:X + n + 1]; yy, xx = np.mgrid[-n:n + 1, -n:n + 1]; g = lambda q, a, u, v, s, b: (a * np.exp(-.5 * ((q[0] - u) ** 2 + (q[1] - v) ** 2) / s ** 2) + b).ravel()
            try: p, _ = curve_fit(g, (xx, yy), c.ravel(), [c.max() - np.median(c), 0, 0, 1.5, np.median(c)])
            except Exception: return None
            return W.all_pix2world([[X + p[1], Y + p[2]]], 0)[0] if p[0] > 0 and abs(p[1]) < n and abs(p[2]) < n and .6 < abs(p[3]) < 6 else None
        me = [x for x in G if x['source_id'] == star][0]; c = np.cos(np.radians(40.16)); r0, d0 = float(me['ra']), float(me['dec'])
        for k, yr in (('red 1955', 1955.226), ('red 1989', 1989.177)):
            d, W = plate(k); dt = yr - 2017.5; O = []
            for x in G:
                if x is me: continue
                r, e = float(x['ra']) + float(x['pmra']) * dt / 3.6e6 / c, float(x['dec']) + float(x['pmdec']) * dt / 3.6e6; q = fit(d, W, r, e)
                if q is not None and np.hypot((q[0] - r) * c, q[1] - e) * 3600 < 3: O.append(((q[0] - r) * c * 3600, (q[1] - e) * 3600))
            O = np.array(O); off = np.median(O, 0); sd = 1.4826 * np.median(abs(O - off), 0)
            # start in the middle between the places of 1955 and 2017, so that Gaia's motion is not put in
            q = W.all_world2pix([[r0, d0 + 7 / 3600]], 0)[0]; X, Y = int(round(q[0])), int(round(q[1])); n = int(14 / 3600 / abs(W.proj_plane_pixel_scales()[0].value)); b = d[Y - n:Y + n + 1, X - n:X + n + 1]; v, u = np.unravel_index(b.argmax(), b.shape); s0 = W.all_pix2world([[X - n + u, Y - n + v]], 0)[0]; g = fit(d, W, *s0)
            R.append(('photograph', yr, round(float((g[1] - d0) * 3600 - off[1]), 2), round(float(max(sd[1], .1)), 2) if len(O) > 3 else np.nan, f'{len(O)} neighbour star(s) used to set the plate straight; shift taken out {off[1]:+.2f} arcsec; without it {(g[1] - d0) * 3600:.2f}; error = scatter of the neighbours'))
        R.append(('Gaia', 2017.5, 0, 0.0001, 'reference'))
        z = ztf('ev/z_184.5204.csv', 'zr'); Y = year([float(x['mjd']) for x in z]); D = (np.array([float(x['dec']) for x in z]) - d0) * 3600
        for y in range(2018, 2026):
            k = (Y >= y) & (Y < y + 1)
            if k.sum() > 4: R.append(('ZTF', round(float(Y[k].mean()), 2), round(float(np.median(D[k])), 3), round(float(1.2533 * D[k].std() / np.sqrt(k.sum())), 3), f'median of {k.sum()} red measurements'))
        return ['source', 'year', 'arcsec_north_of_gaia_place', 'error_arcsec', 'remark'], R
    def speed():
        r = [(x['source_id'], 4.74 * np.hypot(float(x['pmra']), float(x['pmdec'])) / float(x['parallax'])) for x in raw('s1/g.csv') if x['pmra'] not in ('', 'null') and float(x['parallax']) > 5 * float(x['parallax_error'])]
        return ['which', 'speed_across_the_sky_km_per_s'], [('this star' if a == '1533272748800372608' else 'field star', round(b, 1)) for a, b in sorted(r, key=lambda q: q[1])]
    t = table(1, '3-place-by-year', track); v = table(1, '3-speeds', speed); q = (184.5204, 40.1603 + 5 / 3600); H = 22 + 157 + 30 + 130 + 63 + 100 + 44; f = plt.figure(figsize=(3.2, H / 100))
    for x, k in ((0, 'red 1955'), (163, 'red 1989')):
        a = sky(f, (x, 22, 157, 157), k, *q, 80, {'red 1955': '24 March 1955', 'red 1989': '6 March 1989'}[k], (20, '20 arcsec')); mark(a, 0, -5, 4, 7)
    a = f.add_axes([44 / 320, 1 - (22 + 157 + 30 + 130) / H, 262 / 320, 130 / H]); X = np.array([1950, 2028]); a.plot(X, (X - 2017.5) * -.2335, color=LINE, lw=1)
    for s, m, c, l in (('photograph', 's', GOLD, 'photographs'), ('ZTF', 'o', SOFT, 'ZTF, by year'), ('Gaia', 'D', CHALK, 'Gaia')): k = t['source'] == s; pts(a, t['year'][k], t['arcsec_north_of_gaia_place'][k], t['error_arcsec'][k], c, m, 4, l, z=3)
    a.set_xlim(1950, 2028); a.set_xlabel('Year'); a.set_ylabel('North of 2017 (arcsec)'); legend(a, loc='lower left'); head(a, "Straight south (line: Gaia's motion carried on)")
    b = f.add_axes([44 / 320, 44 / H, 262 / 320, 100 / H]); s = v['speed_across_the_sky_km_per_s']; me = v['which'] == 'this star'; n = int((s > s[me][0]).sum())
    b.hist(np.minimum(s, 999), np.arange(0, 1001, 20), color=SOFT); b.set_yscale('log'); b.axvline(s[me][0], color=GOLD, lw=1.6); b.text(s[me][0] + 12, 60, 'this star', color=GOLD, weight=700); b.set_xlim(0, 1000); b.set_xlabel('Speed across the sky (km per second)'); b.set_ylabel('Stars'); head(b, f'Fast, but not alone: {n} of {len(s)} are faster')
    g = t['arcsec_north_of_gaia_place']
    entry(1, 3, save(f, 1, '3-fast-star', True), f'Marks: its place in 2017. On Palomar plate E1367 (1955), measured after the look, it stood {g[0]:.2f} ± {t["error_arcsec"][0]:.2f} arcsec further north; Gaia\'s motion gives 14.5. So the motion is real. An old outer star is likely, not shown.',
          f'Two photographs with the same four marks: in 1955 the star is well above the marks, in 1989 nearer. A plot of its place by year follows the motion that Gaia predicts, from {g[0]:.2f} arcsec north in 1955 to zero in 2017 and on to 2023; the ZTF places lie about 0.1 to 0.2 arcsec beside it. A second plot shows the speeds of {len(s)} stars, this one among them; {n} are faster.',
          S_dss('red 1955', 'red 1989') + [S_gaia('1533272748800372608', what='source table'), S_ztf(184.5204, 40.1603)], [POSS1, POSS2, GAIA, ZTF_], ['3-place-by-year', '3-speeds'], 'partly',
          'The two photographs were fetched after the look, for this figure. The motion is shown; the cause (halo star) rests on the speed alone, no chemical test was made. The place of 1955 is 12.6 arcsec north if the coordinates of the scanned plate are taken as they are, and 14.35 +/- 0.15 after the plate was set straight with 15 neighbour stars whose Gaia places, moved back to 1955, are known: the whole plate is shifted by 1.7 arcsec there. Gaia predicts 14.5. For 1989: 6.6 +/- 0.1, predicted 6.6. Speeds only for stars whose distance is known to better than 20 percent; the last bar holds everything above 980 km per second.')
    # --- originals
    G = [S_field(1, 'source table')]; E = [S_field(1, 'epoch photometry')]
    original(1, 0, 's1/pm.png', 'motions', 'Motion of all stars in the field, four ways: arrows on the sky, east against north, and two plots against colour. The very long arrow at the lower left is star 3.', 'Four working plots: arrows on a round field, a cloud of motions around zero, and two plots of stars by colour.', G, [GAIA], 'first look')
    original(1, 0, 's1/st.png', 'summary', 'Summary of all light curves by the computer: scatter against brightness, change from beginning to end, lowest against highest point.', 'Three working plots with clouds of small points.', E, [GAIA], 'first look')
    for n, w in (('scatter', 'the widest scatter'), ('step', 'the biggest change from beginning to end'), ('fast', 'the fastest motion'), ('dip', 'the deepest single drops'), ('rise', 'the highest single rises')):
        original(1, 0, f's1/lc_{n}.png', 'curves-' + n, f'Gaia light curves of the 16 stars with {w}. Across: days after January 2010. Up: light, median = 1.', f'Sixteen small working plots of light over time: the stars with {w}.', E, [GAIA], 'first look')
    three = ((183.4521, 40.6640), (184.4370, 40.6603), (184.5204, 40.1603))
    original(1, 0, 's1/i.png', 'pictures', 'Pictures of the three places, 40 arcsec wide. Rows: things 1, 2 and 3. Columns: red photograph (DSS2), Pan-STARRS, Legacy Surveys. Star 3 moves down from left to right.', 'Nine small pictures, each with one bright star. In the lowest row the star stands higher in the left picture than in the other two.',
             [src('CDS hips2fits', n, 'three places', url=[HIPS(h, r, d, 40 / 3600, 400) for r, d in three]) for n, h in (('DSS2 red', 'CDS/P/DSS2/red'), ('Pan-STARRS DR1 colour', 'CDS/P/PanSTARRS/DR1/color-i-r-g'), ('DESI Legacy Surveys DR10 colour', 'CDS/P/DESI-Legacy-Surveys/DR10/color'))], [POSS2, 'Pan-STARRS1 Surveys (PS1); full thanks: see the page of credits.', 'Legacy Surveys / D. Lang (Perimeter Institute). Licence: CC BY 4.0. Cut out, drawn or marked by us.'], 'after the first look', size=900, photo=True,
             note='The left column is the second red survey (this field: 1989), not the 1950s as our first notes say. Which picture is which was found again by comparing with the same service.')

# ================================================================ look 2
def look2():
    overview(2, ((44.1002, 36.6424, '1'), (43.6029, 36.8483, '3')), title='Look 2: the circle', credit=[POSS2],
             caption='The circle of look 2, one degree wide, on old red photographs. Marked: 1 the star with the clock, 3 the star with the slow wave. Thing 2 is the whole field.',
             alt='Photograph of a field of stars with a dashed circle. Mark 1 is a little below the middle, mark 3 to the right and above.')
    r = raw('s2/n.csv') if os.path.isdir(RAW) else []
    def star(ra, de):
        def make():
            q = [x for x in r if abs(float(x['ra']) - ra) < 7e-4 and abs(float(x['dec']) - de) < 5.6e-4 and float(x['qual_frame']) > 0 and x['w1sigmpro'] not in ('', 'null')]; q.sort(key=lambda x: float(x['mjd']))
            return ['mjd', 'year', 'w1_magnitude', 'w1_error', 'w2_magnitude', 'w2_error'], [(x['mjd'], f'{year(float(x["mjd"])):.4f}', x['w1mpro'], x['w1sigmpro'], x['w2mpro'].replace('null', ''), x['w2sigmpro'].replace('null', '')) for x in q]
        return make
    N = table(2, '1-neowise', star(44.10020, 36.64239)); Z = ztf_rel(2, '1-ztf', 's2/z_44.1002.csv')
    P = .239303; f, A = panels((130, 130)); a, b = A; T0 = 58800.0
    def fold(a, t, y, e, c, m, l, s=2.2):
        p = ((t - T0) / P) % 1; pts(a, np.r_[p, p + 1], np.r_[y, y], np.r_[e, e], c, m, s, l)
    fold(a, N['mjd'], N['w1_magnitude'] - np.median(N['w1_magnitude']), N['w1_error'], GOLD, 'o', f'W1 ({len(N["mjd"])})'); k = np.isfinite(N['w2_magnitude'] + N['w2_error']); fold(a, N['mjd'][k], N['w2_magnitude'][k] - np.median(N['w2_magnitude'][k]) + .35, N['w2_error'][k], SOFT, 's', f'W2 ({k.sum()}), moved down')
    for q, m, c, dy, l in (('zr', 'o', GOLD, 0, 'red'), ('zg', 's', SOFT, .45, 'green, moved down')): k = Z['band'] == q; fold(b, Z['mjd'][k], -2.5 * np.log10(Z['light_relative_to_median'][k]) + dy, Z['error_magnitude'][k], c, m, f'{l} ({k.sum()})', 1.8)
    head(a, 'NEOWISE, infrared, 2014 to 2024'); head(b, 'ZTF, visible light, 2018 to 2025')
    for x in A: x.set_xlim(0, 2); x.set_ylabel('Magnitude (median = 0)'); x.set_xlabel('Turns of the pair, 5 h 44.6 min each'); x.legend(frameon=False, loc='upper center', ncol=2, fontsize=8.2, handletextpad=.2, columnspacing=.8, borderaxespad=0, bbox_to_anchor=(.5, 1.03))
    a.set_ylim(.72, -.32); b.set_ylim(.95, -.42)
    entry(2, 1, save(f, 2, '1-clock'), 'The measurements laid over one turn of the pair, drawn twice. Two dips per turn, the same in infrared and visible light: two stars that touch and hide each other in turn. The period is from the VSX list.',
          'Two plots. In each, two bands of points rise and fall like a smooth wave with two dips in every turn. The infrared data of NEOWISE and the visible light data of ZTF show the same wave.',
          [S_neo(44.1002, 36.6424), S_ztf(44.1002, 36.6424), S_vsx('1SWASP J025624.03+363832.7', 'type EW, period 0.239303 day')], [NEO, ZTF_], ['1-neowise', '1-ztf'], 'yes', 'Our own search had found half of this period (0.11965 day), because both dips look alike. One green ZTF point, 1.09 mag too faint and with a bad fit (misfit 6.2), lies outside the plot.')
    # --- 2
    def zig():
        import pickle
        S, *_ = pickle.load(open(os.path.join(RAW, 's2', 's.pkl'), 'rb')); n = max(len(q['E']) for q in S); return [s for s in S if 8.2 < s['m'] < 11.8 and s['eps'] < .011 and len(s['E']) == n]
    def visits():
        G = zig(); M = np.array([s['E'][:, 1] - s['m'] for s in G]) * 1000; M2 = np.array([s['E'][:, 3] - np.nanmedian(s['E'][:, 3]) for s in G]) * 1000; T = np.median([s['E'][:, 0] for s in G], 0); e = lambda M: 1.2533 * np.nanstd(M, 0) / np.sqrt(len(G))
        return ['mjd', 'year', 'w1_median_of_stars_thousandths_mag', 'w1_error', 'w2_median_of_stars_thousandths_mag', 'w2_error', 'stars'], [(round(float(t), 1), round(float(year(t)), 3), *(round(float(x), 2) for x in (a, b, c, d)), len(G)) for t, a, b, c, d in zip(T, np.median(M, 0), e(M), np.nanmedian(M2, 0), e(M2))]
    v = table(2, '2-visits', visits); w = table(2, '2-stars', lambda: (['ra_deg', 'dec_deg', 'w1_magnitude', 'zigzag_thousandths_mag'], [(round(float(s['ra']), 4), round(float(s['dec']), 4), round(float(s['m']), 2), round(float(s['alt']) * 1000, 3)) for s in zig()]))
    f, (a, b) = panels((150, 120)); a.axhline(0, color=LINE, lw=.7)
    for q, c, m, l in (('w2', GOLD, 's', 'W2'), ('w1', SOFT, 'o', 'W1')): a.plot(v['year'], v[f'{q}_median_of_stars_thousandths_mag'], color=c, lw=.8); pts(a, v['year'], v[f'{q}_median_of_stars_thousandths_mag'], v[f'{q}_error'], c, m, 3.6, l)
    a.set_ylim(23, -17); years(a, 2013.5, 2024.5, 2); a.set_ylabel('Change (0.001 mag)'); legend(a, loc='lower left', ncol=2); n = int(v['stars'][0]); head(a, f'The middle of {n} quiet stars, visit by visit'); y = w['zigzag_thousandths_mag']; dn = int((y < 0).sum())
    b.axhline(0, color=LINE, lw=.9); b.plot(w['w1_magnitude'], y, 'o', color=SOFT, ms=2.6); b.set_xlabel('Brightness of the star (W1 magnitude)'); b.set_ylabel('Zigzag in W1 (0.001 mag)'); head(b, f'Star by star: {dn} of {n} zigzag the same way')
    entry(2, 2, save(f, 2, '2-zigzag'), f'Quiet stars get fainter and brighter together, twice a year. {dn} of {n} do it in step, which separate stars cannot. So it comes from the telescope. The camera\'s temperature is named in its manual, not measured here.',
          f'Two plots. First, the middle value of {n} stars zigzags from visit to visit between 2014 and 2024, stronger in the band W2 and growing with time. Second, one dot per star: {dn} of {n} dots lie below zero, on the same side.',
          [S_neo(44.0717, 36.7428, .5, 12)], [NEO], ['2-visits', '2-stars'], 'partly', 'The figure shows that the stars do it together. That the changing temperature of the camera is the reason comes from the NEOWISE manual (section IV.2.d) for W2; for W1 it is only probable. Lines only join the visits. Quiet stars: W1 between 8.2 and 11.8, change between visits below 0.011 mag, seen at every visit.')
    # --- 3
    N = table(2, '3-neowise', star(43.60294, 36.84828)); Z = ztf_rel(2, '3-ztf', 's2/z_43.6029.csv'); k = Z['band'] == 'zr'; zt, zy, ze, zo = Z['mjd'][k], -2.5 * np.log10(Z['light_relative_to_median'][k]), Z['error_magnitude'][k], Z['ztf_object'][k]
    y = N['w1_magnitude'] - np.median(N['w1_magnitude']); ok = abs(y) < .166; vis = np.r_[0, np.cumsum(np.diff(N['mjd']) > 30)]; V = range(vis.max() + 1); T0 = 58000
    f, A = panels((110, 90, 90, 90), gap=62); a = A[0]
    pts(a, year(zt), zy, None, SOFT, 's', 1.4, f'ZTF red ({len(zt)})'); a.errorbar([year(N['mjd'][vis == i]).mean() for i in V], [np.median(y[vis == i]) for i in V], [1.2533 * y[(vis == i) & ok].std() / np.sqrt((vis == i).sum()) for i in V], fmt='o', color=GOLD, ms=4, elinewidth=1, label='NEOWISE W1, middle of each visit', zorder=4)
    a.set_ylim(.15, -.2); years(a, 2013.5, 2025.6, 2); a.legend(frameon=False, loc='upper left', fontsize=8.2, handletextpad=.2, borderaxespad=0, labelspacing=.2); head(a, 'The slow wave, in both archives')
    zf = zy.copy()
    for o in set(zo): j = np.flatnonzero(zo == o); zf[j] = [zy[i] - np.median(zy[j][abs(zt[j] - zt[i]) < 100]) for i in j]
    def f3(a, t, y, P, c, m, t_, L=.08):
        p = (t - T0) / P % 1; pts(a, p, y, None, c, m, 1.5); q = np.floor(p * 10).astype(int); B = range(10); a.errorbar((np.arange(10) + .5) / 10, [np.median(y[q == i]) for i in B], [1.2533 * y[q == i].std() / np.sqrt((q == i).sum()) for i in B], fmt='D', color=CHALK, ms=4, elinewidth=1.2, zorder=5); a.set_xlim(0, 1); a.set_ylim(L, -L); a.set_xlabel(f'Part of {t_}')
    nt = N['mjd']; nf = np.array([y[i] - np.median(y[abs(nt - nt[i]) <= 365]) for i in range(len(nt))])   # slow wave out: running median, one year to each side
    f3(A[1], nt[ok], y[ok], 22.658, GOLD, 'o', '22.7 days'); head(A[1], 'NEOWISE W1 as measured: 22.7 days'); f3(A[2], nt[ok], nf[ok], 22.658, GOLD, 'o', '22.7 days'); head(A[2], 'The slow wave taken out: hardly any left'); f3(A[3], zt, zf, 2.7102, SOFT, 's', '2.71 days'); head(A[3], 'ZTF red: a weak rhythm of 2.71 days')
    for x in A: x.set_ylabel('Mag. (median = 0)')
    entry(2, 3, save(f, 2, '3-slow-wave'), 'Both archives see the slow wave. Without it the 22.7 days nearly vanish, and ZTF does not show them: most probably no real rhythm. Spots or an eclipsing pair would fit; neither is shown. White marks: middle of each tenth.',
          'Four plots. The brightness drifts slowly over years in both archives, by about 0.1 magnitude in ZTF and about 0.04 in NEOWISE. Folded on 22.7 days NEOWISE shows a small wave as measured and a flat band once the slow wave is taken out. Folded on 2.71 days ZTF shows a small wave.',
          [S_neo(43.6029, 36.8483), S_ztf(43.6029, 36.8483)], [NEO, ZTF_], ['3-neowise', '3-ztf'], 'partly', f'Third plot: running median taken out, one year to each side; the wave falls from 0.014 to 0.003 mag. Last plot: running median of 200 days, each ZTF series for itself. ZTF shows nothing at 22.7 days either. Found on 31 December 2026 by Codex and calculated again by us; an earlier figure called it a weak rhythm. Gaia DR4 calls the star variable, class solar-like; that also is a computer\'s judgement.')
    NN = [S_neo(44.0717, 36.7428, .5, 12)]
    original(2, 0, 's2/per.png', 'strongest-rhythms', 'The 16 stars with the strongest rhythm, each folded on twice its best period. Up is brighter.', 'Sixteen small working plots of brightness against phase.', NN, [NEO], 'first look')
    original(2, 0, 's2/ep.png', 'visits', 'Forty curves of brightness by visit: strongest changes first, then the ones that alternate most. Across: days (MJD). Here the common zigzag was noticed.', 'Forty small working plots, many of them zigzag lines.', NN, [NEO], 'first look')
    original(2, 0, 's2/sky.png', 'map', 'Map of the bright sources, and their change between visits against brightness.', 'Two working plots: dots on the sky and a cloud of points.', NN, [NEO], 'first look')
    original(2, 0, 's2/b.png', 'three-things', 'The plot behind the three odd things: the zigzag of the field, the 0.11965-day clock, and the weak 22.7-day rhythm. In the last two: W1 left, W2 right.', 'Three working plots: two zigzag lines, a clear wave, and a weak cloud.', NN, [NEO], 'first look')
    original(2, 3, 's2/z3.png', 'ztf-star-3', 'Star 3 in ZTF: green, red and infrared over time above, folded on the best long period below. The slow wave is visible, a clean rhythm is not.', 'Six working plots of small points; the upper ones drift slowly.', [S_ztf(43.6029, 36.8483)], [ZTF_], 'after the first look')

# ================================================================ look 4
def look4():
    overview(4, ((140.0303, -16.0779, '1'), (139.9510, -15.7192, '2'), (139.4482, -16.3162, '3')), title='Look 4: the circle', credit=[UK, AAO],
             caption='The circle of look 4, one degree wide, on old red photographs. Marked: 1 the calm star that ZTF calls restless, 2 the pair that fades, 3 the object with two brightnesses.',
             alt='Photograph of a field of stars with a dashed circle. Mark 1 is at the lower left, 2 at the upper left, 3 near the bottom, right of the middle.')
    def gmag(name, sid, pat):
        def make():
            t, fl, e = gaia_curve(pat, sid); g = {x['source_id']: float(x['phot_g_mean_mag']) for x in raw('s4/g.csv')}[sid]; m = -2.5 * np.log10(fl / np.mean(fl)) + g
            return ['gaia_time_days', 'year', 'g_magnitude', 'error_magnitude'], [(f'{a:.4f}', f'{year(gaia_mjd(a)):.4f}', f'{b:.4f}', f'{1.0857 * c / d:.4f}') for a, b, c, d in zip(t, m, e, fl)]
        return table(4, name, make)
    # --- 1
    G = gmag('1-gaia', '5683274590639538048', 's4/lc_*.npz'); Z = ztf_rel(4, '1-ztf', 's4/z_140.0303.csv'); dz = -2.5 * np.log10(Z['light_relative_to_median']); g = G['g_magnitude'] - np.median(G['g_magnitude'])
    up, lo = dz < -.15, dz > .15; f, (a, b, c) = panels((80, 110, 120)); pts(a, G['year'], g, G['error_magnitude'], SOFT); head(a, f'Gaia: calm ({len(g)} measurements)'); assert up.sum() == 6 and lo.sum() == 1
    for q, m, l in (('zg', 's', 'green'), ('zr', 'o', 'red')):
        k = Z['band'] == q; n = k & ~up & ~lo; o = k & (up | lo); F = q == 'zr'
        pts(b, Z['year'][n], dz[n], Z['error_magnitude'][n], SOFT, m, 2, f'{l} ({k.sum()})', fill=F); pts(b, Z['year'][o], dz[o], None, GOLD, m, 5, fill=F, z=4)
        pts(c, Z['misfit_chi'][n], dz[n], None, SOFT, m, 2, fill=F); pts(c, Z['misfit_chi'][o], dz[o], Z['error_magnitude'][o], GOLD, m, 5, fill=F, z=4)
    head(b, 'ZTF: seven points jump out (yellow)'); legend(b, loc='upper right'); head(c, 'Six of them are bad fits'); c.set_xscale('log'); c.set_xticks([.3, 1, 3, 10, 30], ['0.3', '1', '3', '10', '30']); c.minorticks_off(); c.set_xlabel('Misfit of the star in its picture (1 = normal)'); c.annotate('one is not', (Z['misfit_chi'][lo][0], dz[lo][0]), (9, -3), textcoords='offset points', color=GOLD)
    for x in (a, b): years(x, 2014.3, 2025.6, 2)
    for x in (a, b, c): x.set_ylim(.35, -.62); x.set_ylabel('Mag. (median = 0)')
    entry(4, 1, save(f, 4, '1-calm-star'), 'ZTF is as calm as Gaia, except for seven points of 2018 and 2019. Six are too bright and come from pictures where the star fits badly. One faint point has a normal fit; we have no reason for it.',
          'Three plots on the same scale. Gaia from 2014 to 2019 is a flat line of points. ZTF from 2018 to 2025 is flat too, except six points far above and one below. Against the misfit number the six lie far to the right, at 7 to 22, and the one below lies among the normal points.',
          [S_gaia('5683274590639538048'), S_ztf(140.0303, -16.0779)], [GAIA, ZTF_], ['1-gaia', '1-ztf'], 'yes', 'Why these six pictures are bad was not looked at. The faint point (MJD 58480.48, end of December 2018, green, 0.25 mag too faint, misfit 0.77) is not named in our first notes. The cause (bad pictures) stays likely: without the six points the scatter in red falls from 0.052 to 0.018 mag and in green from 0.056 to 0.027; the faint point alone keeps green from 0.020.')
    # --- 2
    G = gmag('2-gaia', '5683319842414951936', 's4/lc_*.npz'); Z = ztf_rel(4, '2-ztf', 's4/z_139.9510.csv'); C = table(4, '1-ztf'); k = Z['band'] == 'zr'; zt, zm, ze = Z['mjd'][k], Z['magnitude'][k], Z['error_magnitude'][k]; gt = gaia_mjd(G['gaia_time_days'])
    P = 1 / .1443035744878767; f, (a, b, c) = panels((110, 110, 120)); pts(a, G['year'], G['g_magnitude'], G['error_magnitude'], GOLD, label=f'Gaia G ({len(gt)})', z=3); pts(a, year(zt), zm, ze, SOFT, 's', 2, f'ZTF red ({k.sum()})'); years(a, 2014.3, 2025.6, 2); a.set_ylabel('Magnitude'); a.set_ylim(17.5, 16.5); legend(a, loc='lower left', ncol=2); head(a, 'Deep dips, and a level that sinks')
    def med(t, m, W=365.25, s=58082.):
        R = []
        for i in range(-4, 9):
            q = (t >= s + i * W) & (t < s + (i + 1) * W)
            if q.sum() > 5: R.append((t[q].mean(), np.median(m[q]), 1.2533 * 1.4826 * np.median(abs(m[q] - np.median(m[q]))) / np.sqrt(q.sum()), q.sum()))
        return R
    kc = C['band'] == 'zr'; S3 = (('this pair, ZTF red', zt, zm, GOLD, 's'), ('this pair, Gaia', gt, G['g_magnitude'], GOLD, 'D'), ('calm star (thing 1), ZTF', C['mjd'][kc], C['magnitude'][kc], SOFT, 'o'))
    Y = table(4, '2-yearly', lambda: (['which', 'mjd', 'median_magnitude', 'error', 'measurements'], [(n, *(round(float(x), 4) for x in r)) for n, t, m, *_ in S3 for r in med(t, m)]))
    for n, _, _, c_, s in S3: q = Y['which'] == n; pts(b, year(Y['mjd'][q]), Y['median_magnitude'][q] - Y['median_magnitude'][q][0], Y['error'][q], c_, s, 4, n, fill=s != 'D')
    b.set_ylim(.32, -.04); years(b, 2014.3, 2025.6, 2); b.set_ylabel('Mag. (first year = 0)'); legend(b, loc='lower left'); head(b, 'Middle of each year: it fades, a neighbour does not')
    ph = lambda t: (t - 58800) / P % 1; run = lambda t, y: y - np.array([np.median(y[abs(t - q) < 200]) for q in t])
    pts(c, ph(zt), run(zt, zm), ze, SOFT, 's', 2, 'ZTF red'); pts(c, ph(gt), run(gt, G['g_magnitude']), G['error_magnitude'], GOLD, label='Gaia', z=3); c.set_ylim(.45, -.12); c.set_xlim(0, 1); c.set_ylabel('Mag. (level = 0)'); c.set_xlabel(f'Part of {P:.3f} days'); legend(c, loc='lower center', bbox_to_anchor=(.26, .02)); head(c, 'All dips fall on two moments of one turn')
    j = Y['which'] == 'this pair, ZTF red'; fade = Y['median_magnitude'][j][-1] - Y['median_magnitude'][j][0]
    entry(4, 2, save(f, 4, '2-fading-pair'), f'The dips come twice in every 6.93 days: two stars passing in front of each other. ZTF also sees the pair fade by {fade:.2f} magnitudes in seven years. Why it fades is not shown; growing spots are our guess.',
          'Three plots. First, points from two archives with a level that sinks and single deep dips. Second, middle values of about a year each: the pair falls steadily in ZTF and only in the last year in Gaia, the calm star stays level. Third, all points over one turn of 6.93 days: flat, with two narrow dips half a turn apart.',
          [S_gaia('5683319842414951936', what='epoch photometry and eclipsing binaries'), S_ztf(139.9510, -15.7192)], [GAIA, ZTF_], ['2-gaia', '2-ztf', '2-yearly', '1-ztf'], 'partly', 'Eclipses: shown. Fading: shown in ZTF. Gaia is nearly steady until 2018 and fainter only in 2019, from few measurements. Spots as the reason: not shown, a guess from other close pairs. Period from Gaia DR4. In the third plot the slow change was taken out (running median of 400 days). The middle values stand for about a year each, not for calendar years, and use all points, dips too; that is why Gaia in 2019 stands at 0.1. Without the dips it is 0.06 (7 measurements).')
    # --- 3
    def dis():
        from scipy.spatial import cKDTree
        z = [x for x in raw('s4/z.csv') if x['filtercode'] == 'zr' and float(x['ngoodobsrel']) > 40]; g = [x for x in raw('s4/g.csv') if x['bp_rp'] not in ('', 'null') and x['phot_rp_mean_mag'] not in ('', 'null')]; c = np.cos(np.radians(15.885)) * 3600
        t = cKDTree([(float(x['ra']) * c, float(x['dec']) * 3600) for x in z]); D, I = t.query([(float(x['ra']) * c, float(x['dec']) * 3600) for x in g])
        return ['which', 'gaia_colour_bp_minus_rp', 'ztf_red_minus_gaia_rp'], [('object 3' if x['source_id'] == '5682895564070486912' else 'field', f'{float(x["bp_rp"]):.2f}', f'{float(z[i]["medianmag"]) - float(x["phot_rp_mean_mag"]):.2f}') for x, d, i in zip(g, D, I) if d < 1.2]
    M = table(4, '3-comparison', dis); G = gmag('3-gaia', '5682895564070486912', 'ev/lc_5682895564070486912.npz'); Z = ztf_rel(4, '3-ztf', 's4/z_139.4482.csv'); f, (a, b) = panels((140, 170)); k = M['which'] == 'field'; x, y = M['gaia_colour_bp_minus_rp'], M['ztf_red_minus_gaia_rp']; ins = (x > 0) & (x < 4) & (y > -.6) & (y < 2.4)
    a.plot(x[k], y[k], '.', color=SOFT, ms=1.6, mew=0)
    zk = Z['band'] == 'zr'; t0, t1 = Z['year'][zk].min(), G['year'].max(); gk = G['year'] >= t0; zo = zk & (Z['year'] <= t1)
    dz = np.median(Z['magnitude'][zo]) - np.median(Z['magnitude'][zk]); dg = np.median(G['g_magnitude'][gk]) - 2.5 * -np.log10(np.mean(10 ** (-.4 * G['g_magnitude']))) ; same = y[~k][0] + dz - dg; near = k & (abs(x - x[~k][0]) < .06); band = np.median(y[near])
    table(4, '3-same-years', lambda: (['what', 'magnitude'], [('ZTF red minus Gaia RP, all years', f'{y[~k][0]:.2f}'), ('change of ZTF red when only the shared years are used', f'{dz:.3f}'), ('change of Gaia G when only the shared years are used', f'{dg:.3f}'), ('ZTF red minus Gaia RP, shared years only', f'{same:.2f}'), (f'middle of {near.sum()} field objects of the same colour', f'{band:.2f}'), ('scatter of these objects', f'{1.4826 * np.median(abs(y[near] - band)):.2f}')]))
    a.plot(x[~k], [same], 'D', mfc='none', mec=GOLD, mew=1.4, ms=6, zorder=5); a.annotate('same years only', (x[~k][0], same), (.12, 1.5), textcoords='data', color=GOLD, arrowprops=dict(arrowstyle='-', color=GOLD, lw=.8, shrinkB=4))
    a.plot(x[~k], y[~k], 'D', color=GOLD, ms=6); a.annotate('object 3', (x[~k][0], y[~k][0]), (7, 8), textcoords='offset points', color=GOLD, weight=700); a.set_xlim(0, 4); a.set_ylim(2.4, -.6); a.set_xlabel('Colour in Gaia (BP minus RP, magnitudes)'); a.set_ylabel('ZTF red minus Gaia RP'); head(a, f'Why it seemed odd: off the band of {k.sum():,} stars')
    for q, m, l in (('zg', 's', 'ZTF green'), ('zr', 'o', 'ZTF red')): j = Z['band'] == q; pts(b, Z['year'][j], Z['magnitude'][j], None, SOFT, m, 1.8, f'{l} ({j.sum()})', fill=q == 'zr')
    pts(b, G['year'], G['g_magnitude'], G['error_magnitude'], GOLD, 'D', 2.6, f'Gaia G ({len(G["year"])})', z=4); b.invert_yaxis(); years(b, 2014.3, 2025.6, 2); b.set_ylabel('Magnitude'); legend(b, loc='upper left', markerscale=1.6); head(b, 'Checked afterwards: it changes for years')
    entry(4, 3, save(f, 4, '3-quasar'), 'Over all years ZTF sees the object too bright. With an estimate for the years both archives looked (2018 to 2019) it lies about where others of its colour lie. So it probably changed. That it is a quasar is Gaia\'s judgement, not shown here.',
          'Two plots. First, a narrow band of stars and one filled yellow mark off the band, on the bright side. An open mark for the shared years only lies in the band. Second, brightness over time: Gaia values from 2014 to 2019 and ZTF values that rise from 2018 to 2023 by about half a magnitude and then fall a little.',
          [S_gaia('5682895564070486912', what='epoch photometry and quasar candidates', later=True), S_ztf(139.4482, -16.3162)], [GAIA, ZTF_], ['3-comparison', '3-same-years', '3-gaia', '3-ztf'], 'partly', f'Shown: the disagreement goes away when only the shared years are compared ({same:.2f} against {band:.2f} for {near.sum()} objects of the same colour). Tried afterwards; it is an estimate: it assumes that the Gaia RP light changed as much as the G light, which was not measured. With the middle instead of the mean of the G light the value is up to 0.04 larger. Not shown: that it is a quasar (Gaia gives a probability above 0.999 and redshift 0.51). The Gaia curve of this object was not loaded in the look; it was added later, for this figure. {int((~ins).sum())} objects lie outside the first plot and are in the CSV. No spectrum of our own; G, green and red are different bands, so their heights cannot be compared directly.')
    GZ = [S_field(4, 'source table and epoch photometry'), src('NASA/IPAC Infrared Science Archive', 'ZTF objects table', 'objects of the field', url='https://irsa.ipac.caltech.edu/TAP/sync?FORMAT=csv&QUERY=' + Q("SELECT TOP 5 oid,ra,dec,filtercode,ngoodobsrel,medianmag,magrms FROM ztf_objects_dr24 WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',139.4482,-16.3162,0.001))=1"))]; c2 = [GAIA, ZTF_]; p4 = '5683319842414951936'
    original(4, 0, 's4/cmp.png', 'comparison', 'Gaia against ZTF for the whole field: restlessness in both (left), brightness difference by colour (middle), disagreement in two colours (right).', 'Three working plots with clouds of points.', GZ, c2, 'first look')
    original(4, 0, 's4/lc.png', 'curves', 'The 42 Gaia light curves the agent looked at: restless in Gaia only, restless in ZTF only, restless in both. Empty boxes: curve not loaded.', 'Forty-two small working plots of light over time, some of them empty.', [S_field(4, 'epoch photometry')], [GAIA], 'first look')
    original(4, 0, 's4/three.png', 'three-things', 'The three things in full. Rows: things 1, 2, 3. Columns: Gaia, ZTF green, ZTF red. The Gaia curve of the third was not loaded, so its box is empty.', 'Nine working plots of brightness over time, one of them empty.', [S_gaia('5683274590639538048', p4, '5682895564070486912'), S_ztf(140.0303, -16.0779), S_ztf(139.9510, -15.7192), S_ztf(139.4482, -16.3162)], c2, 'after the first look')
    original(4, 2, 's4/bls.png', 'dip-search', 'Search for the period of the dips in thing 2: folded on 3.465 days (left) and on twice that (right), where two different dips appear.', 'Two working plots: one narrow dip on the left, two on the right.', [S_gaia(p4), S_ztf(139.9510, -15.7192)], c2, 'after the first look')
    original(4, 2, 's4/fold.png', 'three-periods', 'Thing 2 folded on the period in the VSX list (left), on ours (middle) and on half of ours (right). Only the last two gather the dips.', 'Three working plots; the dips are scattered on the left and gathered in the others.', [S_gaia(p4), S_ztf(139.9510, -15.7192)], c2, 'after the first look')

# ================================================================ look 5
def look5():
    def rhythms():
        import pickle
        R, k, I, ex = pickle.load(open(os.path.join(RAW, 's5', 'r.pkl'), 'rb')); g = raw('s5/g.csv')
        return ['source_id', 'ra_deg', 'dec_deg', 'best_period_days', 'strength_0_to_1'], [('Gaia DR4 ' + g[I[r[2]]]['source_id'], f'{float(g[I[r[2]]]["ra"]):.5f}', f'{float(g[I[r[2]]]["dec"]):.5f}', f'{r[1]:.5f}', f'{r[0]:.3f}') for r in R]
    R = table(5, '1-rhythms', rhythms); p = R['best_period_days']; same = (p > 31) & (p < 31.9)
    overview(5, ((81.5094, 7.8817, '2'), (81.1622, 7.6370, '3'), (81.2725, 7.6709, '3'), (81.2092, 7.5517, '3')), list(zip(R['ra_deg'][same], R['dec_deg'][same])), title='Look 5: the circle', credit=[POSS2],
             caption=f'The circle of look 5, one degree wide, on old red photographs. Rings: the {same.sum()} stars with the 31.4-day rhythm (thing 1). 2: blue star. 3: quick pairs. Hardly any curves were loaded for the right half.',
             alt=f'Photograph of a crowded field with a dashed circle. {same.sum()} small rings are spread over its left half. Mark 2 is near the left edge, three marks 3 lie left below the middle.')
    # --- 1
    sid = '3337193269780968064'; t = flux_vs(5, '1-gaia', sid, 's5/lc_*.npz', 'ev/scan5.csv', 81.38351, 7.58454); Z = ztf_rel(5, '1-ztf', 's5/z_81.3835.csv', ('zr',)); f, A = panels((110, 100, 100, 110)); a, b, c, d = A; B = np.arange(0, 40.1, .4)
    a.hist(p[(p < 40) & ~same], B, color=SOFT); a.hist(p[same], B, color=GOLD); a.set_xlim(0, 40); a.set_xlabel('Best rhythm of each star (days)'); a.set_ylabel('Stars'); a.text(30, 20, f'{same.sum()} stars\nat 31.4 days', color=GOLD, weight=700, ha='right'); head(a, f'Why it seemed odd: {len(p)} restless stars')
    P = 31.41; T0 = 58000; ph = ((gaia_mjd(t['gaia_time_days']) - T0) / P) % 1; pz = ((Z['mjd'] - T0) / P) % 1
    pts(b, ph, t['light_relative_to_median'], t['error'], GOLD); head(b, f'One of them in Gaia ({len(ph)} measurements)'); pts(c, pz, Z['light_relative_to_median'], Z['error_magnitude'] / 1.0857, SOFT, 's', 1.8); head(c, f'The same star in ZTF, red ({len(pz)}): no rhythm')
    for x in (b, c): x.set_xlim(0, 1); x.set_xlabel('Part of 31.41 days')
    pts(d, t['direction_of_pass_deg'], t['light_relative_to_median'], t['error'], GOLD); d.set_xlim(0, 180); d.set_xticks(range(0, 181, 45)); d.set_xlabel('Direction in which Gaia passed (degrees)'); head(d, 'Checked afterwards: Gaia by direction')
    for x in (b, c, d): x.set_ylim(.94, 1.06); x.set_ylabel('Light (median = 1)')
    off = int((abs(Z['light_relative_to_median'] - 1) > .06).sum())
    entry(5, 1, save(f, 5, '1-same-rhythm'), f'{same.sum()} Gaia entries share one rhythm. ZTF does not see it in the star shown. In Gaia its light follows the direction of the pass, and that direction comes back in a regular way. So the rhythm most probably comes from Gaia, not from the stars.',
          f'Four plots. Best rhythms of {len(p)} stars, with a tall yellow bar of {same.sum()} at 31.4 days. One star folded on 31.41 days: a clear wave in Gaia, a flat band in ZTF. The Gaia light against direction of pass: smooth, high near 0 and 180 degrees and low toward 45 and 135.',
          [S_gaia(sid), S_scan(81.3835, 7.5845), S_ztf(81.3835, 7.5845)], [GAIA, ZTF_], ['1-rhythms', '1-gaia', '1-ztf'], 'yes', SCAN_NOTE + f' Shown for one star; two more were tested and look the same (81.2842 and 81.4987). Our first notes say about 33 stars; between 31 and 31.9 days there are {same.sum()}. {(p >= 40).sum()} stars with longer rhythms are outside the first plot. {off} ZTF points lie outside the third. How weak a rhythm ZTF would show, calculated later for this star: at 31.41 days ZTF gives a wave of 0.001 +/- 0.0008 mag, against about 2% in Gaia.')
    # --- 2
    s2 = '3337274461842505216'; t = flux_vs(5, '2-gaia', s2, 's5/lc_*.npz', 'ev/scan5.csv', 81.50943, 7.88167)
    def tess():
        from astropy.io import fits; O = []
        for q in sorted(glob.glob(os.path.join(RAW, 's5', '*lc.fits'))):
            h = fits.open(q); d = h[1].data; k = (d['QUALITY'] == 0) & np.isfinite(d['SAP_FLUX']); x, y = d['TIME'][k].astype(float), d['SAP_FLUX'][k].astype(float); y /= np.median(y); s = h[0].header['SECTOR']; b = np.floor(x * 24).astype(int)
            for i in np.unique(b): j = b == i; O.append((s, f'{x[j].mean():.4f}', f'{year(x[j].mean() + 56999.5):.4f}', f'{y[j].mean():.5f}', int(j.sum())))
        return ['sector', 'btjd_days', 'year', 'light_relative_to_median', 'exposures_averaged'], sorted(O, key=lambda r: float(r[1]))
    S = table(5, '2-tess', tess); P = 1.264302; f, (a, b, c) = panels((110, 100, 120)); T0 = 58000.; ph = ((gaia_mjd(t['gaia_time_days']) - T0) / P) % 1; y = t['light_relative_to_median']
    pts(a, np.r_[ph, ph + 1], np.r_[y, y], np.r_[t['error'], t['error']], GOLD, s=3); a.set_xlim(0, 2); a.set_xlabel('Turns of 1.26430 days'); head(a, f'Why it seemed odd: Gaia, {len(y)} measurements'); j = S['sector'] == S['sector'][0]; pts(b, S['btjd_days'][j] - S['btjd_days'][j][0], S['light_relative_to_median'][j], None, SOFT, 'o', 1.8); b.set_xlabel(f'Days from {cal(S["btjd_days"][j][0] + 56999.5, True)}'); head(b, 'TESS, one run, averaged over each hour')
    for s, m, c_ in zip(np.unique(S['sector']), 'os^', (SOFT, GOLD, CHALK)):
        j = S['sector'] == s; x, q = S['btjd_days'][j], S['light_relative_to_median'][j]; r = np.array([q[abs(x - u) < P / 2].mean() if (abs(x - u) < P / 2).sum() > 24 else np.nan for u in x]); pts(c, ((x + 56999.5 - T0) / P) % 1, q / r, None, c_, m, 1.7, cal(x[0] + 56999.5), fill=m == 'o', alpha=.8)
    c.set_xlim(0, 1); c.set_xlabel('Part of 1.26430 days'); legend(c, loc='upper left', ncol=3, markerscale=2, columnspacing=.8); head(c, 'Three TESS runs: the same swing for years')
    for x in (a, b): x.set_ylabel('Light (median = 1)')
    c.set_ylabel('Light (level = 1)'); c.set_ylim(.97, 1.04)
    T_ = [f'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/tess-spoc/s{n}/target/0000/0003/6568/9775/hlsp_tess-spoc_tess_phot_0000000365689775-s{n}_tess_v1_lc.fits' for n in ('0006', '0032')] + ['https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:TESS/product/tess2025312202959-s0098-0000000365689775-0298-s_lc.fits']
    S_t = src('MAST at STScI', 'TESS sectors 6, 32 and 98', 'TIC 365689775', url=T_)
    entry(5, 2, save(f, 5, '2-blue-clock'), 'Gaia and TESS see the same smooth swing for years. So it is the star itself. That chemical patches turning in and out of view cause it comes from published lists of such stars, not from this figure.',
          'Three plots. Gaia light folded on 1.264 days is a smooth wave of about 1.5 percent to each side. TESS light over 21 days shows some 17 even swings. Three TESS runs from three different years, folded, show the same wave.',
          [S_gaia(s2), S_t, src('VizieR', 'J/A+A/640/A40 and J/A+A/676/A55', 'HD 243635', url=['https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A%2BA/640/A40', 'https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A%2BA/676/A55'])], [GAIA, TESS], ['2-gaia', '2-tess'], 'partly', 'The swing and its steadiness are shown. The chemical patches rest on the two published lists (B9 V star with too much chromium and europium; period 1.26389 days). TESS: averages of one hour; in the third plot each point is divided by the mean of one turn around it, to take out slow drifts. One Gaia point lies below the wave by about twice its error; it is drawn.')
    # --- 3
    T = (('81.1622', .14615), ('81.2725', .14928), ('81.2092', .15043)); f, A = panels((105, 105, 105), gap=40); ids = []; ZS = []
    for i, (a, (n, half)) in enumerate(zip(A, T), 1):
        j = np.flatnonzero((abs(p - half) < 2e-5) & (abs(R['ra_deg'] - float(n)) < 2e-4))[0]; sid = R['source_id'][j].split()[-1]; ids.append(sid); ZS.append(S_ztf(float(n), round(float(R['dec_deg'][j]), 4)))
        G = flux_vs(5, f'3-gaia-{i}', sid, 's5/lc_*.npz', 'ev/scan5.csv', R['ra_deg'][j], R['dec_deg'][j]); Z = ztf_rel(5, f'3-ztf-{i}', f's5/z_{n}.csv', ('zr',)); P2 = 2 * p[j]
        ref = lambda m: ((m - 58000) / P2) % 1; pts(a, ref(Z['mjd']), Z['light_relative_to_median'], None, SOFT, 's', 1.5, f'ZTF red ({len(Z["mjd"])})'); pts(a, ref(gaia_mjd(G['gaia_time_days'])), G['light_relative_to_median'], G['error'], GOLD, s=3, label=f'Gaia ({len(G["year"])})', z=3)
        a.set_xlim(0, 1); a.set_ylim(.5, 1.35); a.set_ylabel('Light (median = 1)'); legend(a, loc='lower left', ncol=2, markerscale=1.6, borderaxespad=.1); head(a, f'Star at {n}: one turn = {P2:.4f} days')
    A[2].set_xlabel('Part of one turn')
    entry(5, 3, save(f, 5, '3-three-pairs'), 'Each star folded on twice its rhythm: two dips per turn, in Gaia and in ZTF. Pairs that eclipse each other look like that, and lists call them so. Doubling the rhythm always gives two dips, so one pulsing star is not excluded.',
          'Three plots, one per star. In each, the light rises and falls twice in one turn of about 0.3 days. Yellow Gaia points and pale ZTF points show waves of the same shape, moved a little against each other.',
          [S_gaia(*ids, what='epoch photometry and eclipsing binaries')] + ZS, [GAIA, ZTF_], [f'3-{k}-{i}' for i in (1, 2, 3) for k in ('gaia', 'ztf')], 'partly', 'The rhythm is confirmed by two archives. In the picture the two waves are moved against each other by about 0.09 to 0.17 of a turn. Checked later: this comes mostly from rounding the rhythm to five decimals. With the finer rhythm they lie within 0.05 of a turn. That these are pairs rests on the lists (the first two in VSX, the third in Gaia DR4), because both dips look alike. That the three lie close together by chance was not tested with numbers. ZTF error bars are in the CSV and not drawn. Points outside 0.5 to 1.35 are in the CSV.')
    original(5, 0, 's5/per.png', 'strongest-rhythms', 'The 36 strongest rhythms, each folded on its best period and drawn twice. Many boxes say 31.4 days: here thing 1 was noticed. Up is brighter.', 'Thirty-six small working plots of brightness against phase, some smooth waves, some in steps.', [S_field(5, 'epoch photometry')], [GAIA], 'first look')
    original(5, 0, 's5/sky.png', 'map', 'Map of all sources of the field: the bright ones (left) and all (right). The agent looked for rows, rings and grids and saw none.', 'Two working plots of round star fields made of dots.', [S_field(5, 'source table')], [GAIA], 'first look')
    original(5, 2, 's5/tess.png', 'tess', 'Thing 2 in TESS: three runs above; below, TESS folded on one turn, on two turns, and Gaia folded on one turn.', 'Six working plots: even swings above, folded waves below.', [S_t, S_gaia(s2)], [TESS, GAIA], 'after the first look')
    for n, d, o, w in (('81.2842', 7.7416, 1, 'a star with the 31.4-day rhythm in Gaia'), ('81.3835', 7.5845, 1, 'another star with the 31.4-day rhythm in Gaia'), ('81.2092', 7.5517, 3, 'the third quick star')):
        original(5, o, f's5/z_{n}.png', f'ztf-{n}', f'ZTF of {n}, {w}: over time above, folded on ZTF\'s own best period below.' + (' No 31.4 days.' if o == 1 else ' In red the 0.1504 days come back.'), f'Star {n}: working plots of small points, green left and red next to it; the boxes on the right are empty because there are no infrared data.', [S_ztf(float(n), d)], [ZTF_], 'after the first look')

LOOKS = {1: look1, 2: look2, 3: look3, 4: look4, 5: look5}

def busy(e):
    """Says in link_note which archive did not answer when its address was opened."""
    b = sorted({l['what'].split(',')[0] + f" ({l['answer']})" for l in e['source_links'] if l.get('answer', 200) != 200}); t = 'Did not answer properly when we opened the address: '
    n = (e.get('link_note') or '').split(t)[0].strip()
    if b: n = (n + ' ' + t + ', '.join(b) + '. The address may work at another time.').strip()
    if n: e['link_note'] = n
    else: e.pop('link_note', None)

def links(figs):
    """Opens every address that has not answered well yet (only the first bytes) and notes answer code and time."""
    seen = {}
    for e in figs:
        for l in e['source_links']:
            u = l['url']
            if l.get('answer') == 200: continue
            if u not in seen:
                when = time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())
                try:
                    with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (link check)'}), timeout=60) as a: h = a.read(200); seen[u] = (a.status, when, h)
                except urllib.error.HTTPError as x: seen[u] = (x.code, when, b'')
                except Exception as x: seen[u] = (f'no answer ({type(x).__name__})', when, b'')
                print(when[11:16], seen[u][0], u[:130], seen[u][2][:50], flush=True)
            l['answer'], l['opened'] = seen[u][:2]
            if b'ERROR' in seen[u][2] or b'<VOTABLE' in seen[u][2] or b'"title": "Unknown' in seen[u][2]: l['answer'] = f'{seen[u][0]}, but the text says error'

if __name__ == '__main__':
    p = os.path.join(OUT, 'index.json'); old = json.load(open(p))['figures'] if os.path.exists(p) else []
    if sys.argv[1:] == ['links']: links(old); [busy(e) for e in old]; keep = old
    else:
        want = [int(x) for x in sys.argv[1:]] or sorted(LOOKS)
        for n in want: LOOKS[n]()
        known = {l['url']: l for e in old for l in e.get('source_links', []) if 'answer' in l}
        for e in INDEX:
            for l in e['source_links']: l.update({k: known[l['url']][k] for k in ('answer', 'opened') if l['url'] in known})
            busy(e)
        keep = [e for e in old if e['look'] not in want] + INDEX; keep.sort(key=lambda e: (e['look'], e['kind'] == 'original', e['odd']))
    json.dump(dict(about='Evidence for the looks. kind: redrawn = drawn new from the archive data by trials/random/figures.py; original = a working picture made during the look; its label says whether and when the agent opened it. odd: 0 = the whole look, 1 to 3 = the odd thing with this number. carries_the_cause: yes, partly or no. source_links: public addresses of the same data, opened by us, with the answer code and the time; link_note: where there is no direct address.', figures=keep), open(p, 'w'), indent=1, ensure_ascii=False)
    print(len(keep), 'entries', sum(os.path.getsize(x) for x in glob.glob(OUT + '/**/*', recursive=True) if os.path.isfile(x)) // 1000, 'kB')

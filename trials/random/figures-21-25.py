"""Draws the evidence figures for looks 21 to 25 and writes the numbers behind them.

    python trials/random/figures-21-25.py            all looks
    python trials/random/figures-21-25.py 23         only look 23
    python trials/random/figures-21-25.py links      opens every address and notes the answer

Same helpers and form as figures.py, figures-06-10.py and figures-11-15.py. Raw data: data/next-21-25 (unpacked from
data/kept/look-21 to look-25; ev/ = fetched on 31 December 2026, every question in ev/asked.csv, programs in prog/).
Every number used in the texts is printed; python trials/random/figures-21-25.py > data/next-21-25/ev/numbers.txt
For the page font: PYTHONPATH with brotli.
"""
import csv, importlib.util, io, json, os, sys, warnings
import numpy as np
from PIL import Image
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('f11', os.path.join(HERE, 'figures-11-15.py')); S11 = importlib.util.module_from_spec(_s); _s.loader.exec_module(S11)
F, S6 = S11.F, S11.S6; F.RAW = RAW = S6.RAW = S11.RAW = os.path.join(F.ROOT, 'data', 'next-21-25'); OUT = F.OUT; INDEX = F.INDEX
for k in 'plt panels head pts legend year years table src original save entry mark HIPS TAP Q GOLD SOFT CHALK LINE BG'.split(): globals()[k] = getattr(F, k)
for k in 'PS1 LEG CDS TWO GAIA ZTF_ WIS POSS2 SPX H S_hips S_ztf photo overview'.split(): globals()[k] = getattr(S6, k)
S11.GAIA = GAIA
NEW = '31 December 2026'
EROS = 'Data: eROSITA-DE DR1 (SRG/eROSITA, MPE), through HEASARC. Figure: findintelligentlife'
SWI = 'Data: Swift XRT, NASA, through HEASARC. Figure: findintelligentlife'
COD = 'Second count: Codex (OpenAI). Figure: findintelligentlife'
DEC = 'Data: single exposures of the Dark Energy Camera, NOIRLab, through the Legacy Surveys viewer. Figure: findintelligentlife'
TMN = 'Data: 2MASS and AllWISE, IRSA. Figure: findintelligentlife'
F.FIELD.update({21: (131.0582, -70.4024), 22: (198.6280, 8.2451), 23: (285.9258, -12.3291), 24: (141.9927, -28.0370), 25: (161.0882, -30.9389)})
_G = 'Gaia DR4 '
CLOCK, TWA, TWB = '3731604991359026304', '3731587296093516800', '3731598634807025792'
GONE, STEP, JA, JB = '4198645099569044096', '4198641732320470016', '4198643411625100288', '4198644962130088448'
PL = {(21, 1): (131.2662, -70.4793), (22, 1): (198.58961, 8.41421), (22, '2a'): (198.77296, 8.24479), (22, '2b'): (198.69037, 8.38024), (23, 1): (285.85766, -12.30062), (23, 2): (286.09977, -12.35416), (23, '3a'): (286.08113, -12.27083), (23, '3b'): (285.84102, -12.32153),
      (24, 1): (141.82442, -27.96995), (24, 2): (141.86772, -28.00104), (24, 3): (142.16490, -28.01153), (25, 1): (161.0640, -31.0301), (25, 2): (160.9384, -30.9622)}
F.OBJECT.update({(21, 1): 'No name found: a wide patch of soft X-rays', (22, 1): _G + CLOCK, (22, 2): _G + TWA + ' and ' + _G + TWB, (23, 1): _G + GONE, (23, 2): _G + STEP, (23, 3): _G + JA + ' and ' + _G + JB,
    (24, 1): 'LEDA 139193 (SIMBAD)', (24, 2): 'AllWISE J092728.25-280003.7', (24, 3): 'AllWISE J092839.57-280041.5', (25, 1): 'No object: Dark Energy Camera exposure 614870', (25, 2): 'No object: Dark Energy Camera exposure 627871'})
def opened(path):
    t = [x['time_utc'] for x in csv.DictReader(open(os.path.join(HERE, 'kept/pictures-opened-21-25.csv'))) if x['file'].endswith('/data/random/' + path)]
    if path == 's21/pic_glow.png': t = [x for x in t if x[11:16] >= '20:01']      # the try at 19:55 failed, the file was not there yet
    return max(t) if path == 's25/pic_single.png' else min(t) if t else None        # pic_single.png was drawn again; only the last version is kept
F.opened = opened
def rd(p): return list(csv.DictReader(open(os.path.join(RAW, p))))
def im(p): return Image.open(os.path.join(RAW, p))
num = lambda x: float(x) if x not in ('', 'null', None) else np.nan
S = src
def S_gaia(*ids, what='source table', later=None): return src('ESA Gaia Archive', 'Gaia DR4, ' + what, ', '.join(_G + i for i in ids), url=TAP(f"SELECT source_id,ra,dec,parallax,parallax_error,ruwe,phot_g_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE source_id IN ({','.join(ids)})"), link_note='The curves come from the bulk files of Gaia DR4. The address leads to the entries of the stars.' if 'epoch' in what else None, later=later, day=NEW if later else F.DAY)
def S_scan(ra, de): return src('ESA Gaia Archive', 'Gaia DR4, commanded_scan_law', f'passes near {ra} {de:+}', day=NEW, link_note='No direct link: the query needs a waiting job at the Gaia archive. Table gaiadr4.commanded_scan_law.', later=True)
def S_pic(k, o, w, n=480, later='The agent saw this place in another cut-out of the same survey; this one was fetched for the figure.'): x = S_hips(*H[k], *PL[o], w / 3600, n, later); x['downloaded'] = NEW; return x
def direction(fn, t, ra, de):
    """Direction in which Gaia crossed the place at each time: degrees from north to east, 0 to 180."""
    r = rd(fn); T, A, X, Y = (np.array([float(x[k + f]) for f in ('_fov1', '_fov2') for x in r]) for k in ('bjd', 'scan_angle', 'ra', 'dec')); s = np.hypot((X - ra) * np.cos(np.radians(de)), Y - de); o = []
    for x in t: m = np.flatnonzero((abs(T - x) < .03) & (s < .8)); o.append(A[m[s[m].argmin()]] % 180 if len(m) else np.nan)
    return np.array(o)
_LC = {}
def curve(look, s):
    """Gaia light as a share of the star's usual light (median)."""
    if look not in _LC: _LC[look] = dict(np.load(os.path.join(RAW, f's{look}/lc.npz')))
    z = _LC[look]; k = z['sid'] == int(s); t, f, e = (z[q][k].astype(float) for q in 'tfe'); g = np.isfinite(t + f + e) & (f > 0); t, f, e = t[g], f[g], e[g]; o = np.argsort(t); m = np.median(f); return t[o], f[o] / m, e[o] / m
def dr4(t): return year(F.gaia_mjd(t))
def day(t): return F.cal(float(F.gaia_mjd(t)), True)
def ztf(p):
    """ZTF light as a share of the median of each of its series."""
    r = rd(p); t, m, e = (np.array([float(x[k]) for x in r]) for k in ('mjd', 'mag', 'magerr')); o = np.array([x['oid'] for x in r]); f = np.zeros(len(t))
    for q in set(o): w = o == q; f[w] = 10 ** (-.4 * (m[w] - np.median(m[w])))
    return t, f, e * .921 * f
def mid(x): return np.median(x), 1.2533 * np.std(x, ddof=1) / np.sqrt(len(x))

# ================================================================ look 21
RA0, DE0 = F.FIELD[21]
def tan(ra, de, a0=RA0, d0=DE0):
    a, d, a0, d0 = map(np.radians, (ra, de, a0, d0)); c = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a - a0)
    return np.degrees(np.cos(d) * np.sin(a - a0) / c) * 60, np.degrees((np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a - a0)) / c) * 60
def photons():
    p = os.path.join(RAW, 'ev', 'wide21.npz')
    if not os.path.exists(p):
        from astropy.io import fits
        e = fits.open(os.path.join(RAW, 's21/raw/em01_129159_020_EventList_c010.fits.gz'))[1].data; x, y = tan(e['RA'], e['DEC']); k = np.hypot(x, y) < 26; np.savez(p, x=x[k], y=y[k], E=e['PI'][k] / 1000., T=e['TIME'][k])
    z = np.load(p); return z['x'], z['y'], z['E'], z['T']
def look21():
    from scipy.ndimage import gaussian_filter
    overview(21, ((*PL[21, 1], '1'),), 'Look 21: the circle', 'The circle of look 21, 0.4 degrees wide, on old red photographs of visible light. Marked: the place of the weak X-ray patch. In visible light nothing marks it.', 'Photograph of a dense star field with a dashed circle. Mark 1 is below the middle, a little to the left, among ordinary stars.')
    INDEX[-1]['sources'][0]['downloaded'] = NEW; INDEX[-1]['credit'] = [F.UK, F.AAO, CDS]
    x, y, E, T = photons(); soft = (E >= .6) & (E < 2.3); cx, cy = map(float, tan(*PL[21, 1])); kx, ky = map(float, tan(131.2832, -70.5273)); R0 = 200 / 60
    print(21, 'our middle', round(cx, 2), round(cy, 2), 'Codex', round(kx, 2), round(ky, 2), 'apart arcmin', round(np.hypot(cx - kx, cy - ky), 2))
    PTS = [(float(o['x']) / 60, float(o['y']) / 60) for o in rd('s21/blobs.csv')] + [(185 / 60, 750 / 60), (325 / 60, -700 / 60), (820 / 60, -75 / 60), (750 / 60, -2)]
    def rings():
        """As in g_glow.py: photons of 0.6 to 2.3 keV around the middle, 45 arcsec around strong points left out."""
        free = lambda a, b: np.all([np.hypot(a - p, b - q) > .75 for p, q in PTS], 0) & (np.hypot(a, b) < 800 / 60); g = np.arange(-800, 801, 5.) / 60; GX, GY = np.meshgrid(g, g); FR = free(GX, GY); d = np.hypot(x - cx, y - cy)[soft & free(x, y)]; D = np.hypot(GX - cx, GY - cy)[FR]; o = []
        for a in range(0, 400, 50): A = ((D >= a / 60) & (D < (a + 50) / 60)).sum() * 25 / 3600; n = ((d >= a / 60) & (d < (a + 50) / 60)).sum(); o.append((a, a + 50, int(n), round(A, 2), round(n / A, 2), round(np.sqrt(n) / A, 2)))
        return ['from_arcsec', 'to_arcsec', 'photons', 'square_arcmin', 'photons_per_square_arcmin', 'error'], o
    r = table(21, '1-rings', rings); i = r['to_arcsec'] <= 200; n, a, nb, ab = r['photons'][i].sum(), r['square_arcmin'][i].sum(), r['photons'][~i].sum(), r['square_arcmin'][~i].sum(); ex, er = n - nb / ab * a, np.sqrt(n + nb * (a / ab) ** 2); print(21, 'rings: inside 200 arcsec', n, 'expected %.1f, excess %.0f +- %.0f, %.1f sigma, background %.2f' % (nb / ab * a, ex, er, ex / er, nb / ab))
    f = plt.figure(figsize=(3.2, 5.2)); W = 14.5; b = np.arange(-W, W + .01, .15); J = gaussian_filter(np.histogram2d(y[soft], x[soft], [b, b])[0], .55 / .15)
    a = f.add_axes([0, 1 - 342 / 520, 1, 320 / 520]); a.imshow(J, origin='lower', extent=[-W, W, -W, W], cmap='bone', vmin=0, vmax=np.percentile(J, 99.3), interpolation='bilinear'); a.set_xlim(W, -W); a.set_ylim(-W, W); a.set_axis_off(); f.text(6 / 320, 1 - 16 / 520, 'Soft X-rays, 0.6 to 2.3 keV', weight=700, size=9.4)
    w = np.linspace(0, 2 * np.pi, 200); a.plot(cx + R0 * np.cos(w), cy + R0 * np.sin(w), color=GOLD, lw=1.4); a.plot(kx + 6 * np.cos(w), ky + 6 * np.sin(w), color=CHALK, lw=1, ls=(0, (4, 3))); a.plot([13.8, 8.8], [-13.9, -13.9], color=CHALK, lw=1.6, solid_capstyle='butt'); a.text(8.4, -13.9, '5 arcmin', va='center', size=8.6, bbox=dict(fc='#000000', ec='none', alpha=.6, pad=1)); a.text(cx - 3.2, cy + 2.6, 'ours', color=GOLD, size=9, weight=700, bbox=dict(fc='#000000', ec='none', alpha=.6, pad=1)); a.text(kx - 4.4, ky - 5, 'Codex', size=9, weight=700, bbox=dict(fc='#000000', ec='none', alpha=.6, pad=1))
    a = f.add_axes([56 / 320, 44 / 520, 250 / 320, 100 / 520]); m = (r['from_arcsec'] + r['to_arcsec']) / 2; pts(a, m, r['photons_per_square_arcmin'], r['error'], GOLD, 'o', 4); a.axhline(nb / ab, color=SOFT, lw=1, ls=(0, (4, 3))); a.axvline(200, color=LINE, lw=.8); a.set_xlim(0, 410); a.set_ylim(0, 12); a.set_xlabel('Distance from the middle of our ring (arcsec)'); a.set_ylabel('Photons per\nsquare arcmin'); head(a, 'Counted in rings')
    ER = S('HEASARC, NASA', 'eROSITA-DE DR1 (eRASS1), photon list em01_129159_020', 'photons within 26 arcmin of 131.0582 -70.4024', url='https://heasarc.gsfc.nasa.gov/FTP/srg/data/erosita/erass1/obs/159/129/EXP_010/', link_note='The address is the folder of the archive; the list itself is em01_129159_020_EventList_c010.fits.gz (56 MB).')
    entry(21, 1, save(f, 21, '1-patch', True), 'Within our ring there are more soft X-ray photons than just around it. The second AI chose a larger patch. The map is smoothed, so chance clumps look like clouds. Nothing here shows what the patch is.', 'A dark map with grey specks and a few bright dots. A solid ring and a larger dashed ring lie below the middle. Inside the solid ring the grey is only slightly brighter. Below, a plot that falls from the middle and is flat beyond 200 arcsec.',
          [ER], [EROS, COD], ['1-rings'], 'no', f'Counted: {n:.0f} photons inside 200 arcsec, {nb / ab * a_(r):.0f} expected from the ring of 200 to 400 arcsec. Circles of 45 arcsec around strong points are left out of the count, not of the map. Map: smoothed with a width (sigma) of 33 arcsec. North is up, east is left. In the working pictures east is on the right.')
    # two ways to take the background, same field, same circle, same measure of strength
    rng = np.random.default_rng(21); half = 12; bb = np.arange(-half, half + 1); c = bb[:-1] + .5; X, Y = np.meshgrid(c, c); inn = np.hypot(X, Y) < half - .7; tx, ty = X[inn], Y[inn]; CC_ = [(p, q) for p in range(-12, 13) for q in range(-12, 13) if np.hypot(p, q) < half - R0 * .6] + [(cx, cy)]; M = np.array([np.hypot(tx - p, ty - q) < R0 for p, q in CC_]).astype(float); nt = M.sum(1)
    h2 = lambda px, py: np.histogram2d(py, px, [bb, bb])[0][inn]; v = h2(x[soft], y[soft]); v9 = np.minimum(v, 9); z = lambda q: (M @ q - nt * q.mean()) / np.sqrt(nt * q.mean() * (1 - nt / len(q))); N = 1000
    def chance():
        free = np.all([np.hypot(tx - p, ty - q) > 1.2 for p, q in PTS], 0)
        even = [z(rng.poisson(v[free].mean(), len(v)).astype(float)).max() for _ in range(N)]; full = [z(rng.permutation(v)).max() for _ in range(N)]; cap = [z(rng.permutation(v9)).max() for _ in range(N)]
        return ['number', 'even_sky', 'tiles_shuffled', 'tiles_shuffled_at_most_9'], [('real sky', round(float(z(v9).max()), 3), round(float(z(v).max()), 3), round(float(z(v9).max()), 3))] + [(k + 1, round(float(p), 3), round(float(q), 3), round(float(s), 3)) for k, (p, q, s) in enumerate(zip(even, full, cap))]
    t = table(21, '1-chance', chance); P = {k: int((t[k][1:] >= t[k][0]).sum()) for k in ('even_sky', 'tiles_shuffled', 'tiles_shuffled_at_most_9')}; print(21, 'tiles', len(v), 'in the ring', int(nt[-1]), 'photons', v.sum(), 'real', [t[k][0] for k in P], 'as strong of 1000', P, 'at our place', z(v)[-1], z(v9)[-1], 'strongest place', CC_[z(v).argmax()])
    # Swift
    from astropy.io import fits; from astropy.wcs import WCS
    h = fits.open(os.path.join(RAW, 's21/raw/sw00096652001xpcw3po_cl.evt.gz'))[1]; e, hd = h.data, h.header; cn = lambda q: [k for k in range(1, 40) if hd.get(f'TTYPE{k}') == q][0]; ii, jj = cn('X'), cn('Y'); w = WCS(naxis=2); w.wcs.crpix = [hd[f'TCRPX{ii}'], hd[f'TCRPX{jj}']]; w.wcs.cdelt = [hd[f'TCDLT{ii}'], hd[f'TCDLT{jj}']]; w.wcs.crval = [hd[f'TCRVL{ii}'], hd[f'TCRVL{jj}']]; w.wcs.ctype = ['RA---TAN', 'DEC--TAN']
    gx, gy = w.all_world2pix(*PL[21, 1], 1); k = (e['PI'] > 50) & (e['PI'] < 230); sx, sy = (e['X'][k] - gx) * 2.36, (e['Y'][k] - gy) * 2.36; ax_, ay_ = (500.5 - gx) * 2.36, (500.5 - gy) * 2.36; fov = lambda a, c: np.hypot(a - ax_, c - ay_) < 690; g = np.arange(-1500, 1501, 6.); GX, GY = np.meshgrid(g, g); G = np.hypot(GX, GY); FV = fov(GX, GY); D0 = np.hypot(GX - ax_, GY - ay_); d = np.hypot(sx, sy); dx = np.hypot(sx - ax_, sy - ay_); n1 = (d < 200).sum(); a1 = ((G < 200) & FV).sum(); lo, hi = D0[(G < 200) & FV].min(), D0[(G < 200) & FV].max(); m = fov(sx, sy) & (d > 240) & (dx >= lo) & (dx <= hi); A = (FV & (G > 240) & (D0 >= lo) & (D0 <= hi)).sum(); bg = m.sum() * a1 / A; s1, e1 = n1 - bg, np.sqrt(n1 + m.sum() * (a1 / A) ** 2); print(21, 'Swift, our ring:', n1, 'expected %.1f, over %.1f +- %.1f, %.1f sigma' % (bg, s1, e1, s1 / e1))
    cod = {q['id'] + q['clean']: q for q in csv.DictReader(open(os.path.join(F.ROOT, 'outside/second-look/look-21/programs/comparison.csv')))}['M1False']; ce, cs, cn_, cne = (float(cod[q]) for q in ('predicted_swift', 'stat_error', 'S_net', 'S_error'))
    sw = table(21, '1-swift', lambda: (['what', 'photons_over_background', 'error', 'who'], [('large patch, expected from eROSITA', round(ce, 1), round(cs, 1), 'Codex, with an assumed response'), ('large patch, seen by Swift', round(cn_, 1), round(cne, 1), 'Codex'), ('our ring, seen by Swift', round(s1, 1), round(e1, 1), 'our count')]))
    f, A_ = panels([90, 90, 66], gap=62)
    for a, k, ti, c in ((A_[0], 'even_sky', 'Way 1: photons spread evenly', SOFT), (A_[1], 'tiles_shuffled', 'Way 2: real tiles of the sky, shuffled', SOFT)): q = t[k][1:]; a.hist(q, np.arange(0, 14, .4), color=c, histtype='stepfilled'); a.axvline(t[k][0], color=GOLD, lw=2); a.set_xlim(0, 13); a.set_ylabel('Made-up skies'); a.set_xlabel('Strongest place in the field (in errors)'); head(a, ti)
    a = A_[1]; a.hist(t['tiles_shuffled_at_most_9'][1:], np.arange(0, 14, .4), color=CHALK, histtype='step', lw=1); a.axvline(t['tiles_shuffled_at_most_9'][0], color=GOLD, lw=1.2, ls=(0, (3, 2)))
    a = A_[2]; Y_ = [2, 1, 0]; a.errorbar(sw['photons_over_background'], Y_, xerr=sw['error'], fmt='none', ecolor=CHALK, elinewidth=1.2); [a.plot(v_, yy, 'o', color=c, ms=5) for v_, yy, c in zip(sw['photons_over_background'], Y_, (SOFT, GOLD, GOLD))]; a.axvline(0, color=LINE, lw=.8); a.set_xlim(-3, 40); a.set_ylim(-.6, 2.6); a.set_yticks(Y_); a.set_yticklabels(['expected', 'seen', 'our ring']); a.set_xlabel('Photons over the background'); head(a, 'Swift, December 2022')
    SW = S('HEASARC, NASA', 'Swift XRT, pointing 00096652001, 6 December 2022', '2,258 seconds (from the file; the working picture says 2,269 by mistake)', url='https://heasarc.gsfc.nasa.gov/FTP/swift/data/obs/2022_12/00096652001/xrt/event/')
    entry(21, 1, save(f, 21, '1-two-ways', True), 'Yellow: the real sky. Against evenly spread photons the patch stands out. Against shuffled pieces of the real sky it stands out much less or not at all. Swift saw a little more than its background, but less than eROSITA lets one expect.', 'Two bar plots of made-up skies. In the first the bars lie far left of a yellow line. In the second the solid bars reach on both sides of a yellow line, and an outlined set lies mostly left of a dashed line. Below, three points with error bars: expected 28, seen 7, our ring 12.',
          [ER, SW], [EROS, SWI, COD], ['1-chance', '1-swift'], 'no', f'1,000 made-up skies for each way, seed 21. As strong as the real sky: way 1, {P["even_sky"]}; way 2, {P["tiles_shuffled"]}, with strong points left in (solid bars, solid line), {P["tiles_shuffled_at_most_9"]} with at most 9 photons counted in a tile (outline, dashed line). Tiles of 1 arcmin, circle of 200 arcsec, 0.6 to 2.3 keV, made on 31 December 2026. Way 1 uses at most 9 photons in a tile too. Codex shuffled in another way and corrected for 9.4 million trials; after that nothing was left. "Expected" uses a sensitivity of Swift that was assumed; with other values it is 11 to 63.')
    A = [ER]; C = [EROS]
    original(21, 0, 's21/pic_glow.png', 'glow', 'Heavily smoothed, soft photons (left) and hard ones (right). The ring was drawn by the program around the patch. East is on the right here.', 'Two round maps in black, purple and yellow with bright spots. A ring encloses a weak clump in the left map; in the right map there is no clump in it.', A, C, 'first look')
    original(21, 0, 's21/pic_field.png', 'field', 'All photons and four ranges of energy; at the lower right place against time.', 'Five round maps with specks and bright spots, and one plot of dots in slanted rows.', A, C, 'first look')
    original(21, 0, 's21/pic_cuts.png', 'cuts', 'The 9 points of X-rays and 21 empty places drawn at random.', 'Thirty small grey pictures with coloured dots; nine of them have a dark clump in the middle.', A, C, 'first look')
    original(21, 0, 's21/pic_swift.png', 'swift', 'The same place seen by Swift; the ring marks our patch. Opened after the first look was saved.', 'A map with purple specks and a few bright spots; a ring at its left edge holds several specks.', [SW], [SWI], 'after the first look')
def a_(r): return r['square_arcmin'][r['to_arcsec'] <= 200].sum()

# ================================================================ look 22
def look22():
    P = ((*PL[22, 1], '1'), (*PL[22, '2a'], '2a'), (*PL[22, '2b'], '2b'))
    overview(22, P, 'Look 22: the circle', 'The circle of look 22, 0.4 degrees wide, on old red photographs. Marked: 1 the faint red star, 2a and 2b the two objects that changed alike. The long line was not part of this look.', 'Photograph of a thin star field with a dashed circle and a long thin line across the lower part. Mark 1 is near the top, right of the middle; 2a at the left; 2b above the middle, left.')
    INDEX[-1]['sources'][0]['downloaded'] = NEW; INDEX[-1]['credit'] = [POSS2, CDS]
    per = 53.8646
    def clock(): t, y, e = curve(22, CLOCK); a = direction('ev/scan22.csv', t, *PL[22, 1]); return ['year', 'gaia_time_days', 'phase_of_53.86_days', 'direction_of_pass_deg', 'light_share_of_usual', 'error'], [(round(float(dr4(q)), 4), round(q, 4), round(q / per % 1, 4), round(p, 1), round(v, 4), round(s, 4)) for q, v, s, p in zip(t, y, e, a)]
    g = table(22, '1-gaia', clock); t, y, e, a = (g[k] for k in ('gaia_time_days', 'light_share_of_usual', 'error', 'direction_of_pass_deg')); one = np.ones(len(t)); r = np.radians(a); w = 2 * np.pi * t / per
    def rest(M): c = np.linalg.lstsq(M, y, rcond=None)[0]; return 100 * (y - M @ c).std(), c
    s0, (wv, c1), (di, c2) = 100 * y.std(), rest(np.c_[one, np.cos(w), np.sin(w)]), rest(np.c_[one, np.cos(2 * r), np.sin(2 * r)]); A, B = a < 100, a > 100; print(22, 1, 'n', len(t), 'spread %.1f%%, left after the wave of 53.86 d %.1f%%, after direction %.1f%%; half swing %.1f%%' % (s0, wv, di, 100 * np.hypot(*c1[1:])), 'directions', a[A].min(), a[A].max(), A.sum(), 'mean', y[A].mean(), y[A].min(), '|', a[B].min(), a[B].max(), B.sum(), 'mean', y[B].mean(), y[B].max(), 'dates', dr4(t[A].min()), dr4(t[A].max()), dr4(t[B].min()), dr4(t[B].max()))
    pr = np.linspace(20, 120, 8001); pw = [abs((np.exp(-2j * r) * np.exp(2j * np.pi * t / p)).mean()) for p in pr]; pw2 = [abs((np.exp(2j * r) * np.exp(2j * np.pi * t / p)).mean()) for p in pr]; print(22, 1, 'rhythm of the direction itself, days', pr[np.argmax(pw)], max(pw), pr[np.argmax(pw2)], max(pw2)); A40 = (a > 40) & (a < 75); print(22, 1, 'directions 43 to 70:', A40.sum(), y[A40].mean(), 'near north', a[a < 40].min(), a[a < 40].max(), (a < 40).sum(), y[a < 40].mean())
    def z1(): t, y, e = ztf('s22/raw/ztf_clock_r.csv'); k = abs(y - 1) < .8; return ['mjd', 'phase_of_53.86_days', 'light_share_of_usual', 'error'], [(round(p, 4), round((p - 55197.0) / per % 1, 4), round(q, 4), round(s, 4)) for p, q, s in zip(t[k], y[k], e[k])]
    z = table(22, '1-ztf-red', z1); zp, zy = z['phase_of_53.86_days'], z['light_share_of_usual']; ph = np.arange(8) / 8 + 1 / 16; q = [mid(zy[(zp >= p - 1 / 16) & (zp < p + 1 / 16)]) for p in ph]; print(22, 1, 'ZTF', len(zy), 'medians of 8 phases', np.round([v[0] for v in q], 3), 'years', year(z['mjd'].min()), year(z['mjd'].max()))
    f, A_ = panels([120, 120, 110], gap=62); a0 = A_[0]; p = g['phase_of_53.86_days']; pts(a0, np.r_[p, p + 1], np.r_[y, y], np.r_[e, e], GOLD, 'o', 3, 'Gaia'); pts(a0, np.r_[ph, ph + 1], [v[0] for v in q] * 2, [v[1] for v in q] * 2, CHALK, 's', 3.6, 'ZTF, medians', fill=False); a0.set_xlim(0, 2); a0.set_ylim(.65, 1.45); a0.set_xlabel('Turns of 53.86 days (shown twice)'); a0.set_ylabel('Light (usual = 1)'); legend(a0, loc='upper right', ncol=2); head(a0, 'Only Gaia sees the rhythm')
    b = A_[1]; pts(b, a[A], y[A], e[A], GOLD, 'o', 3.2); pts(b, a[B], y[B], e[B], SOFT, 's', 3.2); b.set_xlim(0, 180); b.set_xticks(range(0, 181, 45)); b.set_ylim(.65, 1.35); b.set_xlabel('Direction of the pass (degrees from north to east)'); b.set_ylabel('Light (usual = 1)'); head(b, 'The light follows the direction')
    c = A_[2]; Y = g['year']; pts(c, Y[A], y[A], e[A], GOLD, 'o', 3.2); pts(c, Y[B], y[B], e[B], SOFT, 's', 3.2); years(c, 2014, 2020.3); c.set_ylim(.65, 1.35); c.set_ylabel('Light (usual = 1)'); head(c, 'Both directions in nearly all years')
    entry(22, 1, save(f, 22, '1-false-rhythm'), 'The rhythm seen by Gaia (top) is missing in ZTF. It follows the direction in which Gaia crossed the star (middle), and this holds from 2014 to 2019 (bottom). The figure does not show why the direction matters.', 'Three plots. Top: yellow points make a wave, white squares stay flat. Middle: yellow points at 0 to 70 degrees lie mostly high, blue ones at 156 to 173 degrees low, none between. Bottom: yellow high and blue low points are mixed over the years.',
          [S_gaia(CLOCK, what='epoch photometry'), S_scan(*PL[22, 1]), S('NASA/IPAC Infrared Science Archive', 'ZTF light curves, public release of the day', 'object at 198.58961 +8.41421, red', url='https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20198.58961%208.41421%200.0004&BANDNAME=r&FORMAT=CSV&BAD_CATFLAGS_MASK=32768')], [GAIA, ZTF_], ['1-gaia', '1-ztf-red'], 'partly', f'Gaia: all {len(t)} measurements. Yellow: directions 0 to 70 degrees; blue: 156 to 173. There are none from 71 to 155. The directions were added on 31 December 2026, after the curve had been seen. ZTF: {len(zy)} red measurements, 5 far-off ones left out, medians in eight parts of the turn. ZTF measured from 2018 on, Gaia from 2014 to 2019.')
    # --- 2
    def two():
        R = []
        for n, s in (('2a', TWA), ('2b', TWB)): t, y, e = curve(22, s); R += [(n, 'Gaia G', round(float(dr4(q)), 4), round(v, 4), round(u, 4), 1) for q, v, u in zip(t, y, e)]
        for n, p in (('2a', 'twinA'), ('2b', 'twinB')):
            t, y, e = ztf(f's22/raw/ztf_{p}_r.csv')
            for l in range(58150, 61100, 90):
                k = (t >= l) & (t < l + 90)
                if k.sum() > 3: m, s = mid(y[k]); R.append((n, 'ZTF red, 90 days', round(float(year(l + 45)), 4), round(m, 4), round(s, 4), int(k.sum())))
        return ['object', 'series', 'year', 'light_share_of_usual', 'error', 'measurements'], R
    d = table(22, '2-curves', two); D = lambda n, s: tuple(d[k][(d['object'] == n) & np.char.startswith(d['series'], s)] for k in ('year', 'light_share_of_usual', 'error'))
    from scipy.stats import spearmanr
    ta, ya, ea = curve(22, TWA); tb, yb, eb = curve(22, TWB); j = np.array([abs(tb - q).argmin() for q in ta]); m = abs(tb[j] - ta) < .002; r0 = spearmanr(ya[m], yb[j[m]])[0]; za, zb = D('2a', 'ZTF'), D('2b', 'ZTF'); com = sorted(set(za[0]) & set(zb[0])); xa, xb = (np.array([dict(zip(q[0], q[1]))[c] for c in com]) for q in (za, zb)); com = np.array(com); cr = lambda k: spearmanr(xa[k], xb[k])[0]; ge = com < 2020.05
    print(22, 2, 'common passes', m.sum(), 'rank correlation %.2f' % r0, '| ZTF common 90-day medians', len(com), 'all %.2f' % cr(com > 0), 'to January 2020: %d, %.2f' % (ge.sum(), cr(ge)), 'later: %d, %.2f' % ((~ge).sum(), cr(~ge)))
    rng = np.random.default_rng(22); tm = ta[m]; N = 20000; ns = lambda y, e: np.median(e) / np.sqrt(max(y.var() - np.median(e) ** 2, 1e-6)); na, nb = ns(ya[m], ea[m]), ns(yb[j[m]], eb[j[m]])
    for tau in (100, 300, 1000):
        L = np.linalg.cholesky(np.exp(-abs(tm[:, None] - tm[None]) / tau) + 1e-9 * np.eye(len(tm))); rk = lambda q: np.argsort(np.argsort(q, 0), 0) - (len(tm) - 1) / 2; U, V = rk(L @ rng.normal(size=(len(tm), N)) + na * rng.normal(size=(len(tm), N))), rk(L @ rng.normal(size=(len(tm), N)) + nb * rng.normal(size=(len(tm), N))); rr = (U * V).sum(0) / (U[:, 0] ** 2).sum(); print(22, 2, 'made-up wandering pairs, memory', tau, 'days: as alike', (rr >= r0).sum(), 'of', N)
    sl = [x['id'] for x in rd('s22/table.csv') if float(x['chi2r']) > 3 and (lambda y: (np.diff(y) ** 2).mean() / y.var(ddof=1))(curve(22, x['id'])[1]) < .8]; print(22, 2, 'slow changers in the field', len(sl), 'pairs', len(sl) * (len(sl) - 1) // 2, TWA in sl, TWB in sl)
    f, A_ = panels([120, 120], gap=62)
    for a, s, ti in ((A_[0], 'Gaia', 'Gaia, 2014 to 2020: alike'), (A_[1], 'ZTF', 'ZTF, 2018 to 2025: the ways part')):
        for n, c, mk in (('2a', GOLD, 'o'), ('2b', SOFT, 's')): x_, y_, e_ = D(n, s); pts(a, x_, y_, e_, c, mk, 3.2, f'object {n}'); a.plot(x_, y_, color=c, lw=.6, alpha=.6) if s == 'ZTF' else None
        a.set_ylabel('Light (usual = 1)'); legend(a, loc='upper left'); head(a, ti)
    years(A_[0], 2014, 2020.5); years(A_[1], 2018, 2026); A_[0].set_ylim(.75, 1.45); A_[1].set_ylim(.6, 1.75)
    entry(22, 2, save(f, 22, '2-alike-for-a-while'), 'Both objects were faint in 2016 and bright around 2018 (Gaia). After 2020 they are less alike (ZTF). So most probably they only looked linked for some years. The figure cannot rule out a link.', 'Two plots with yellow and blue points. In the first both sets fall and rise together. In the second they go different ways: the yellow one dips while the blue one climbs.',
          [S_gaia(TWA, TWB, what='epoch photometry')] + [S('NASA/IPAC Infrared Science Archive', 'ZTF light curves, public release of the day', f'object at {PL[22, k][0]} {PL[22, k][1]:+}, red', url=f'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20{PL[22, k][0]}%20{PL[22, k][1]}%200.0004&BANDNAME=r&FORMAT=CSV&BAD_CATFLAGS_MASK=32768') for k in ('2a', '2b')], [GAIA, ZTF_], ['2-curves'], 'partly', 'Gaia: every measurement. ZTF: medians of 90 days with at least 4 measurements, both objects treated alike; the error bars come from the scatter. Each series is divided by its own middle value, so the height of Gaia and ZTF cannot be compared. In the first two years of ZTF both still fell together.')
    A = [S_gaia(CLOCK, TWA, TWB, what='epoch photometry')]; C = [GAIA]; Z = lambda k: S('NASA/IPAC Infrared Science Archive', 'ZTF light curves, public release of the day', f'object at {PL[22, k][0]} {PL[22, k][1]:+}', url=f'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20{PL[22, k][0]}%20{PL[22, k][1]}%200.0004&BANDNAME=r&FORMAT=CSV&BAD_CATFLAGS_MASK=32768'); LV = lambda k: S('Legacy Surveys viewer', 'DESI Legacy Surveys DR10 colour', f'42 arcsec around {PL[22, k][0]} {PL[22, k][1]:+}', url=f'https://www.legacysurvey.org/viewer/jpeg-cutout?ra={PL[22, k][0]}&dec={PL[22, k][1]}&layer=ls-dr10&pixscale=0.262&size=160')
    original(22, 0, 's22/pic_clocks.png', 'clocks', 'The six strongest rhythms. Left: light over time. Right: laid over one turn. Only the first stayed after a check of the errors.', 'Twelve working plots of black points in six rows. In the first row the right plot shows a clear wave.', A, C, 'first look')
    original(22, 0, 's22/pic_twins.png', 'alike', 'The two objects that change alike, in Gaia light.', 'Two working plots of black points; both dip on the left and rise to a top on the right.', A, C, 'first look')
    original(22, 0, 's22/pic_quiet_straight.png', 'quiet', 'The six steadiest objects and the six with the straightest change. None passed our limits.', 'Twelve small plots of black points, nearly flat.', A, C, 'first look')
    original(22, 0, 's22/pic_random30.png', 'random', 'Thirty objects drawn at random, in Gaia light.', 'Thirty small plots of black points, most of them flat with scatter.', A, C, 'first look')
    for k, n, cap in ((1, 'clock', 'The first object in ZTF, laid over 53.86 days, with a picture. Opened after the first look was saved.'), ('2a', 'twinA', 'Object 2a in ZTF, with a picture. Opened after the first look was saved.'), ('2b', 'twinB', 'Object 2b in ZTF, with a picture. Opened after the first look was saved.')): original(22, 0, f's22/pic_second_{n}.png', 'second-' + {'clock': '1', 'twinA': '2a', 'twinB': '2b'}[n], cap, 'Two plots of grey and red points, a small colour picture with one ' + {'clock': 'orange', 'twinA': 'blue-white', 'twinB': 'bluish'}[n] + ' point in the middle, and a plot over the years.', [Z(k), LV(k)], [ZTF_, LEG], 'after the first look')

# ================================================================ look 23
def neighbours():
    from scipy.spatial import cKDTree
    D = [r for r in rd('ev/dr4_field23.csv') if r['phot_g_mean_mag']]; ra, de, G = (np.array([float(r[k]) for r in D]) for k in ('ra', 'dec', 'phot_g_mean_mag')); x, y = (ra - 285.9258) * np.cos(np.radians(de)) * 3600, (de + 12.3291) * 3600; T = cKDTree(np.c_[x, y]); ix = {r['source_id']: i for i, r in enumerate(D)}
    def near(s, r=1.):
        i = ix[s] if isinstance(s, str) else s; o = [(np.hypot(x[k] - x[i], y[k] - y[i]), np.degrees(np.arctan2(x[k] - x[i], y[k] - y[i])) % 180, 10 ** (-.4 * (G[k] - G[i])), D[k]['source_id']) for k in T.query_ball_point((x[i], y[i]), r) if k != i]; return sorted(o)
    return ix, G, near
def dot(a):
    """The ZTF dot in the legend, large enough to be seen."""
    for h in a.get_legend().legend_handles:
        if h.get_label() == 'ZTF': h.set_markersize(6); h.set_alpha(1)
def look23():
    P = ((*PL[23, 1], '1'), (*PL[23, 2], '2'), (*PL[23, '3a'], '3a'), (*PL[23, '3b'], '3b'))
    overview(23, P, 'Look 23: the circle', 'The circle of look 23, 0.4 degrees wide, on old red photographs. Only 61% of it was searched. Marked: 1 the star that seemed to vanish, 2 the star with two brightnesses, 3a and 3b the two that jumped.', 'Photograph of a very dense star field with a dashed circle. Marks 1 and 3b are right of the middle, 2 and 3a near the left edge.')
    INDEX[-1]['sources'][0]['downloaded'] = NEW; INDEX[-1]['credit'] = [F.UK, F.AAO, CDS]
    ix, G, near = neighbours(); low = sorted({l.split()[1] for l in open(os.path.join(RAW, 's23/h_common.txt')) if len(l.split()) == 7 and l.split()[1].isdigit() and len(l.split()[1]) > 15}); bright = [i for i in range(len(G)) if 17 < G[i] < 18.7]; sh = np.mean([len(near(i)) > 0 for i in bright]); print(23, 'stars with a passage below 20%:', len(low), 'share of all stars of magnitude 17 to 18.7 with a Gaia neighbour within 1 arcsec %.3f of %d' % (sh, len(bright)))
    def gone():
        R = []
        for s in low:
            t, y, e = curve(23, s); n = near(s); k = y < .2
            for a, b, c in zip(t[k], y[k], e[k]): o = abs(t - a); w = np.flatnonzero((o > 1e-3) & (o < 1.5)); R.append((s, F.cal(float(F.gaia_mjd(a)), True), round(a, 3), round(b, 3), round(c, 3), round(n[0][2], 3) if n else '', round(n[0][0], 2) if n else '', len(w), round(float(np.median(y[w])), 3) if len(w) else '', round(24 * float(o[w].min()), 1) if len(w) else '', *next(((round((t[i] - a) * 86400, 1), round(float(y[i]), 3)) for i in np.flatnonzero((o > 0) & (o < 1e-3))), ('', ''))))
        return ['gaia_dr4_source_id', 'date', 'gaia_time_days', 'light_left_share_of_usual', 'error', 'light_of_gaia_neighbour_within_1_arcsec', 'distance_arcsec', 'other_measurements_within_1.5_days', 'their_light', 'nearest_of_them_hours', 'second_reading_in_the_same_pass_seconds', 'its_light'], sorted(R, key=lambda r: r[2])
    g = table(23, '1-almost-gone', gone); nb, lf, le = (g[k] for k in ('light_of_gaia_neighbour_within_1_arcsec', 'light_left_share_of_usual', 'error')); h = np.isfinite(nb); ids = np.array([r['gaia_dr4_source_id'] for r in csv.DictReader(open(os.path.join(OUT, 'look-23/1-almost-gone.csv')))]); print(23, 1, 'passages', len(lf), 'with neighbour', h.sum(), 'stars with', len(set(ids[h])), 'without', len(set(ids[~h])), 'left minus neighbour, errors', np.round((lf - nb)[h] / le[h], 1)); me = ids == GONE; print(23, 1, [(g[k][me]).tolist() for k in g if k != 'gaia_dr4_source_id'])
    t2 = float(g['gaia_time_days'][me][1]); z = _LC[23]; k = abs(z['t'] - t2) < 8e-4; print(23, 1, 'stars measured at the same moment as the second', k.sum(), 'below 20%', sum(1 for i in np.flatnonzero(k) if z['f'][i] < .2 * np.nanmedian(z['f'][z['sid'] == z['sid'][i]])))
    def star(s, o):
        t, y, e = curve(23, s); a = direction('ev/scan23.csv', t, *PL[23, o]); return ['date', 'year', 'gaia_time_days', 'direction_of_pass_deg', 'light_share_of_usual', 'error'], [(day(q), round(float(dr4(q)), 4), round(q, 4), round(p, 1), round(v, 4), round(u, 4)) for q, v, u, p in zip(t, y, e, a)]
    q = table(23, '1-gaia', lambda: star(GONE, 1)); ZR = {k: ztf(f's23/raw/ztf_{PL[23, k][0]}_{PL[23, k][1]}_r.csv') for k in (1, 2, '3a', '3b')}
    def zt(o): t, y, e = ZR[o]; return ['mjd', 'year', 'light_share_of_usual', 'error'], [(round(a, 4), round(float(year(a)), 4), round(b, 4), round(c, 4)) for a, b, c in zip(t, y, e)]
    zz = table(23, '1-ztf-red', lambda: zt(1)); print(23, 1, 'Gaia', len(q['year']), 'without the two:', q['light_share_of_usual'][q['light_share_of_usual'] > .2].min(), q['light_share_of_usual'].max(), 'ZTF red', len(zz['year']), 'lowest', zz['light_share_of_usual'].min(), zz['year'].min())
    f, A_ = panels([120, 130], gap=62); a = A_[0]; a.plot(zz['year'], zz['light_share_of_usual'], '.', color=SOFT, ms=2, mew=0, alpha=.7, label='ZTF'); pts(a, q['year'], q['light_share_of_usual'], q['error'], GOLD, 'o', 3.2, 'Gaia'); years(a, 2014, 2026, 2); a.set_ylim(0, 1.45); a.set_ylabel('Light (usual = 1)'); legend(a, loc='upper right', ncol=2); dot(a); head(a, 'Two readings near zero, each beside a normal one')
    b = A_[1]; b.plot([0, .22], [0, .22], color=LINE, lw=1); k = h & ~me; b.errorbar(nb[k], lf[k], le[k], fmt='s', color=SOFT, ms=4, elinewidth=.8, label='other stars'); b.errorbar(nb[h & me], lf[h & me], le[h & me], fmt='o', color=GOLD, ms=5, elinewidth=1, label='this star'); b.errorbar(-.02 + .007 * np.arange((~h).sum()), lf[~h], le[~h], fmt='s', mfc='none', mec=SOFT, ecolor=SOFT, ms=4, elinewidth=.8, label='no neighbour'); b.set_xlim(-.03, .22); b.set_ylim(-.02, .28); b.set_xlabel('Light of the neighbour in the list of Gaia'); b.set_ylabel('Light left'); legend(b, loc='upper left'); head(b, f'{len(lf)} such readings in the brighter stars')
    ZS = lambda o: S('NASA/IPAC Infrared Science Archive', 'ZTF light curves, public release of the day', f'object at {PL[23, o][0]} {PL[23, o][1]:+}, red', url=f'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20{PL[23, o][0]}%20{PL[23, o][1]}%200.0003&BANDNAME=r&FORMAT=CSV&BAD_CATFLAGS_MASK=32768')
    FD = S('ESA Gaia Archive', 'Gaia DR4, source table', 'all sources within 0.205 degree of 285.9258 -12.3291', day=NEW, url=TAP("SELECT TOP 100 source_id,ra,dec,phot_g_mean_mag FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(285.9258,-12.3291,0.205))"), link_note='The address gives the first 100 rows only; the full list (39,895 rows) needs a waiting job.', later=True)
    entry(23, 1, save(f, 23, '1-almost-gone'), 'Top: two readings near zero. Each has a normal one of the same star from the same pass, so nothing vanished. Bottom: the light left, compared with a faint listed neighbour. On the line both are equal.', 'Two plots. Top: a dense band near 1 and two yellow points close to 0. Bottom: points near a slanted line, two of them yellow; three hollow squares at the left edge have no neighbour.',
          [S_gaia(GONE, what='epoch photometry'), FD, ZS(1)], [GAIA, ZTF_], ['1-gaia', '1-almost-gone', '1-ztf-red'], 'partly', f'{h.sum()} of the {len(lf)} readings belong to stars with such a neighbour, {(~h).sum()} do not. Among all stars of magnitude 17 to 18.7 here {100 * sh:.0f} in 100 have one. Two readings lie below the line by more than three times their error. All {len(lf)} have a normal reading of the same star from the same pass; its listed time is 17 to 21 seconds later (last columns of the file). The comparison was made on 31 December 2026, after the data had been seen.')
    # --- 2 and 3
    def steps(o, s, nm, ti):
        q = table(23, f'{nm}-gaia', lambda: star(s, o)); n = near(s)[0]; return q, n
    q, n = steps(2, STEP, '2', ''); a, y, e, Y = (q[k] for k in ('direction_of_pass_deg', 'light_share_of_usual', 'error', 'year')); a2 = (a + 90) % 180 - 90; hi = y > 1.4; pred = (n[1] + 90) % 180; print(23, 2, 'neighbour', n[3], 'arcsec %.2f direction %.0f light share %.2f; across it: %.0f' % (*n[:3], pred), 'above 1.4:', hi.sum(), 'directions', sorted(set(np.round(a2[hi]))), 'dates', sorted(set(q['date'][hi])), 'levels', y[hi].min(), y[hi].max()); far = (abs(a2) > 20); print(23, 2, 'directions farther than 20 from north:', far.sum(), y[far].min(), y[far].max(), 'first date within 20 deg of north', Y[~far].min(), 'last', Y[~far].max(), 'passes before', (Y < Y[~far].min()).sum(), 'after with other direction', (far & (Y > Y[~far].min())).sum(), y[far & (Y > Y[~far].min())].min(), y[far & (Y > Y[~far].min())].max())
    zz = table(23, '2-ztf-red', lambda: zt(2)); zm = lambda t, w: [(round(float(year(u)), 3), int(((ZR[w][0] > u - 2) & (ZR[w][0] < u + 2)).sum()), round(float(np.median(ZR[w][1][(ZR[w][0] > u - 2) & (ZR[w][0] < u + 2)])), 2)) for u in t if ((ZR[w][0] > u - 2) & (ZR[w][0] < u + 2)).any()]; print(23, 2, 'ZTF within 2 days of the bright passes', zm([55197 + v for v in (3059.2, 3157, 3244.3)], 2), 'n', len(zz['year']), 'scatter %.1f%%' % (100 * zz['light_share_of_usual'].std()))
    tb = {r['id']: r for r in rd('s23/table.csv') if r['kind'][0] == 'b'}; W = {k: 10 ** (-.4 * float(tb[s]['off_mag'])) for k, s in ((2, STEP), ('3a', JA), ('3b', JB))}; print(23, 'light in ZTF against the usual light of Gaia', {k: round(v, 2) for k, v in W.items()})
    f, A_ = panels([130, 120], gap=62); b = A_[0]; b.axvspan(pred - 180 - 15 if pred > 90 else pred - 15, pred - 180 + 15 if pred > 90 else pred + 15, fc='#1d3f50', ec=LINE, lw=1.2); pts(b, a2, y, e, GOLD, 'o', 3); b.axhline(W[2], color=CHALK, lw=1, ls=(0, (4, 3))); b.text(88, W[2] + .02, 'all light, by ZTF', size=8.4, ha='right', va='bottom'); b.set_xlim(-90, 90); b.set_xticks(range(-90, 91, 45)); b.set_ylim(.8, 1.85); b.set_xlabel('Direction of the pass (degrees, 0 = north to south)'); b.set_ylabel('Light (usual = 1)'); head(b, 'Bright only in passes near north to south')
    c = A_[1]; c.plot(zz['year'], zz['light_share_of_usual'], '.', color=SOFT, ms=2, mew=0, alpha=.7, label='ZTF'); pts(c, Y, y, e, GOLD, 'o', 3, 'Gaia'); years(c, 2014, 2026, 2); c.set_ylim(.6, 1.85); c.set_ylabel('Light (usual = 1)'); legend(c, loc='upper right', ncol=2); dot(c); head(c, 'ZTF stays level'); out = ((zz['light_share_of_usual'] > 1.85) | (zz['light_share_of_usual'] < .6)).sum(); print(23, 2, 'ZTF outside the plot', out)
    entry(23, 2, save(f, 23, '2-two-stars-in-one'), 'Gaia measures more light when it passes nearly north to south. Its new list has a second source 0.45 arcsec to the east; the lighter band marks passes across the line between the two. No picture here shows two stars.', 'Two plots. Top: points stay near 1 and rise to about 1.5 around direction 0, inside a lighter band; a dashed line lies above at 1.67. Bottom: a level band of small points and yellow points that jump up in 2018.',
          [S_gaia(STEP, n[3], what='epoch photometry and source table'), S_scan(*PL[23, 2]), ZS(2)], [GAIA, ZTF_], ['2-gaia', '2-ztf-red'], 'partly', f'Lighter band: within 15 degrees of the direction in which both sources lie side by side for Gaia. Dashed line: the light ZTF finds, {W[2]:.2f} times the usual light of Gaia, after a correction for colour. Passes in the bright directions exist only from May 2018 on, so Gaia alone cannot rule out a change with the date. The list of Gaia gives the second source only {n[2]:.2f} times the light of the star. That is too little for a step of one half; we do not know why. The directions and the second source were added on 31 December 2026. Outside the plot: {out} ZTF measurements.')
    f, A_ = panels([115, 115], gap=62); R = {}
    for ax, o, s, nm in ((A_[0], '3a', JA, 'Star 3a'), (A_[1], '3b', JB, 'Star 3b')):
        q, n = steps(o, s, o, ''); a, y, e = (q[k] for k in ('direction_of_pass_deg', 'light_share_of_usual', 'error')); T = q['gaia_time_days']; J_ = (T > 3248.4) & (T < 3250.1); jm = J_ & (y > 1.1); pred = (n[1] + 90) % 180; ok = y < 1.45; near_ = lambda lo, hi: (a >= lo) & (a < hi); print(23, o, 'neighbour', n[3], 'arcsec %.2f direction %.0f light share %.2f, across it %.0f' % (*n[:3], pred), 'jump', jm.sum(), 'level %.3f to %.3f, median %.3f' % (y[jm].min(), y[jm].max(), np.median(y[jm])), 'directions', a[jm].min(), a[jm].max(), 'passes at 160 to 170 on other dates', (near_(160, 170) & ~J_).sum(), 'at 150-160', y[near_(150, 160)], 'at 170-180', y[near_(170, 180)], 'usual others', y[~jm & ok].min(), y[~jm & ok].max(), 'outside plot', [(round(v, 2), round(u, 2)) for v, u in zip(y[~ok], e[~ok])], 'dates', q['date'][jm][0], q['date'][jm][-1]); R[o] = (n, y[jm])
        big = e > .15; ax.axvspan(pred - 15, min(pred + 15, 180), fc='#1d3f50', ec=LINE, lw=1.2); ax.axhline(1 + n[2], color=CHALK, lw=1, ls=(0, (4, 3))); ax.text(2, 1 + n[2] + .006, 'star + neighbour, by the list', size=8.4, va='bottom'); pts(ax, a[~J_ & ok & ~big], y[~J_ & ok & ~big], e[~J_ & ok & ~big], SOFT, 's', 2.8, 'other days'); pts(ax, a[J_], y[J_], e[J_], GOLD, 'o', 3.2, '23 and 24 November 2018'); ax.set_xlim(0, 180); ax.set_xticks(range(0, 181, 45)); ax.set_ylim(.85, 1.4); ax.set_xlabel('Direction of the pass (degrees from north to east)'); ax.set_ylabel('Light (usual = 1)'); legend(ax, loc='upper left', ncol=2, columnspacing=.8); head(ax, nm); print(23, o, 'left out for error above 15%:', (big).sum())
    entry(23, 3, save(f, 23, '3-two-jumps'), 'Both stars were brighter in every reading of 24 November 2018, the second also on the 23rd (yellow). Gaia then crossed them side by side with a faint listed neighbour (lighter band). The jump is as high as that neighbour would add (dashed line).', 'Two plots of light against direction. In both, blue points stay near 1 and a tight group of yellow points sits higher, at 164 to 169 degrees, on a dashed line inside a lighter band.',
          [S_gaia(JA, R['3a'][0][3], JB, R['3b'][0][3], what='epoch photometry and source table'), S_scan(*F.FIELD[23])], [GAIA], ['3a-gaia', '3b-gaia'], 'partly', 'Lighter band: within 15 degrees of the direction in which star and neighbour lie side by side for Gaia. In this narrow direction Gaia passed only on these two days, so direction and date cannot be told apart by the jump alone. Star 3a was not measured on the 23rd. One measurement of each star with an error above 15% is left out of the plot; it is in the file. The directions and the neighbours were added on 31 December 2026.')
    # the same test for all lone stars of kind b
    def alltest():
        R = []
        for s, r in tb.items():
            if r['kind'] != 'b*' or s not in ix: continue
            n = near(s)
            if not n: continue
            t, y, e = curve(23, s); k = e < 5 * np.median(e); t, y = t[k], y[k]; a = direction('ev/scan23.csv', t, float(r['ra']), float(r['dec'])); al = n[0][0] * abs(np.cos(np.radians(a - n[0][1]))); c, w = al < .15, al > .3
            R.append((s, round(n[0][0], 2), round(n[0][1]), round(n[0][2], 2), int(c.sum()), int(w.sum()), round(float(np.median(y[c]) / np.median(y[w]) - 1), 3) if c.sum() > 1 and w.sum() > 2 else ''))
        return ['gaia_dr4_source_id', 'distance_arcsec', 'direction_deg', 'light_of_neighbour_share', 'passes_across', 'passes_along', 'brighter_across_by_share'], R
    v = table(23, '2-all-with-neighbour', alltest); k = np.isfinite(v['brighter_across_by_share']); print(23, 'lone stars of kind b', sum(r['kind'] == 'b*' for r in tb.values()), 'with a DR4 neighbour within 1 arcsec', len(k), 'testable', k.sum(), 'brighter across', (v['brighter_across_by_share'][k] > .015).sum(), 'rank correlation of expected and seen step', spear(v['light_of_neighbour_share'][k], v['brighter_across_by_share'][k])); [e_['numbers'].append('look-23/2-all-with-neighbour.csv') for e_ in INDEX if e_['file'].endswith('2-two-stars-in-one.svg') or e_['file'].endswith('2-two-stars-in-one.webp')]
    A = [S('ESA Gaia Archive', 'Gaia DR4, epoch photometry, bulk files', 'region 710202, files 005 and 006', link_note='No direct link for a part of a file; the parts used and their fingerprints are kept.')]; PS = S('MAST at STScI', 'Pan-STARRS DR2 stacked pictures', '18 places, 30 arcsec wide', url='https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=286.09977+-12.35416&filter=color')
    original(23, 0, 's23/pic_pick_gaia.png', 'picked', 'Gaia light of the 24 picked stars. All three odd things are in the second row.', 'Twenty-four small plots of black points. In the second row two show single points near zero and three show a few points high above the rest.', A, [GAIA], 'first look')
    original(23, 0, 's23/pic_pick_ps.png', 'pictures', 'Pictures of 18 of the picked stars. Rows one and three: many lie beside a very bright star.', 'Eighteen small colour pictures of stars on black; ten show a large white or coloured blot of a bright star.', [PS], [PS1], 'first look', photo=True)
    original(23, 0, 's23/pic_overview.png', 'overview', 'All stars: scatter in ZTF against scatter in Gaia, and how well the brightness of the two agrees.', 'Three clouds of black points; red points at the edges are the stars that passed a limit.', A + [S('NASA/IPAC Infrared Science Archive', 'ZTF object list DR24', 'objects around 285.9258 -12.3291', url='https://irsa.ipac.caltech.edu/TAP/sync?FORMAT=csv&QUERY=' + Q("SELECT TOP 100 oid,ra,dec,filtercode,ngoodobs,medianmag,magrms FROM ztf_objects_dr24 WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',285.9258,-12.3291,0.2))=1"), link_note='The address gives the first 100 rows only.')], [GAIA, ZTF_], 'first look')
    original(23, 0, 's23/pic_random30.png', 'random', 'Thirty stars drawn at random, in Gaia light.', 'Thirty small plots of black points, nearly all flat.', A, [GAIA], 'first look')
    original(23, 0, 's23/pic_second.png', 'ztf', 'Gaia (black) and ZTF (red, green) for the odd stars and for one more star with a reading near zero. Opened after the first look was saved.', 'Five long plots. Red and green points form level bands; black points jump up or drop to zero in some.', [ZS(1), ZS(2), ZS('3a'), ZS('3b')] + A, [GAIA, ZTF_], 'after the first look')
def spear(a, b):
    from scipy.stats import spearmanr
    return round(float(spearmanr(a, b)[0]), 2)

# ================================================================ look 24
STAR = {1: 1007, 2: 2373, 3: 3163}
F0 = {'j': 1594., 'h': 1024., 'k': 666.7}; WL = {'j': 1.235, 'h': 1.662, 'k': 2.159}
def spectrum(i):
    A = rd('s24/raw/allwise.csv')[STAR[i]]; R = [(r['det'], r['um'], round(float(r['microJy']) / 1000, 3), round(float(r['err']) / 1000, 3), round(float(r['expected']) / 1000, 3), round(float(r['microJy']) / float(r['expected']), 3), F.cal(float(r['mjd']), True)) for r in rd('s24/meas.csv') if int(r['star']) == STAR[i]]
    return ['detector', 'wavelength_micrometres', 'light_millijansky', 'error', 'expected_from_2mass_and_wise', 'ratio', 'date'], sorted(R, key=lambda r: float(r[1]))
def inside(wcs, p, stars, fw=6.15):
    """Share of the light of each star that falls into the circle of 2.5 pixels around p, minus the ring; round picture of a star of width fw arcsec."""
    from scipy.special import erf
    px, py = map(float, wcs.all_world2pix(*p, 0)); x0, y0 = int(round(px)), int(round(py)); g = np.arange(-9, 10); X, Y = np.meshgrid(g + x0, g + y0); r = np.hypot(X - px, Y - py); a, b = r < 2.5, (r > 5) & (r < 8); s = fw / 6.15 / 2.355; q = lambda d: .5 * (erf((d + .5) / s / 2 ** .5) - erf((d - .5) / s / 2 ** .5)); o = []
    for ra, de in stars: x, y = map(float, wcs.all_world2pix(ra, de, 0)); v = q(X - x) * q(Y - y); o.append(v[a].sum() - a.sum() * np.median(v[b]))
    return np.array(o)
def look24():
    from astropy.io import fits; from astropy.wcs import WCS
    P = tuple((*PL[24, i], str(i)) for i in (1, 2, 3))
    overview(24, P, 'Look 24: the circle', 'The circle of look 24, 0.4 degrees wide, on old red photographs. Marked: 1 the galaxy, 2 the star between brighter neighbours, 3 the double star.', 'Photograph of a dense star field with a dashed circle. Marks 1 and 2 are to the right of the middle, a little above; mark 3 is near the left edge.')
    INDEX[-1]['sources'][0]['downloaded'] = NEW; INDEX[-1]['credit'] = [F.UK, F.AAO, CDS]
    near = lambda i: [(float(r['ra']), float(r['dec']), {b: num(r[b + '_m']) for b in 'jhk'}, np.hypot((float(r['ra']) - PL[24, i][0]) * np.cos(np.radians(PL[24, i][1])), float(r['dec']) - PL[24, i][1]) * 3600) for r in rd(f's24/raw/2mass_psc_{PL[24, i][0]}_{PL[24, i][1]}.csv')]
    mJy = lambda b, m: F0[b] * 10 ** (-.4 * m) * 1000
    CU = S('NASA/IPAC Infrared Science Archive', 'SPHEREx DR1, level 2 pictures', '48 pictures, list in the CSV file of the look', url='https://irsa.ipac.caltech.edu/ibe/data/spherex/dr1/level2/2025W18_2B/l2b-v27-2026-197/3/level2_2025W18_2B_0442_1D3_spx_l2b-v27-2026-197.fits?center=141.8244,-27.96995&size=0.05', link_note='The address leads to a cut-out of one of the 48 pictures.')
    T2 = lambda i, t='fp_psc', c='ra,dec,j_m,h_m,k_m', r=.007: S('NASA/IPAC Infrared Science Archive', '2MASS, ' + ('list of points' if t == 'fp_psc' else 'list of extended objects'), f'within {r * 3600:.0f} arcsec of {PL[24, i][0]} {PL[24, i][1]:+}', url='https://irsa.ipac.caltech.edu/TAP/sync?FORMAT=csv&QUERY=' + Q(f"SELECT {c} FROM {t} WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{PL[24, i][0]},{PL[24, i][1]},{r}))=1"))
    for i in (1, 2, 3):
        q = table(24, f'{i}-light', lambda: spectrum(i)); N = near(i); own = min(N, key=lambda s: s[3]) if i != 3 else sorted(N, key=lambda s: s[3])[0]; ref = {b: own[2][b] for b in 'jhk'}; det = q['detector']; med = {d: (np.median(q['ratio'][det == d]), 1.2533 * q['ratio'][det == d].std(ddof=1) / np.sqrt((det == d).sum()), (det == d).sum(), q['ratio'][det == d].min(), q['ratio'][det == d].max()) for d in ('D2', 'D3', 'D4', 'D6')}; print(24, i, {d: tuple(np.round(v, 2)) for d, v in med.items()}, '2MASS stars', [(round(s[3], 1), s[2]['j'], s[2]['k']) for s in N])
        if i == 1:
            X = rd(f's24/raw/2mass_xsc_{PL[24, 1][0]}_{PL[24, 1][1]}.csv')[0]; st = [s for s in N if 9 < s[3] < 11][0]; far = [s for s in N if 15.5 < s[3] < 17][0]; whole = {b: mJy(b, float(X[b + '_m_ext'])) + mJy(b, st[2][b]) for b in 'jhk'}; print(24, 1, 'galaxy alone / point value', {b: round(mJy(b, float(X[b + '_m_ext'])) / mJy(b, ref[b]), 2) for b in 'jhk'}, 'with the star at 9.8 arcsec', {b: round(whole[b] / mJy(b, ref[b]), 2) for b in 'jhk'}, 'star at', round(far[3], 1), 'has', {b: round(mJy(b, far[2][b]) / mJy(b, ref[b]), 2) for b in 'jhk'}, 'radius', X['r_ext'])
        else: whole = {b: sum(mJy(b, s[2][b]) for s in N if s[3] < 8 and np.isfinite(s[2][b])) for b in 'jhk'}; print(24, i, 'all 2MASS stars within 8 arcsec / matched', {b: round(whole[b] / mJy(b, ref[b]), 2) for b in 'jhk'})
        def calc(fw=6.15):
            R = []
            for r in rd('s24/meas.csv'):
                if int(r['star']) != STAR[i] or r['det'] not in ('D2', 'D3'): continue
                b = 'j' if r['det'] == 'D2' else 'k'; h = fits.open(io.BytesIO(open(os.path.join(RAW, 's24', r['file']), 'rb').read() + b'\0' * 4000000), ignore_missing_end=True); s = inside(WCS(h[1].header, key=' '), PL[24, i], [(PL[24, i])] + [(s[0], s[1]) for s in N], fw); L = [10 ** (-.4 * (s_[2][b] - ref[b])) for s_ in N]; R.append((r['det'], F.cal(float(r['mjd']), True), r['mjd'], round(float(r['microJy']) / float(r['expected']), 3), round(float(np.nansum(np.array(L) * s[1:]) / s[0]), 3)))
            return ['detector', 'date', 'mjd', 'measured_ratio', 'calculated_ratio'], R
        if i > 1:
            c = table(24, f'{i}-calculated', calc)
            for d in ('D2', 'D3'): k = c['detector'] == d; print(24, i, d, k.sum(), 'measured %.2f calculated %.2f' % (np.median(c['measured_ratio'][k]), np.median(c['calculated_ratio'][k])), 'correlation %.2f' % np.corrcoef(c['measured_ratio'][k], c['calculated_ratio'][k])[0, 1])
            for fw in (7.5, 9): R = calc(fw)[1]; print(24, i, 'width', fw, [(d, round(np.median([x[4] for x in R if x[0] == d]), 2), round(np.corrcoef([x[3] for x in R if x[0] == d], [x[4] for x in R if x[0] == d])[0, 1], 2)) for d in ('D2', 'D3')])
        HH = 22 + 200 + 30 + 130 + 44; f = plt.figure(figsize=(3.2, HH / 100)); a = photo(f, (0, 22, 320, 200), im(f'ev/ps_24_{i}.jpg').crop((0, 90, 480, 390)), 40, {1: 'A galaxy with one curved arm', 2: 'Two bright neighbours', 3: 'Two stars side by side'}[i], (10, '10 arcsec')); w = np.linspace(0, 2 * np.pi, 100); a.plot(15.4 * np.cos(w), 15.4 * np.sin(w), color=CHALK, lw=1, ls=(0, (4, 3))); a.set_xlim(20, -20); a.set_ylim(-12.5, 12.5); b = f.add_axes([56 / 320, 44 / HH, 250 / 320, 130 / HH])
        if i == 2:
            for d, col, mk, l in (('D2', GOLD, 'o', 'detector 2: 1.1 to 1.6 micrometres'), ('D3', SOFT, 's', 'detector 3: 1.6 to 2.4 micrometres')): k = c['detector'] == d; pts(b, c['calculated_ratio'][k], c['measured_ratio'][k], None, col, mk, 4.2, l)
            b.plot([1.5, 6], [1.5, 6], color=LINE, lw=1); b.set_xlim(2, 6); b.set_ylim(0, 6.2); b.set_xlabel('Calculated from all stars near by (times)'); b.set_ylabel('Measured (times)'); legend(b, loc='lower right'); head(b, 'Picture by picture')
        else:
            x = q['wavelength_micrometres']; pts(b, x, q['light_millijansky'], q['error'], GOLD, 'o', 3, 'SPHEREx'); o = np.argsort(x); b.plot(x[o], q['expected_from_2mass_and_wise'][o], '.', color=SOFT, ms=3, label='expected by the list'); b.plot([WL[k] for k in 'jhk'], [whole[k] for k in 'jhk'], 's', mfc='none', mec=CHALK, ms=6, label={1: '2MASS, galaxy and star', 3: '2MASS, both stars'}[i]); b.set_xlim(1, 5.2); b.set_ylim(0, {1: 14, 3: 10.5}[i]); b.set_xlabel('Wavelength (micrometres)'); b.set_ylabel('Light (millijansky)'); legend(b, loc='upper right'); head(b, 'Measured and expected light'); print(24, i, 'highest', q['light_millijansky'].max())
        CAP = {1: 'The dashed circle is what we measured. The list we compared with gives only the light of the middle. The whole galaxy and the star above it, both from 2MASS, fit SPHEREx.', 2: 'The dashed circle is what we measured. Two bright stars stand just outside it, and their light reaches in. How much depends on the picture. The calculation follows, but is a fifth too high at longer waves.', 3: 'The dashed circle holds two stars of nearly equal light. The list gave the near infrared light of only one. Both together fit SPHEREx to within about a tenth.'}
        ALT = {1: 'Picture of a pinkish galaxy with a curved arm, a star above it and one to the right. Below, yellow points lie far above blue dots at short wavelengths and meet them at long ones; three white squares lie on the yellow points.', 2: 'Picture of a small star with two red ones beside it, inside a dashed circle; one bright star at the left edge and one below. Below, points along a slanted line.', 3: 'Picture of two bright stars that touch, inside a dashed circle. Below, yellow points form a falling curve above blue dots; three white squares lie near the yellow points.'}
        NOTE = {1: f'Expected: straight line between the values of 2MASS and AllWISE in one entry, then adjusted to the other stars of each picture; so it can differ at the same wavelength. The star at the right edge, 16 arcsec away, also sends some light into the circle; that is not counted in the white squares. The picture is from Pan-STARRS, taken years before.', 2: 'Times: compared with the light the list gives for the star alone. The calculation puts all 2MASS stars within 25 arcsec on the picture points of SPHEREx, each as a round spot 6.15 arcsec wide. It was made on 31 December 2026, after the measurements were known; nothing in it was fitted. With spots 7.5 and 9 arcsec wide it follows as well.', 3: 'Expected: straight line between the values of 2MASS and AllWISE in one entry. White squares: 2MASS stars within 8 arcsec, added up.'}
        entry(24, i, save(f, 24, {1: '1-galaxy', 2: '2-neighbours', 3: '3-double-star'}[i], True), CAP[i], ALT[i], [S_pic('ps', (24, i), 40), CU, T2(i)] + ([T2(1, 'fp_xsc', 'designation,ra,dec,j_m_ext,h_m_ext,k_m_ext,r_ext', .01)] if i == 1 else []), [PS1, CDS, SPX, TMN], [f'{i}-light'] + ([f'{i}-calculated'] if i > 1 else []), 'yes', NOTE[i] + ' North is up, east is left.')
    A = [CU]; PS = S('MAST at STScI', 'Pan-STARRS DR2 stacked pictures, y, i and g', '7 places, 60 arcsec wide', url='https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=141.82442+-27.96995&filter=color')
    original(24, 0, 's24/pic_kind_a.png', 'odd-ones', 'The six stars that passed our limit. Points: SPHEREx. Black: what the older surveys let expect.', 'Six small plots; coloured points lie above black dots at short wavelengths and come closer at long ones.', A + [T2(1)], [SPX, TMN], 'first look')
    original(24, 0, 's24/pic_close.png', 'close', 'Seven places in four detectors of SPHEREx, close up. One point is 6.15 arcsec wide.', 'Twenty-eight dark squares with a few white blocks in the middle and at the edges.', A, [SPX], 'first look')
    original(24, 0, 's24/pic_random30.png', 'random', 'Thirty stars drawn at random: light over wavelength. Most agree with the older surveys.', 'Thirty small plots of falling curves of coloured points.', A, [SPX], 'first look')
    original(24, 0, 's24/pic_fields.png', 'fields', 'The whole field in one picture of each of the four detectors.', 'Four dark square pictures with many white dots of stars; the last one is noisier.', A, [SPX], 'first look', photo=True)
    original(24, 0, 's24/pic_ps.png', 'pan-starrs', 'Seven places in Pan-STARRS; the ring is what was measured in SPHEREx. Opened after the first look was saved.', 'Seven colour pictures with a white ring; the first shows a galaxy, others stars close together.', [PS], [PS1], 'after the first look', photo=True)

# ================================================================ look 25
EXP = {'blue': [('614870', '31 January 2017, 06:58 UTC', 'green light (g), 90 s', 'a', 'N9'), ('614871', '31 January 2017, 07:00 UTC', 'red light (r), 90 s', 'c', 'N9')], 'green': [('627871', '9 March 2017, 08:57 UTC', 'red light (r), 100 s', 'a', None), ('627870', '9 March 2017, 08:55 UTC', 'green light (g), 60 s', 'a', None)]}
def expo(n, x): return np.asarray(im(f'ev/exp_{n}_{x}.jpg').convert('L')).astype(float)
def across(I, a, b, w=9):
    """Values across a line from a to b (picture points), sampled every half point along it."""
    from scipy.ndimage import map_coordinates
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); d = (b - a) / L; n = np.array([-d[1], d[0]]); u = np.arange(0, L, .5); v = np.arange(-w, w + .01, .1); P = a + u[:, None, None] * d + v[None, :, None] * n; return v, map_coordinates(I, [P[..., 1], P[..., 0]], order=1)
def width(p, x):
    p = p - np.median(np.r_[p[:20], p[-20:]]); j = p.argmax(); h = p[j] / 2; l = r = j
    while p[l] > h: l -= 1
    while p[r] > h: r += 1
    c = lambda a, b: x[a] + (h - p[a]) / (p[b] - p[a]) * (x[b] - x[a]); return c(r - 1, r) - c(l, l + 1)
def ring(I, x, y):
    """Mean profile of a star through its middle, over 16 directions."""
    from scipy.ndimage import map_coordinates
    v = np.arange(-9, 9.01, .1); s = np.clip(I[y - 6:y + 7, x - 6:x + 7] - np.median(I[I > 3]), 0, None); g = np.arange(-6, 7); cx, cy = x + (s * g).sum() / s.sum(), y + (s * g[:, None]).sum() / s.sum(); return v, np.mean([map_coordinates(I, [cy + v * np.sin(a), cx + v * np.cos(a)], order=1) for a in np.arange(0, np.pi, np.pi / 16)], 0)
def look25():
    P = tuple((*PL[25, i], str(i)) for i in (1, 2))
    overview(25, P, 'Look 25: the circle', 'The circle of look 25, 0.4 degrees wide, on old red photographs. Marked: the places of 1 the blue smudge and 2 the green line. Both marks belong to single later pictures, so they are not here.', 'Photograph of a star field with a dashed circle. Mark 1 is below the middle; mark 2 is right of the middle. Nothing special is at either place.')
    INDEX[-1]['sources'][0]['downloaded'] = NEW; INDEX[-1]['credit'] = [F.UK, F.AAO, CDS]
    def points(n, box):
        """Points of the single exposures that are brighter than the sky by five times the noise. The pictures themselves are not shown: no licence was found for single exposures."""
        R = []
        for x, *_ in EXP[n]: I = expo(n, x); m = np.median(I[I > 3]); s = 1.4826 * np.median(abs(I[I > 3] - m)); yy, xx = np.nonzero(I > m + 5 * s); R += [(x, int(c), int(r), int(I[r, c] - m), round(float(s), 1)) for r, c in zip(yy, xx) if box[0] <= c < box[1] and box[2] <= r < box[3]]
        return ['exposure', 'x_point', 'y_point', 'light_above_sky_picture_units', 'noise'], R
    def cont(t, x, n, box, ttl, sub, f, bar=None):
        from matplotlib.collections import PatchCollection; from matplotlib.patches import Rectangle
        HH = f.get_figheight() * 100; a = f.add_axes([box[0] / 320, 1 - (box[1] + box[3]) / HH, box[2] / 320, box[3] / HH]); k = t['exposure'].astype(float) == float(x); a.add_collection(PatchCollection([Rectangle((c, r), 1, 1) for c, r in zip(t['x_point'][k], t['y_point'][k])], fc=CHALK, ec='none')); a.set_xlim(n[0], n[1]); a.set_ylim(n[3], n[2]); a.set_xticks([]); a.set_yticks([]); [q.set_color(LINE) for q in a.spines.values()]; [q.set_visible(True) for q in a.spines.values()]; a.set_facecolor('#000000'); f.text((box[0] or 6) / 320, 1 - (box[1] - 5) / HH, ttl, weight=700, size=9.2, va='bottom')
        if bar: L = bar / .262; x0 = n[0] + .05 * (n[1] - n[0]); y0 = n[3] - .06 * (n[3] - n[2]); a.plot([x0, x0 + L], [y0, y0], color=GOLD, lw=1.6, solid_capstyle='butt'); a.text(x0 + L + .03 * (n[1] - n[0]), y0, f'{bar} arcsec', va='center', size=8.6)
        return a
    SE = lambda n: S('Legacy Surveys viewer', 'single exposures of the Dark Energy Camera used in DR10', ' and '.join(x for x, *_ in EXP[n]), day=NEW, url=[f'https://www.legacysurvey.org/viewer/exposures/?ra={PL[25, 1 if n == "blue" else 2][0]}&dec={PL[25, 1 if n == "blue" else 2][1]:.4f}&layer=ls-dr10'], later='The agent saw smaller cut-outs of the same exposures; these were fetched for the figure.')
    CO = lambda k: S('Legacy Surveys viewer', 'DESI Legacy Surveys DR10 colour', f'42 arcsec around {PL[25, k][0]} {PL[25, k][1]:+}', url=f'https://www.legacysurvey.org/viewer/jpeg-cutout?ra={PL[25, k][0]}&dec={PL[25, k][1]}&layer=ls-dr10&pixscale=0.262&size=160')
    # --- 1
    I1, I2 = expo('blue', '614870'), expo('blue', '614871'); from scipy.ndimage import label
    m, s = (lambda I: (np.median(I[I > 3]), 1.4826 * np.median(abs(I[I > 3] - np.median(I[I > 3])))))(I1); L, k = label(I1 > m + 5 * s, np.ones((3, 3))); q = L == L[93, 102]; yy, xx = np.nonzero(q); C = np.linalg.eigh(np.cov(np.vstack([xx, yy])))[1][:, 1]; u = (xx - xx.mean()) * C[0] + (yy - yy.mean()) * C[1]; print(25, 1, 'mark: points', q.sum(), 'length %.1f arcsec' % ((np.ptp(u) + 1) * .262), 'noise', round(s, 1), 'light in the same points two minutes later, mean over sky / its error: %.1f' % ((I2[q].mean() - np.median(I2[I2 > 3])) / (I2[I2 > 3].std() / np.sqrt(q.sum()))), 'sharpest edges: neighbours that fall from 250 or more to under 60 within one point', sum(1 for a, b in zip(yy, xx) if I1[a, b] >= 250 and min(I1[a, b - 1], I1[a, b + 1]) < 60))
    f = plt.figure(figsize=(3.2, 3.98)); ph = photo(f, (0, 22, 156, 156), im('s25/raw/two_blue.jpg').resize((640, 640), Image.LANCZOS), 42, 'All pictures together', (10, '10 arcsec')); f.text(164 / 320, 1 - 22 / 398, 'In the colour picture, a blue\nsmudge. Below, every point of\nthe two single pictures that is\nclearly brighter than the sky.\nThe mark is there only once.', size=9, va='top', linespacing=1.25)
    T1 = table(25, '1-points', lambda: points('blue', (60, 140, 57, 137))); cont(T1, '614870', (60, 140, 57, 137), (2, 208, 152, 152), '06:58 UTC', '', f, 5); cont(T1, '614871', (60, 140, 57, 137), (166, 208, 152, 152), '07:00 UTC', '', f)
    f.text(6 / 320, 14 / 398, '31 January 2017. Left g, right r light, 90 seconds each.', size=8.6)
    entry(25, 1, save(f, 25, '1-smudge', True), 'The blue smudge comes from one picture of 90 seconds. There it is a sharp V. Two minutes later, in another colour, nothing is at this place. The figure does not show what made it.', 'Three pictures. Top: a colour picture with a short blue smudge among faint stars. Below, two black fields. Left: two strokes of white points that meet at the lower end. Right: nearly empty.', [CO(1), SE('blue')], [LEG, DEC], ['1-points'], 'partly', 'White: points brighter than the sky by five times the noise; one point is 0.262 arcsec. They are drawn from numbers in the direction of the camera, not with north up. We found no licence for the single pictures, so we do not show them. The two pictures are in different colours, so a source of pure green light would also be missing in the second.')
    # --- 2
    I = expo('green', '627871'); best = max(((np.median(across(I, (a, 113), (b, 2))[1][:, 84:97].mean(1)), a, b) for a in np.arange(88, 98, .5) for b in np.arange(137, 148, .5))); a, b = (best[1], 113), (best[2], 2); v, Z = across(I, a, b); uu = np.arange(len(Z)) * .5 * .262
    def prof():
        R = []; m = np.median(I[I > 3]); line = Z[(uu < 16)].mean(0); sv, st = ring(I, 169, 163)
        for nm, p in (('line', line), ('star', st)): p = p - np.median(np.r_[p[:20], p[-20:]]); R += [(nm, round(x * .262, 3), round(float(y / p.max()), 3)) for x, y in zip(v[::2], p[::2])]
        return ['what', 'arcsec_from_the_middle', 'light_highest_1'], R
    t = table(25, '2-width', prof); W = {n: width(np.array(t['light_highest_1'][t['what'] == n]), t['arcsec_from_the_middle'][t['what'] == n]) for n in ('line', 'star')}; parts = [round(width(Z[(uu >= l) & (uu < h)].mean(0), v) * .262, 2) for l, h in ((0, 8), (8, 16), (25, 32))]; print(25, 2, 'from', a, 'to', b, 'length seen %.0f arcsec, runs out of the picture' % (np.hypot(b[0] - a[0], b[1] - a[1]) * .262), 'width', {k: round(x, 2) for k, x in W.items()}, 'in three parts', parts, 'other stars', [round(width(ring(expo(n, x), *p)[1], v) * .262, 2) for n, x, p in (('blue', '614870', (46, 24)), ('blue', '614871', (46, 24)))])
    HH = 22 + 156 + 30 + 156 + 34 + 110 + 44; f = plt.figure(figsize=(3.2, HH / 100)); photo(f, (0, 22, 156, 156), im('s25/raw/two_green.jpg').resize((640, 640), Image.LANCZOS), 42, 'All pictures together', (10, '10 arcsec')); f.text(164 / 320, 1 - 22 / HH, 'In the colour picture, a short\ngreen line. Below, every bright\npoint of two single pictures.\nThe line is longer there and\nruns out at the top. It is in\nonly one of the two.', size=9, va='top', linespacing=1.25)
    T2 = table(25, '2-points', lambda: points('green', (20, 195, 0, 175))); cont(T2, '627871', (20, 195, 0, 175), (2, 208, 152, 152), 'Red light, 08:57', '', f, 10); cont(T2, '627870', (20, 195, 0, 175), (166, 208, 152, 152), 'Green light, 08:55', '', f)
    a = f.add_axes([56 / 320, 44 / HH, 250 / 320, 110 / HH])
    for n, c, ls in (('line', GOLD, '-'), ('star', SOFT, (0, (4, 2)))): k = t['what'] == n; a.plot(t['arcsec_from_the_middle'][k], t['light_highest_1'][k], color=c, ls=ls, lw=1.6, label=f'{n}, {W[n]:.1f} arcsec wide')
    a.set_xlim(-2.4, 2.4); a.set_ylim(-.1, 1.45); a.set_xlabel('Arcsec from the middle'); a.set_ylabel('Light (highest = 1)'); legend(a, loc='upper right'); head(a, 'The line is sharper than this star')
    entry(25, 2, save(f, 25, '2-line', True), 'The line is in one picture of 100 seconds only and is less than half as wide as the star we compared. Light through the telescope is blurred like the stars, so the line most probably arose in the camera.', 'Four parts. A colour picture with a thin green line beside a bright star. A black field with a long straight line of white points that passes a large blot, a bright star. The same field without the line. A plot with a narrow and a wide peak.', [CO(2), SE('green')], [LEG, DEC], ['2-points', '2-width'], 'partly', f'White: points brighter than the sky by five times the noise, drawn from numbers in the direction of the camera, not with north up. We found no licence for the single pictures, so we do not show them. 9 March 2017. Width at half height, measured in the pictures (JPG) of the viewer on 31 December 2026: line {W["line"]:.2f} arcsec, one faint star {W["star"]:.2f}. Bright stars are cut off at full white and cannot be measured. The bright vertical stripe at the left edge of the full picture is a fault of the chip and is cut off here.')
    A = [S('Legacy Surveys viewer', 'DESI Legacy Surveys DR10 colour', '0.4 degree around 161.0882 -30.9389', url='https://www.legacysurvey.org/viewer?ra=161.0882&dec=-30.9389&layer=ls-dr10&zoom=12')]; C = [LEG]
    original(25, 0, 's25/pic_field.png', 'field', 'The whole field, one point per arcsec. Coloured circles: objects that passed one of our four limits.', 'A square star field in colour with bright stars that have long stripes, many small coloured circles and one large thin circle.', A, C, 'first look', photo=True)
    original(25, 0, 's25/pic_picks.png', 'picks', 'The 24 strongest picks: very bright stars, small galaxies, stars beside brighter ones, close pairs.', 'Four rows of six small colour pictures. The first row shows burnt-out stars, the second small galaxies.', A, C, 'first look', photo=True)
    original(25, 0, 's25/pic_random30.png', 'random', 'Thirty points of light drawn at random.', 'Thirty small colour pictures of faint stars and galaxies on black.', A, C, 'first look', photo=True)
    original(25, 0, 's25/pic_specks.png', 'one-colour', 'Eleven marks that shine in one colour only. All but the blue smudge are stripes of very bright stars.', 'Eleven small coarse pictures; ten show a wide coloured stripe, one a small blue smudge.', A, C, 'first look', photo=True)
    original(25, 0, 's25/pic_two.png', 'two-marks', 'The two marks in colour and in each colour alone.', 'Two rows of four pictures. Upper row: a blue smudge, seen in one of three grey pictures. Lower row: a thin green line, strong in one grey picture and weak in another.', [CO(1), CO(2)], C, 'first look', photo=True)

LOOKS = {21: look21, 22: look22, 23: look23, 24: look24, 25: look25}
if __name__ == '__main__':
    p = os.path.join(OUT, 'index-21-25.json'); old = json.load(open(p))['figures'] if os.path.exists(p) else []
    if sys.argv[1:] == ['links']: F.links(old); [F.busy(e) for e in old]; keep = old
    else:
        want = [int(x) for x in sys.argv[1:]] or sorted(LOOKS)
        for n in want: LOOKS[n]()
        known = {l['url']: l for e in old for l in e.get('source_links', []) if 'answer' in l}
        for e in INDEX:
            for l in e['source_links']: l.update({k: known[l['url']][k] for k in ('answer', 'opened') if l['url'] in known})
            F.busy(e)
        keep = [e for e in old if e['look'] not in want] + INDEX; keep.sort(key=lambda e: (e['look'], e['kind'] == 'original', str(e['odd'])))
    about = json.load(open(os.path.join(F.ROOT, 'site/looks/evidence/index.json')))['about']; about = about[:about.index('trials/random/')] + 'trials/random/figures-21-25.py' + about[about.index('; original ='):]
    json.dump(dict(about=about, figures=keep), open(p, 'w'), indent=1, ensure_ascii=False); print(len(keep), 'entries')

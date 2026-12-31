"""Draws the evidence figures for looks 6 to 10 and writes the numbers behind them.

    python trials/random/figures-06-10.py            all looks
    python trials/random/figures-06-10.py 8          only look 8
    python trials/random/figures-06-10.py links      opens every address and notes the answer

Same helpers and the same form as figures.py (looks 1 to 5). Raw data: data/next (unpacked from data/kept, plus ev/ = fetched after the looks).
Without the raw data the figures are drawn from the CSV files where that is possible. For the page font: PYTHONPATH=data/next/pylib (brotli).
"""
import csv, glob, importlib.util, io, json, os, sys, warnings
import numpy as np
from PIL import Image
warnings.filterwarnings('ignore')
_s = importlib.util.spec_from_file_location('figures', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures.py')); F = importlib.util.module_from_spec(_s); _s.loader.exec_module(F)
F.OUT = OUT = os.path.join(F.ROOT, 'site-next', 'looks', 'evidence'); F.RAW = RAW = os.path.join(F.ROOT, 'data', 'next'); INDEX = F.INDEX
os.makedirs(OUT, exist_ok=True)
plt = F.plt; panels, head, pts, legend, year, years, save, table, raw, src, entry, original, mark, sky, HIPS, TAP, Q, GOLD, SOFT, CHALK, LINE, BG = (getattr(F, k) for k in 'panels head pts legend year years save table raw src entry original mark sky HIPS TAP Q GOLD SOFT CHALK LINE BG'.split())
GAIA, ZTF_, NEO, POSS1, POSS2 = F.GAIA, F.ZTF_, F.NEO, F.POSS1, F.POSS2
PS1 = 'Pan-STARRS1 Surveys (PS1); full thanks: see the page of credits.'; LEG = 'Legacy Surveys / D. Lang (Perimeter Institute). Licence: CC BY 4.0. Cut out, drawn or marked by us.'; CDS = 'Picture cut out by the service hips2fits, provided by CDS.'
SPX = 'Data: SPHEREx, IRSA. Figure: findintelligentlife'; TWO = '2MASS, IPAC/Caltech and University of Massachusetts'; WIS = 'unWISE / NASA/JPL-Caltech / D. Lang (Perimeter Institute). Cut out and arranged by us.'; AWI = 'AllWISE: Courtesy NASA/JPL-Caltech. Cut out and arranged by us.'
F.FIELD.update({6: (6.3023, -12.5024), 7: (283.2123, 56.5359), 8: (289.0533, -44.7888), 9: (59.7401, 36.7843), 10: (296.9342, -56.3008)})
_G = 'Gaia DR4 '
F.OBJECT.update({(6, 1): _G + '2423782678018691712; ASASSN-V J002519.75-123302.9 (VSX)', (6, 2): _G + '2423784292925711360; J002549.05-122659.2 (Million Quasars)', (6, 3): _G + '2423406335804392704 and ' + _G + '2423406335804392832',
    (7, 1): 'No catalogue entry; seen only on Palomar plate SJ04117', (7, 2): _G + '2153224713605023744; WISEA J185135.47+563722.1 (NED)', (7, 3): 'WISEA J185405.17+563257.7 (NED), the faint dot under the glow',
    (8, 1): 'No object: the glow of the air at 1.083 micrometres', (8, 2): 'No object: an echo in the camera', (8, 3): 'No object: a particle hit in the camera',
    (9, 1): _G + '220277847433997056; CSS_J035802.5+364909 (VSX)', (9, 2): _G + '220261973235075840; WISEA J035852.24+364129.7 (NED)', (9, 3): _G + '220278465909473408; WISEA J035820.11+364959.8 (NED)',
    (10, 1): _G + '6640734573146636544', (10, 2): 'Two Legacy Survey stars without a name in the lists we asked', (10, 3): 'No object: one exposure, Dark Energy Camera 757162'})
def opened(path):
    t = [x['time_utc'] for x in csv.DictReader(open(os.path.join(F.ROOT, 'trials/random/kept/pictures-opened-06-10.csv'))) if x['file'].endswith('/data/random/' + path)]
    # an earlier attempt to open plates.png failed (the file was not there yet)
    t = [x for x in t if path != 's7/plates.png' or x[11:19] >= '16:14:11']; return min(t) if t else None
F.opened = opened
DR4COL = 'source_id,ra,dec,parallax,parallax_error,pmra,pmdec,ruwe,phot_g_mean_mag,bp_rp'
def S_gaia(*ids, what='source table', later=True, note=None): return src('ESA Gaia Archive', 'Gaia DR4, ' + what, ', '.join(_G + i for i in ids), url=TAP(f"SELECT {DR4COL} FROM gaiadr4.gaia_source WHERE source_id IN ({','.join(ids)})"), link_note=note, later=later)
def S_ztf(ra, de, later=None): return src('NASA/IPAC Infrared Science Archive', 'ZTF light curves, public release of the day', f'object at {ra} {de:+}', url=f'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20{ra}%20{de}%200.0005&FORMAT=CSV&BAD_CATFLAGS_MASK=32768', later=later)
def S_ps(ra, de): return src('MAST at STScI', 'Pan-STARRS DR2, single detections', f'object at {ra} {de:+}', url=f'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?ra={ra}&dec={de}&radius=0.0005&columns=[obsTime,filterID,psfFlux,psfFluxErr,psfQfPerfect,ra,dec]')
def S_spx(*w): return src('NASA/IPAC Infrared Science Archive', 'SPHEREx DR1, single pictures', '; '.join(f'camera {c}, {t}' for _, c, t in w), url=[f'https://irsa.ipac.caltech.edu/datalink/links/spherex?ID=ivo://irsa.ipac/spherex_dr1?{i}/D{c}' for i, c, _ in w])
def S_nsc(what): return src('NOIRLab Astro Data Lab', 'DESI Legacy Imaging Surveys DR10, tractor table', what, url='https://datalab.noirlab.edu/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=' + Q("SELECT TOP 100 ra,dec,type,mag_g,mag_r,mag_i,mag_z,snr_g,snr_r,snr_z,nobs_g,nobs_r,nobs_z,maskbits FROM ls_dr10.tractor WHERE ra BETWEEN 296.574 AND 297.295 AND dec BETWEEN -56.5008 AND -56.1008 AND snr_z>8 AND mag_z<21.5"), link_note='The address gives the first 100 rows only; take out TOP 100 for all (about 1 MB).')
def S_hips(name, h, ra, de, fov, n, later=True): return src('CDS hips2fits', name, f'{fov * 3600:.0f} arcsec around {ra} {de:+}', url=HIPS(h, ra, de, fov, n), later=later)
H = {'leg': ('DESI Legacy Surveys DR10 colour', 'CDS/P/DESI-Legacy-Surveys/DR10/color'), 'ps': ('Pan-STARRS DR1 colour', 'CDS/P/PanSTARRS/DR1/color-i-r-g'), 'dss': ('DSS2 colour', 'CDS/P/DSS2/color'), 'dssr': ('DSS2 red', 'CDS/P/DSS2/red'), 'dssb': ('DSS2 blue', 'CDS/P/DSS2/blue'), 'dssn': ('DSS2 infrared', 'CDS/P/DSS2/NIR'),
     'un': ('unWISE colour', 'CDS/P/unWISE/color-W2-W1W2-W1'), 'aw': ('AllWISE colour', 'CDS/P/allWISE/color'), '2m': ('2MASS colour', 'CDS/P/2MASS/color')}
def grid(keys, places, fov):   # addresses of the pictures in a grid that the agent opened
    return [src('CDS hips2fits', H[k][0], f'{len(places)} place(s), {fov} arcsec wide', url=[HIPS(H[k][1], r, d, fov / 3600, 300) for r, d in places]) for k in keys]
def pl(v, r, d): return f'https://archive.stsci.edu/cgi-bin/dss_search?v={v}&r={r}&d={d}&e=J2000&h=4&w=4&f=fits&c=none'
P7 = {'blue 1952': ('poss1_blue', 'Palomar blue plate O542, 27 July 1952, 10 minutes'), 'red 1952': ('poss1_red', 'Palomar red plate E542, 27 July 1952, 60 minutes'), 'blue 1991': ('poss2ukstu_blue', 'Palomar blue plate SJ04117, 2 August 1991, 55 minutes'), 'red 1991': ('poss2ukstu_red', 'Palomar red plate SF04026, 18 June 1991, 100 minutes'), 'infrared 1996': ('poss2ukstu_ir', 'Palomar infrared plate SN06972, 14 August 1996, 60 minutes')}
F.PLATES.update({k: (f'ev/{v}.fits', pl(v, 283.303, 56.451)) for k, (v, _) in P7.items()})
def S_dss(*p): return [src('Digitized Sky Survey, MAST at STScI', P7[k][1], 'plate ' + k, url=F.PLATES[k][1], later='The agent saw this plate during the look or its check in the picture service of CDS or in a smaller cut-out; this cut-out was fetched for the figure.') for k in p]
def binned(t, m, band, lo, hi, w=.25):
    R = []
    for x in np.arange(lo, hi, w):
        k = (t >= x) & (t < x + w)
        if k.sum() > 2: v = m[k]; R.append((band, round(float(t[k].mean()), 3), round(float(np.median(v)), 4), round(float(1.2533 * 1.4826 * np.median(abs(v - np.median(v))) / np.sqrt(k.sum())), 4), int(k.sum())))
    return R

def overview(look, P, title, caption, alt, square=0, r=12, show=None, hips='CDS/P/DSS2/red', name=None):
    """Field on red photographs, the drawn circle (12 arcmin) or square, and the marks."""
    ra0, de0 = F.FIELD[look]; f = plt.figure(figsize=(3.2, 3.42)); a = f.add_axes([0, 0, 1, 320 / 342]); R = 13.2
    im = np.asarray(Image.open(os.path.join(RAW, 'ev', name or f'dss_{look}.jpg')).convert('L')).astype(float); im = np.clip((im - 28) * 1.6, 0, 255) if name else im
    a.imshow(im, cmap='gray', vmin=0, vmax=255, extent=[R, -R, -R, R], interpolation='lanczos'); a.set_axis_off(); a.set_xlim(R, -R); a.set_ylim(-R, R)
    f.text(6 / 320, 1 - 16 / 342, title, weight=700, size=9.4)
    if square: s = square * 30; a.plot([s, -s, -s, s, s], [s, s, -s, -s, s], color=CHALK, lw=1, ls=(0, (4, 3)))
    else: w = np.linspace(0, 2 * np.pi, 200); a.plot(r * np.cos(w), r * np.sin(w), color=CHALK, lw=1, ls=(0, (4, 3)))
    y = -12.6 if not square or square < .3 else -11.2; x0 = 12.6 if y < -12 else 11.4
    a.plot([x0, x0 - 5], [y, y], color=CHALK, lw=1.6, solid_capstyle='butt'); a.text(x0 - 5.3, y, '5 arcmin', va='center', size=8.6, bbox=dict(fc='#000000', ec='none', alpha=.6, pad=1))
    for q, d, n in show or P: mark(a, (q - ra0) * np.cos(np.radians(de0)) * 60, (d - de0) * 60, .45, .55, n)
    table(look, 'overview', lambda: (['number', 'ra_deg', 'dec_deg'], [('centre', ra0, de0)] + [(n, q, d) for q, d, n in P]))
    entry(look, 0, save(f, look, 'overview', True), caption, alt, [src('Digitized Sky Survey through CDS hips2fits', 'DSS2 ' + hips.split('/')[-1], f'field around {ra0} {de0:+}', url=HIPS(hips, ra0, de0, .44, 1000), later=True)], ([F.UK] + [F.AAO] * (look != 10) if look in (8, 10, 6) else [POSS2]) + [CDS], ['overview'], note='The background picture was fetched for this figure; the agent did not look at it during the look. It is put together from plates, so it has no single date.')

def photo(f, box, img, w, title=None, bar=None):
    """Colour picture; axes in arcsec east and north of its middle."""
    HH = f.get_figheight() * 100; x, y, bw, bh = box; a = f.add_axes([x / 320, 1 - (y + bh) / HH, bw / 320, bh / HH]); im = np.asarray(img); h = w * bh / bw
    a.imshow(im, extent=[w / 2, -w / 2, -h / 2, h / 2], interpolation='lanczos', aspect='auto', cmap='gray'); a.set_xticks([]); a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]
    if title: f.text(x / 320 if x else 6 / 320, 1 - (y - 5) / HH, title, weight=700, size=9.2, va='bottom')
    if bar: x0 = w * .46; y0 = -h / 2 + 11 * h / bh; a.plot([x0, x0 - bar[0]], [y0, y0], color=CHALK, lw=1.6, solid_capstyle='butt'); a.text(x0 - bar[0] - .02 * w, y0, bar[1], va='center', size=8.6, bbox=dict(fc='#000000', ec='none', alpha=.6, pad=1))
    return a

# ================================================================ look 6
def look6():
    P = ((6.33235, -12.55082, '1'), (6.45442, -12.44977, '2'), (6.21854, -12.63295, '3'))
    overview(6, P, 'Look 6: the circle', 'The circle of look 6, 0.4 degrees wide, on old red photographs. Marked: 1 the star that slowly grows brighter, 2 the restless blue dot, 3 the object with an odd shape.',
             'Photograph of a thin field of stars with a dashed circle. Mark 1 is below the middle, 2 at the left, 3 at the lower right.')
    def neo(i, ref):
        z = np.load(os.path.join(RAW, 's6/o.npz')); S = z['S']; ids = set(S[(S[:, 4] < 15.3) & (S[:, 3] > 100), 0].astype(int)); lab, m, t, e = z['lab'], z['w1'], year(z['mjd']), z['e1']; R = []
        v = np.floor((t - 2013.9) * 2).astype(int); drift = {}
        for q in np.unique(v):
            d = []
            for j in ids:
                if j == i: continue
                k = (lab == j) & np.isfinite(m); kk = k & (v == q)
                if kk.sum() > 4 and np.nanmedian(m[k]) < 13.5: d.append(np.median(m[kk]) - np.median(m[k]))
            drift[q] = np.median(d) if len(d) > 5 else np.nan
        k0 = (lab == i) & np.isfinite(m)
        for q in np.unique(v[k0]):
            k = k0 & (v == q); x = m[k]
            if len(x) > 3: R.append(('W1', round(float(t[k].mean()), 3), round(float(np.median(x)), 4), round(float(1.2533 * 1.4826 * np.median(abs(x - np.median(x))) / np.sqrt(len(x))), 4), len(x), round(float(drift[q]), 4)))
        return ['band', 'year', 'magnitude', 'error_magnitude', 'measurements', 'shift_of_the_other_stars_magnitude'], R
    def z6(n):
        R = []
        for b in ('zg', 'zr'): q = F.ztf(f's6/z_{n}.csv', b); R += binned(year([float(x['mjd']) for x in q]), np.array([float(x['mag']) for x in q]), b, 2018, 2026.01, .25)
        return ['band', 'year', 'magnitude', 'error_magnitude', 'measurements'], R
    for odd, i, n, nm, ra, de in ((1, 65, '6.33235', '1-slow-rise', 6.33235, -12.55082), (2, 131, '6.45442', '2-restless-dot', 6.45442, -12.44977)):
        w = table(6, f'{odd}-neowise', lambda: neo(i, 0)); z = table(6, f'{odd}-ztf', lambda: z6(n)); f, A = panels((130, 150)); a, b = A
        m = w['magnitude'] - (w['shift_of_the_other_stars_magnitude'] if odd == 1 else 0); pts(a, w['year'], m, w['error_magnitude'], GOLD, s=3.4, label='shared drift taken out' if odd == 1 else None)
        if odd == 1: pts(a, w['year'], w['magnitude'], None, SOFT, 's', 2.6, 'as measured', fill=False); legend(a, loc='upper left')
        a.invert_yaxis(); years(a, 2013.5, 2026, 2); a.set_ylabel('W1 (magnitude)')
        head(a, f'NEOWISE, infrared: {int(w["measurements"].sum())} measurements')
        off = {}
        for q, mk, l in (('zg', 's', 'green'), ('zr', 'o', 'red')): k = z['band'] == q; off[q] = np.median(z['magnitude'][k]); pts(b, z['year'][k], z['magnitude'][k] - off[q], z['error_magnitude'][k], SOFT if q == 'zr' else CHALK, mk, 3, l, fill=q == 'zr')
        b.invert_yaxis(); years(b, 2013.5, 2026, 2); b.set_ylabel('Change (magnitudes)'); legend(b, loc='upper left' if odd == 1 else 'lower left'); head(b, f'ZTF, visible light: {int(z["measurements"].sum())} measurements')
        A_ = [(y, np.median(z['magnitude'][(z['band'] == q) & (z['year'] >= y) & (z['year'] < y + 1)])) for q in ('zg', 'zr') for y in (2018, 2025)]
        print(6, odd, 'W1 range', np.ptp(m), 'ztf', A_)
        if odd == 1: entry(6, 1, save(f, 6, nm), 'As measured (squares), the star seems to dip and come back. Without the drift shared by all stars a slow rise since about 2019 is left. ZTF sees it too, larger. The figure does not show the cause.',
            'Two plots. Above, infrared brightness stays near 10.12 until 2019 and then rises by about 0.04 magnitudes until 2024. Below, visible light from 2018 to 2025 rises by about 0.16 magnitudes in both colours.', [F.S_neo(ra, de), S_ztf(ra, de)], [NEO, ZTF_], ['1-neowise', '1-ztf'], 'partly',
            'Points are medians: NEOWISE per visit (half a year apart), ZTF per quarter of a year. The correction is the median shift of the other stars brighter than W1 = 13.5 at the same visit. The first impression of a bowl came mostly from the drift of the camera; ZTF begins only in 2018. Spots are inferred from the fast turning in VSX, the X-rays and the cool surface.')
        else: entry(6, 2, save(f, 6, nm), 'Both surveys see this dot wander: up until about 2020, then down, by 0.2 magnitudes in the infrared and 0.6 in red light. Up means brighter. Quasars do this; the figure does not prove it.',
            'Two plots. Infrared brightness falls in 2014 and 2015, climbs until about 2020 and falls again. Visible light climbs until 2020 and then falls by about half a magnitude in green and red.', [F.S_neo(ra, de), S_ztf(ra, de)], [NEO, ZTF_], ['2-neowise', '2-ztf'], 'partly',
            'Points are medians: NEOWISE per visit, ZTF per quarter of a year. That it is a quasar rests on lists and on the low-resolution spectrum of Gaia, not on this figure.')
    # --- 3
    def det():
        z = np.load(os.path.join(RAW, 's6/o.npz')); c = np.cos(np.radians(12.5024)); k = z['lab'] == 15; x0, y0 = (6.21854 - 6.3023) * c * 3600, (-12.63295 + 12.5024) * 3600
        return ['year', 'arcsec_east', 'arcsec_north', 'w1_magnitude'], [(f'{year(t):.3f}', f'{a - x0:.2f}', f'{b - y0:.2f}', f'{m:.3f}') for a, b, t, m in zip(z['x'][k], z['y'][k], z['mjd'][k], z['w1'][k])]
    def fit(): S = np.load(os.path.join(RAW, 's6/o.npz'))['S']; k = (S[:, 4] < 15.3) & (S[:, 3] > 100); return ['ra_deg', 'dec_deg', 'w1_magnitude', 'misfit_reduced_chi2'], [(f'{s[14]:.5f}', f'{s[15]:.5f}', f'{s[4]:.2f}', f'{s[13]:.2f}') for s in S[k]]
    d = table(6, '3-single-measurements', det); s = table(6, '3-misfit', fit); G = ((6.21891989, -12.632339), (6.21810561, -12.633566)); table(6, '3-gaia', lambda: (['source_id', 'ra_deg', 'dec_deg', 'parallax_mas', 'error_mas', 'g_magnitude'], [('Gaia DR4 2423406335804392704', *G[0], 5.713, .052, 16.60), ('Gaia DR4 2423406335804392832', *G[1], 5.767, .057, 16.58)]))
    HH = 22 + 157 + 30 + 110 + 44; f = plt.figure(figsize=(3.2, HH / 100)); im = Image.open(os.path.join(RAW, 'ev/leg_6_3.jpg')); w = 24; n = round(480 * w / 40); im = im.crop(((480 - n) // 2,) * 2 + ((480 + n) // 2,) * 2)
    a = photo(f, (0, 22, 157, 157), im, w, 'Two stars', (5, '5 arcsec')); b = photo(f, (163, 22, 157, 157), im, w, 'One blur for WISE'); b.plot(d['arcsec_east'], d['arcsec_north'], '.', color=CHALK, ms=2.4, mew=0)
    c = f.add_axes([56 / 320, 44 / HH, 250 / 320, 110 / HH]); m = s['misfit_reduced_chi2']; c.plot(s['w1_magnitude'], m, 'o', color=SOFT, ms=2.4, mew=0); k = m > 20; c.plot(s['w1_magnitude'][k], m[k], 'o', color=GOLD, ms=5); c.set_yscale('log'); c.set_yticks([1, 3, 10, 30], ['1', '3', '10', '30']); c.minorticks_off(); c.set_xlabel('W1 brightness (magnitude)'); c.set_ylabel('Misfit (1 = normal)'); head(c, f'Misfit of the shape: {len(m)} bright objects'); c.annotate('this one', (s['w1_magnitude'][k][0], 30), (8, -4), textcoords='offset points', color=GOLD, weight=700)
    entry(6, 3, save(f, 6, '3-twin-stars', True), f'Two orange stars side by side. White dots, right: the {len(d["year"])} single measurements of WISE all fall between them, so it saw one long blur. That is why the shape did not fit.',
          'Two copies of a picture with two touching orange stars. On the right copy a cloud of small white dots lies between the two stars. Below, a plot: nearly all objects have a misfit near 1, this one 30.', [S_hips(*H['leg'], 6.21854, -12.63295, 40 / 3600, 480, 'The agent saw this place in the same picture service at another size; this cut-out was fetched for the figure.'), F.S_neo(6.21854, -12.63295, .0015), S_gaia('2423406335804392704', '2423406335804392832')], [LEG, CDS, NEO, GAIA], ['3-single-measurements', '3-misfit', '3-gaia'], 'yes',
          'The picture is the middle part, 24 arcsec wide, of the address given. The misfit is the median reduced chi-square of the W1 measurements of an object. The combined WISE list (AllWISE) does have two entries here; the single passes used in the look do not.')
    N = [src('NASA/IPAC Infrared Science Archive', 'NEOWISE single exposures, 2024 release', 'all sources within 0.2 degree of 6.3023 -12.5024', url='https://irsa.ipac.caltech.edu/TAP/sync?FORMAT=csv&QUERY=' + Q("SELECT TOP 100 ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w1rchi2,cc_flags,qual_frame FROM neowiser_p1bs_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',6.3023,-12.5024,0.2))=1"), link_note='The address gives the first 100 rows only; take out TOP 100 for all (about 41 MB).')]
    original(6, 0, 's6/pic.png', 'field', 'The field, 24 arcmin wide, in three surveys: Pan-STARRS, AllWISE (infrared) and old photographs. The agent opened this first.', 'Three square pictures of the same thin star field, the middle one with fewer, greenish dots.', grid(('ps', 'aw', 'dss'), [(6.3023, -12.5024)], 1440), [PS1, AWI, F.UK, F.AAO, CDS], 'first look')
    original(6, 0, 's6/a.png', 'summary', 'Summary by the computer: map of all measurements, loose points over time, scatter and colour against brightness.', 'Four working plots: a round dotted map, twenty vertical stripes, and two clouds of points.', N, [NEO], 'first look')
    for n_, w_ in (('top', 'the 25 objects that wander most'), ('out', 'the 30 largest single outliers'), ('rand', '30 objects drawn at random')): original(6, 0, f's6/{n_}.png', n_, f'NEOWISE curves of {w_}. Red line: middle of each visit. The spikes near the end of 2019 come from our own grouping.' if n_ != 'rand' else 'NEOWISE curves of 30 objects drawn at random, for comparison. Red line: middle of each visit.', f'Many small working plots of infrared brightness over time: {w_}.', N, [NEO], 'first look')
    original(6, 0, 's6/b.png', 'loose-points', 'Maps of the loose points that belong to no object: how many per place, and the bright ones coloured by time. No track of four or more points was found.', 'Two round maps, one a coloured grid, one with scattered coloured dots.', N, [NEO], 'first look')
    original(6, 0, 's6/cut.png', 'pictures', 'The three places, 90 arcsec wide. Rows: 1, 2, 3. Columns: Pan-STARRS, Legacy Surveys, unWISE (infrared). In the lowest row two stars touch.', 'Nine small pictures: a bright yellow star, a small blue dot, and two orange stars that touch.', grid(('ps', 'leg', 'un'), [(r, d) for r, d, _ in P], 90), [PS1, LEG, WIS, CDS], 'first look', size=900, photo=True)
    original(6, 0, 's6/z.png', 'ztf', 'ZTF of things 1 and 2, opened after the first look was saved: over time, search for a rhythm, folded on the best rhythm.', 'Six working plots of small coloured points. In the first column one star rises slowly and the other falls after 2020.', [S_ztf(6.33235, -12.55082), S_ztf(6.45442, -12.44977)], [ZTF_], 'after the first look')

# ================================================================ look 7
def look7():
    P = ((283.303, 56.451, '1'), (282.89785, 56.62283, '2'), (283.52183, 56.54956, '3'))
    overview(7, P, 'Look 7: the circle', 'The circle of look 7, 0.4 degrees wide, on old red photographs. Marked: 1 the place of the ribbon, 2 the fading blue dot, 3 the place that jumps in brightness.', 'Photograph of a dense star field with a dashed circle. Mark 1 is at the lower left, 2 at the upper right, 3 at the left edge.')
    HH = 22 + 230 + 30 + 157; f = plt.figure(figsize=(3.2, HH / 100)); q = (283.3003, 56.4510)
    sky(f, (0, 22, 320, 230), 'blue 1991', *q, 130, 'Blue, 2 August 1991: the ribbon', (30, '30 arcsec')); sky(f, (0, 282, 157, 157), 'red 1991', *q, 100, 'Red, 18 June 1991'); sky(f, (163, 282, 157, 157), 'blue 1952', *q, 100, 'Blue, 27 July 1952')
    def at():
        from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; d, W = F.plate('blue 1991'); m = np.load(os.path.join(RAW, 'ev/mark.npy')); yy, xx = np.nonzero(m); r, e = W.all_pix2world(xx, yy, 0); R = []
        for k in ('blue 1952', 'red 1952', 'red 1991', 'blue 1991', 'infrared 1996'): D, w = F.plate(k); x, y = w.all_world2pix(r, e, 0); v = map_coordinates(D, [y, x], order=1); b = np.median(D); s = 1.4826 * np.median(abs(D - b)); R.append((P7[k][1].replace(',', ';'), round((np.median(v) - b) / s, 1), round((v.max() - b) / s, 1), len(v)))
        return ['plate', 'middle_light_at_the_mark_in_sigma', 'highest_in_sigma', 'picture_points'], R
    t = table(7, '1-plates', at)
    entry(7, 1, save(f, 7, '1-ribbon', True), 'The ribbon is on the blue plate of 2 August 1991 only. A red plate six weeks earlier and a blue one of 1952 show empty sky. Such a sharp, folded outline looks like a flaw of plate or copy.',
          'Three photographs of the same place. In the first a pale ribbon, about 35 arcsec tall and folded like a figure 2, lies beside a star. In the other two there are only stars.', S_dss('blue 1991', 'red 1991', 'blue 1952', 'red 1952', 'infrared 1996'), [POSS2, POSS1], ['1-plates'], 'partly',
          'The numbers file compares the light at the exact place of the mark on five plates: 10 sigma above the sky on the blue plate of 1991, nothing on the other four. The infrared plate of 1996 and the red plate of 1952 are not drawn. The figure does not show whether the flaw is in the glass, the copy or the scan.')
    # --- 2
    def two():
        R = []
        for b in 'gr': q = [x for x in raw(f's7/zl_282.89785_56.62283_{b}.csv') if x['catflags'] == '0']; R += [('ZTF', *x) for x in binned(year([float(x['mjd']) for x in q]), np.array([float(x['mag']) for x in q]), {'g': 'green', 'r': 'red'}[b], 2018, 2026.01)]
        v = [(x['filterID'], year(float(x['obsTime'])), -2.5 * np.log10(float(x['psfFlux']) / 3631), 1.0857 * float(x['psfFluxErr']) / float(x['psfFlux'])) for x in raw('s7/ps_282.89785.csv') if float(x['psfFlux']) > 0]
        for i, b in (('1', 'green'), ('2', 'red')):
            for y in range(2010, 2015):
                w = [x for x in v if x[0] == i and int(x[1]) == y]
                if w: R.append(('Pan-STARRS', b, round(float(np.mean([x[1] for x in w])), 3), round(float(np.median([x[2] for x in w])), 4), round(float(np.median([x[3] for x in w])), 4), len(w)))
        return ['survey', 'band', 'year', 'magnitude', 'error_magnitude', 'measurements'], R
    t = table(7, '2-light', two); f, A = panels((130, 130))
    for a, b in zip(A, ('red', 'green')):
        for s, m, c in (('Pan-STARRS', 'D', CHALK), ('ZTF', 'o', GOLD)): k = (t['survey'] == s) & (t['band'] == b); pts(a, t['year'][k], t['magnitude'][k], t['error_magnitude'][k], c, m, 3.4, f'{s} ({int(t["measurements"][k].sum())})')
        a.invert_yaxis(); years(a, 2009.5, 2026.3, 4); a.set_ylabel('Magnitude'); head(a, b.capitalize() + ' light'); legend(a, loc='lower left')
    entry(7, 2, save(f, 7, '2-fading-dot'), 'Two surveys follow this dot from 2010 to 2025. It fades until late 2024 and climbs back, in green and red together. Up means brighter. Quasars swing like this; the figure does not prove that it is one.',
          'Two plots, red and green light. A few points around 19.9 in red from 2010 to 2013; then a slow fall from 19.4 in 2018 to 20.2 in 2024 and a rise in 2025. Green does the same.', [S_ztf(282.89785, 56.62283), S_ps(282.89785, 56.62283)], [ZTF_, PS1], ['2-light'], 'partly', 'Points are medians, ZTF per quarter of a year, Pan-STARRS per year; the Pan-STARRS bars are the typical error of one measurement. The two surveys use slightly different filters, so small steps between them mean nothing. The class quasar comes from Gaia and from the infrared colour.')
    # --- 3
    def chi(): q = [x for b in 'gr' for x in raw(f's7/zl_283.52183_56.54956_{b}.csv')]; return ['mjd', 'band', 'magnitude', 'error_magnitude', 'misfit_chi'], [(x['mjd'][:11], x['filtercode'], f'{float(x["mag"]):.3f}', f'{float(x["magerr"]):.3f}', f'{float(x["chi"]):.2f}') for x in q if x['catflags'] == '0']
    from astropy.io import fits; from astropy.wcs import WCS
    def rings():
        R = []
        for r in csv.DictReader(open(os.path.join(RAW, 'ev/z/list.csv'))):
            h = fits.open(os.path.join(RAW, 'ev/z', os.path.basename(r['file'])))[0]; d = h.data.astype(float); x, y = WCS(h.header).all_world2pix([[283.52183, 56.54956]], 0)[0]; yy, xx = np.indices(d.shape); q = np.hypot(xx - x, yy - y); b = np.nanpercentile(d, 20); R.append((os.path.basename(r['file']), r['mjd'], r['mag'], round(float(np.nanmedian(d[(q > 4) & (q < 9)]) - b), 1)))
        return ['picture', 'mjd', 'ztf_magnitude', 'light_in_ring_around_the_place_counts'], R
    def full(n):
        h = fits.open(os.path.join(RAW, 'ev/z', n))[0]; x, y = WCS(h.header).all_world2pix([[283.52183, 56.54956]], 0)[0]; d = h.data; return min(x, y, d.shape[1] - 1 - x, d.shape[0] - 1 - y) > 40 and np.isfinite(d[int(y) - 38:int(y) + 39, int(x) - 38:int(x) + 39]).all()
    c = table(7, '3-single-measurements', chi); g = table(7, '3-ring-light', rings); o = np.argsort(g['ztf_magnitude']); lo = o[0]; hi = [i for i in o if full(g['picture'][i]) and g['ztf_magnitude'][i] > 20][-1]
    from scipy.stats import spearmanr; print(7, 3, len(c['magnitude']), spearmanr(g['ztf_magnitude'], g['light_in_ring_around_the_place_counts']), g['light_in_ring_around_the_place_counts'][o])
    HH = 22 + 157 + 30 + 110 + 63 + 110 + 44; f = plt.figure(figsize=(3.2, HH / 100))
    for x, i in ((0, lo), (163, hi)):
        h = fits.open(os.path.join(RAW, 'ev/z', g['picture'][i]))[0]; d = h.data.astype(float); W = WCS(h.header); X, Y = W.all_world2pix([[283.52183, 56.54956]], 0)[0]; n = 40; from scipy.ndimage import map_coordinates; w = 80; u, v = np.meshgrid(np.linspace(w / 2, -w / 2, 320), np.linspace(w / 2, -w / 2, 320))
        p = W.all_world2pix(np.c_[(283.52183 + u / 3600 / np.cos(np.radians(56.55))).ravel(), (56.54956 + v / 3600).ravel()], 0); I = map_coordinates(np.nan_to_num(d, nan=np.nanpercentile(d, 20)), [p[:, 1], p[:, 0]], order=1, cval=np.nanpercentile(d, 20)).reshape(320, 320); b = np.nanpercentile(d, 20)
        s = 1.4826 * np.nanmedian(abs(d[d < np.nanpercentile(d, 40)] - np.nanpercentile(d, 20))) + 5; a = photo(f, (x, 22, 157, 157), np.clip(np.arcsinh((I - b + 10) / 25) / np.arcsinh(20), 0, 1), w, f'{F.cal(g["mjd"][i], True)}: {g["ztf_magnitude"][i]:.1f}', (20, '20 arcsec') if x == 0 else None); mark(a, 0, 0, 5, 6)
    a = f.add_axes([56 / 320, 1 - (22 + 157 + 30 + 110) / HH, 250 / 320, 110 / HH]); a.plot(g['ztf_magnitude'], g['light_in_ring_around_the_place_counts'], 'o', color=GOLD, ms=4); a.set_ylabel('Ring light (counts)'); a.set_xlabel('Brightness given by ZTF (magnitude)'); head(a, f'{len(g["mjd"])} raw pictures: light around the place')
    a2 = f.add_axes([56 / 320, 44 / HH, 250 / 320, 110 / HH]); a2.plot(c['magnitude'], c['misfit_chi'], 'o', color=SOFT, ms=2.4, mew=0); a2.set_yscale('log'); a2.set_yticks([1, 3, 10, 30], ['1', '3', '10', '30']); a2.minorticks_off(); a2.set_ylabel('Misfit (1 = normal)'); a2.set_xlabel('Brightness given by ZTF (magnitude)'); head(a2, f'{len(c["mjd"])} measurements: bright = bad fit')
    for x in (a, a2): x.set_xlim(17.4, 21.5)
    entry(7, 3, save(f, 7, '3-glow', True), f'When ZTF calls this place bright (left, {g["ztf_magnitude"][lo]:.1f}), a glow lies over it; when faint (right, {g["ztf_magnitude"][hi]:.1f}), the glow is weak. In 16 raw pictures the brightness follows the glow. Its source is not shown.',
          'Two raw pictures with the same four marks: on the left a large round-ended glow covers the marks, on the right the glow is weaker and hardly reaches them. Two plots: light around the place is strong when the brightness is high, and the misfit is large then too.', [S_ztf(283.52183, 56.54956), src('NASA/IPAC Infrared Science Archive', 'ZTF single exposures in red light', '16 cut-outs around 283.52183 +56.54956', url=[g_['url'] for g_ in csv.DictReader(open(os.path.join(RAW, 'ev/z/list.csv')))][:0] + [r['url'] for r in csv.DictReader(open(os.path.join(RAW, 'ev/z/list.csv'))) if os.path.basename(r['file']) in (g['picture'][lo], g['picture'][hi])], later='The agent opened three raw pictures after the first look. These 16, spread evenly over the brightness, were fetched for the figure.', link_note='Addresses of the two pictures shown; the names of all 16 are in 3-ring-light.csv.')], [ZTF_], ['3-ring-light', '3-single-measurements'], 'yes', 'Ring: 4 to 9 picture points from the place (1 point is about 1 arcsec), above the dark fifth of the same picture. The brighter magnitude has the smaller number.')
    # --- originals
    t_ = [src('NASA/IPAC Infrared Science Archive', 'ZTF object table', 'all entries within 0.2 degree of 283.2123 +56.5359', link_note='No direct link kept; the numbers are in the kept file of the look.')]
    c_ = [src('NASA/IPAC Infrared Science Archive', 'ZTF light curves, public release of the day', 'several objects of the field', link_note='Addresses for the three odd things stand under their figures.')]
    original(7, 0, 's7/pic.png', 'field', 'The field, 24 arcmin wide: Pan-STARRS on the left, old photographs on the right. The agent opened this first.', 'Two square colour pictures of a dense star field.', grid(('ps', 'dss'), [(283.2123, 56.5359)], 1440), [PS1, POSS2, CDS], 'first look', photo=True)
    original(7, 1, 's7/smudge.png', 'ribbon', 'The ribbon as the agent first saw it, 3 arcmin wide: blue, red and infrared photograph, then Pan-STARRS in colour. It is in the first picture only.', 'Four small pictures of the same stars. Only the first has a white folded ribbon.', grid(('dssb', 'dssr', 'dssn', 'ps'), [(283.3033, 56.4509)], 180), [POSS2, PS1, CDS], 'first look', photo=True)
    original(7, 0, 's7/t.png', 'ranking', 'Size of the change against brightness, in green and red, and the slow trend. The ten strongest were opened one by one.', 'Three working plots with clouds of small points; a few points stand far above the cloud.', t_, [ZTF_], 'first look')
    original(7, 0, 's7/cut.png', 'pictures', 'The ten places with the strongest change, 60 arcsec wide, as red photograph and in Pan-STARRS. Most are close pairs or stand beside a bright star.', 'Twenty small pictures in pairs: single stars, touching stars, glare of bright stars, one spiral galaxy.', grid(('dssr', 'ps'), [(282.89785, 56.62283), (283.52183, 56.54956)], 60), [POSS2, PS1, CDS], 'first look', size=1000, photo=True, note='The addresses lead to the two of the ten places that were counted as odd.')
    original(7, 0, 's7/lc.png', 'strongest', 'ZTF curves of the ten strongest changes, green and red. The first is thing 2, the last is thing 3.', 'Ten small working plots of brightness over time, most of them flat with wide scatter.', c_, [ZTF_], 'first look')
    original(7, 0, 's7/rlc.png', 'random', 'ZTF curves of objects drawn at random, in red, for comparison. They are flat.', 'Twenty small working plots of flat red clouds of points.', c_, [ZTF_], 'first look')
    original(7, 3, 's7/raw.png', 'raw-pictures', 'Three raw ZTF pictures of the place of thing 3 (red ring), opened after the first look was saved. In two of them a glow from the edge of the chip covers it.', 'Three small raw pictures; two show a bright bullet-shaped glow that reaches into a red ring.', [src('NASA/IPAC Infrared Science Archive', 'ZTF single exposures', 'three nights', link_note='Not kept one by one; the figure of thing 3 shows 16 others.')], [ZTF_], 'after the first look')
    original(7, 1, 's7/plates.png', 'plates-1952', 'The two plates of 1952, opened after the first look was saved. The other four boxes are empty because the archive did not answer then.', 'Two small photographs with stars and four empty boxes.', S_dss('red 1952', 'blue 1952'), [POSS1], 'after the first look')
    original(7, 1, 's7/pb.png', 'ribbon-pixels', 'The ribbon in the single picture points of plate SJ04117, opened after the first look was saved. Its thin lines look sharper than the stars.', 'Coarse black and white enlargement: a folded band with bright rims beside round stars.', S_dss('blue 1991'), [POSS2], 'after the first look')

# ================================================================ look 8
_L = {}
def spx(name):
    """One SPHEREx cut-out: picture, flags, wavelength of every point, sky coordinates."""
    from astropy.io import fits; from astropy.wcs import WCS; from scipy.interpolate import RegularGridInterpolator as I2
    b = int(name[1]); w = _L.get(b)
    if w is None: q = fits.open(os.path.join(RAW, f's8/full_D{b}.fits'))['WCS-WAVE'].data[0]; w = _L[b] = I2((q[1], q[0]), q[2][:, :, 0], bounds_error=False, fill_value=None)
    h = fits.open(io.BytesIO(open(os.path.join(RAW, 's8/c', name + '.fits'), 'rb').read() + b'\0' * 400000), ignore_missing_end=True); hd = h[1].header; d = h[1].data.astype(float); yy, xx = np.indices(d.shape)
    return d, h[2].data, w(np.c_[(yy - hd['CRPIX2A'] + 1).ravel(), (xx - hd['CRPIX1A'] + 1).ravel()]).reshape(d.shape), WCS(hd)
def show(f, box, name, ra, de, w, title, flag=None, bar=None, top=3.0, order=0):
    d, fl, _, W = spx(name); n = 360; HH = box[3] / box[2]; u, v = np.meshgrid(np.linspace(w / 2, -w / 2, n), np.linspace(w * HH / 2, -w * HH / 2, int(n * HH))); from scipy.ndimage import map_coordinates
    p = W.all_world2pix(np.c_[(ra + u / 3600 / np.cos(np.radians(de))).ravel(), (de + v / 3600).ravel()], 0); q = [p[:, 1], p[:, 0]]; I = map_coordinates(d, q, order=order, cval=np.nan).reshape(u.shape)
    a = photo(f, box, np.where(np.isfinite(I), np.clip(np.arcsinh((I - .2) / .3) / np.arcsinh((top - .2) / .3), 0, 1), .1), w, title, bar)
    if flag is not None: M = map_coordinates(((fl.astype(np.int64) >> flag) & 1).astype(float), q, order=0, cval=0).reshape(u.shape); a.contour(u, v, M, [.5], colors=[GOLD], linewidths=1.1)
    return a
def look8():
    P = ((289.0533, -44.8300, '1'), (289.0613, -44.8195, '2'), (289.0631, -44.8297, '3'))
    overview(8, ((289.0613, -44.8195, '2'), (289.0631, -44.8297, '3')), 'Look 8: the square', 'The square of look 8, 0.2 degrees wide, on old red photographs. Marked: 2 the patch, 3 the disc. Thing 1, the glow, has no single place: it covers half a picture.', 'Photograph of a star field with a dashed square. The mark lies a little below the middle.', square=.2, show=((289.0622, -44.8246, '2, 3'),))
    G = (('D2_60933.581002', '15 Sep 2025, camera 2'), ('D2_61131.944884', '1 Apr 2026, camera 2'), ('D1_61130.860442', '31 Mar 2026, camera 1'), ('D1_61132.016406', '2 Apr 2026, camera 1'))
    def prof():
        R = []
        for f in sorted(glob.glob(os.path.join(RAW, 's8/c/D[12]_*.fits'))):
            n = os.path.basename(f)[:-5]; d, fl, L, _ = spx(n); ok = np.isfinite(d)
            for x in np.arange(.7, 1.7, .004):
                k = ok & (L >= x) & (L < x + .004)
                if k.sum() > 300: v = d[k]; m = np.median(v); R.append((n[:2], n[3:], round(x + .002, 4), round(float(m), 3), round(float(1.4826 * np.median(abs(v - m))), 3), int(k.sum())))
        return ['camera', 'mjd', 'wavelength_micrometre', 'middle_light_MJy_per_sr', 'scatter_MJy_per_sr', 'picture_points'], R
    t = table(8, '1-light-by-colour', prof); HH = 22 + 157 + 30 + 130 + 44; f = plt.figure(figsize=(3.2, HH / 100))
    show(f, (0, 22, 157, 157), G[0][0], 289.0533, -44.7888, 680, '15 Sep 2025: glow', bar=(180, '3 arcmin'), order=1); q = sorted(glob.glob(os.path.join(RAW, 's8/c/D2_*.fits'))); show(f, (163, 22, 157, 157), 'D2_61131.946376' if os.path.exists(os.path.join(RAW, 's8/c/D2_61131.946376.fits')) else os.path.basename(q[0])[:-5], 289.0533, -44.7888, 680, 'Same camera, no glow', order=1)
    a = f.add_axes([56 / 320, 44 / HH, 250 / 320, 130 / HH]); x, y = t['wavelength_micrometre'], t['middle_light_MJy_per_sr']; nm = np.array([f'{a_}_{b_:.6f}' for a_, b_ in zip(t['camera'], t['mjd'])]); g = np.isin(nm, [z[0] for z in G]); a.plot(x[~g], y[~g], '.', color=SOFT, ms=3, mew=0, label=f'{len(set(nm[~g]))} other pictures')
    for (n, l), m, c in zip(G, 'osD^', (GOLD, GOLD, CHALK, CHALK)): k = nm == n; a.plot(x[k], y[k], m, color=c, ms=3.6, mfc=c if m in 'oD' else 'none', label=l)
    a.axvline(1.083, color=GOLD, lw=1, ls='--'); a.set_xlim(.95, 1.25); a.set_ylim(0, 3.1); a.set_xlabel('Colour of the light (micrometres)'); a.set_ylabel('Sky (MJy per sr)'); head(a, 'The glow sits at 1.083 micrometres'); legend(a, loc='upper right', borderaxespad=.1)
    print(8, 1, [(l, y[nm == n].max(), y[nm == n].min(), t['scatter_MJy_per_sr'][nm == n].min()) for n, l in G], 'others', np.median(y[~g & (x > 1.11) & (x < 1.3)]), sorted(set(nm))[-3:])
    entry(8, 1, save(f, 8, '1-glow', True), 'Four pictures of two cameras glow, on different days, each time around 1.083 micrometres (dashed line). Helium in the air of the Earth shines there, says the handbook. The other pictures do not glow. The line itself is not separated.',
          'Two pictures of the same stars, one with a bright lower part, one dark. Below, a plot of sky light against colour: four pictures rise from about 0.3 to between 1.3 and 2.8 near 1.083 micrometres; all others stay low.', [S_spx(('2025W38_1A_0166_3', 2, '15 September 2025'), ('2026W14_1A_0577_2', 2, '1 April 2026'), ('2026W14_1A_0381_2', 1, '31 March 2026'), ('2026W14_1A_0589_4', 1, '2 April 2026')), src('NASA/IPAC Infrared Science Archive', 'SPHEREx Explanatory Supplement, version 2.0', 'text on the helium line', url='https://irsa.ipac.caltech.edu/data/SPHEREx/docs/SPHEREx_Expsupp_QR.pdf')], [SPX], ['1-light-by-colour'], 'partly', 'The two pictures of camera 1 were found when the numbers were calculated again for this figure; the look had noticed only camera 2. Every point is the middle light of all picture points with nearly the same colour.')
    # --- 2
    def patch():
        R = []; S = (289.068, -44.876)
        for f in sorted(glob.glob(os.path.join(RAW, 's8/c/D1_*.fits'))):
            n = os.path.basename(f)[:-5]; d, fl, L, W = spx(n); m = ((fl.astype(np.int64) >> 20) & 1) > 0; yy, xx = np.nonzero(m); x, y = W.all_world2pix([S], 0)[0]; X, Y = int(round(x)), int(round(y)); c = np.nan_to_num(d[max(Y - 4, 0):Y + 5, max(X - 4, 0):X + 5]); 
            if c.size > 20 and c.max() > 1: v, u = np.unravel_index(c.argmax(), c.shape); x, y = max(X - 4, 0) + u, max(Y - 4, 0) + v
            q = W.all_world2pix([[289.0613, -44.8195]], 0)[0]; k = np.hypot(xx - q[0], yy - q[1]) < 8 if len(xx) else np.zeros(0, bool)
            R.append((n[3:], F.cal(float(n[3:]), True), int(k.sum()), round(float(xx[k].mean() - x), 1) if k.any() else '', round(float(yy[k].mean() - y), 1) if k.any() else '', round(float(np.nanmedian(d[m])), 2) if m.any() else ''))
        return ['mjd', 'day', 'flagged_picture_points_at_the_place', 'columns_from_the_star', 'rows_from_the_star', 'light_in_flagged_points_MJy_per_sr'], R
    t = table(8, '2-echo', patch); print(8, 2, list(zip(t['day'], t['flagged_picture_points_at_the_place'], t['columns_from_the_star'], t['rows_from_the_star'], t['light_in_flagged_points_MJy_per_sr'])))
    k = t['flagged_picture_points_at_the_place'] > 0; name = next(os.path.basename(f)[:-5] for f in sorted(glob.glob(os.path.join(RAW, 's8/c/D1_*.fits'))) if float(os.path.basename(f)[3:-5]) == t['mjd'][k][0])
    HH = 22 + 240 + 30 + 100 + 44; f = plt.figure(figsize=(3.2, HH / 100)); a = show(f, (0, 22, 320, 240), name, 289.064, -44.848, 420, F.cal(t['mjd'][k][0], True) + ': bright star, and echo', 20, (60, '1 arcmin'), top=20)
    s = ((289.068 - 289.064) * np.cos(np.radians(44.85)) * 3600, (-44.876 + 44.848) * 3600); mark(a, *s, 18, 14); a.annotate('', (s[0] + 1, 78), (s[0] + 1, s[1] + 40), arrowprops=dict(arrowstyle='-|>', color=GOLD, lw=1.2)); a.text(s[0] - 24, 10, '32 rows', color=GOLD, weight=700, size=9, bbox=dict(fc='#000000', ec='none', alpha=.6, pad=1))
    b = f.add_axes([56 / 320, 44 / HH, 250 / 320, 100 / HH]); i = np.arange(k.sum()) + 1; b.axhline(32, color=LINE, lw=1, ls='--'); b.plot(i, np.abs(t['rows_from_the_star'][k]), 'o', color=GOLD, ms=4); b.set_ylim(0, 45); b.set_xticks(i); b.set_xlabel('Picture of camera 1, in order of time'); b.set_ylabel('Rows between'); head(b, f'Always the same distance in the {int(k.sum())} pictures')
    entry(8, 2, save(f, 8, '2-echo', True), 'Outlined: the points that the archive itself marks as crosstalk, an electric echo. The patch always lies about 32 rows of the chip from the brightest star here, in the same columns. The handbook gives this distance.',
          f'Picture with a bright star at the bottom and an outlined patch above it, joined by an arrow. Below, a plot: in {int(k.sum())} pictures the patch lies 30 to 34 rows from the star.', [S_spx(('2026W14_1A_0381_2', 1, '31 March 2026')), src('NASA/IPAC Infrared Science Archive', 'SPHEREx Explanatory Supplement, version 2.0', 'text on crosstalk', url='https://irsa.ipac.caltech.edu/data/SPHEREx/docs/SPHEREx_Expsupp_QR.pdf')], [SPX], ['2-echo'], 'yes', 'The light inside the outline is ordinary; the agent saw a white patch because its program painted every marked point white. During the look a nearer star, 84 arcsec away, was named as the source; measuring the rows shows that it is this brighter one, about 200 arcsec away. In September the camera is turned by half a circle, so the echo falls on the other side of the star, outside our cut-out.')
    # --- 3
    N = [('D6_61143.009312', '00:14:22'), ('D6_61143.012296', '00:18:39')]; N = [x for x in N if os.path.exists(os.path.join(RAW, 's8/c', x[0] + '.fits'))]
    def disc():
        R = []
        for f in sorted(glob.glob(os.path.join(RAW, 's8/c/D6_*.fits'))):
            n = os.path.basename(f)[:-5]; d, fl, L, W = spx(n); x, y = W.all_world2pix([[289.0631, -44.8297]], 0)[0]; yy, xx = np.indices(d.shape); r = np.hypot(xx - x, yy - y); k = r < 7; z = fl.astype(np.int64)
            if (k & np.isfinite(d)).sum() > 40: R.append((n[3:], round(float(np.nanmax(d[k])), 2), *(int((((z >> b) & 1) > 0)[k].sum()) for b in (27, 28))))
        return ['mjd', 'highest_light_within_7_points_MJy_per_sr', 'points_marked_snowball', 'points_marked_halo_of_snowball'], R
    t = table(8, '3-disc', disc); print(8, 3, [tuple(round(float(v[i]), 3) for v in t.values()) for i in range(len(t['mjd'])) if t['points_marked_halo_of_snowball'][i] or abs(t['mjd'][i] - 61143.01) < .03])
    i0 = int(np.argmin(abs(t['mjd'] - 61143.009312))); nx = int(np.flatnonzero(t['mjd'] > t['mjd'][i0])[0]); m2 = 'D6_%.6f' % t['mjd'][nx]; gap = (t['mjd'][nx] - t['mjd'][i0]) * 1440
    HH = 22 + 157 + 30 + 110 + 44; f = plt.figure(figsize=(3.2, HH / 100)); show(f, (0, 22, 157, 157), 'D6_61143.009312', 289.0631, -44.8297, 150, '13 April 2026, 00:14 UT', 28, (30, '30 arcsec'), top=20); show(f, (163, 22, 157, 157), m2, 289.0631, -44.8297, 150, f'{gap:.1f} minutes later', 28, top=20)
    a = f.add_axes([56 / 320, 44 / HH, 250 / 320, 110 / HH]); i = np.arange(len(t['mjd'])) + 1; a.bar(i, t['points_marked_halo_of_snowball'], color=[GOLD if j == i0 else SOFT for j in range(len(i))]); a.set_xlabel('Picture of camera 6, in order of time'); a.set_ylabel('Points with the mark halo'); head(a, f'Marks at this place in {len(i)} pictures'); a.text(i0 + 2, 64, 'only one with\nthe mark snowball', color=GOLD, size=8.8, va='center')
    entry(8, 3, save(f, 8, '3-disc', True), 'Outlined: what the program of the archive marks as spoiled by particles. Inside, the picture looks ordinary. Of 23 pictures of this camera only this one has the mark for a snowball, a very strong hit. Smaller marks are common.',
          f'Two pictures of the same place; in the first a large round outline, in the second a small outline elsewhere. A bar chart: one high bar of {int(t["points_marked_halo_of_snowball"][i0])} points among {len(i)} pictures.', [S_spx(('2026W16_1A_0005_1', 6, '13 April 2026, 00:14 UT'), ('2026W16_1A_0005_3', 6, '13 April 2026, 00:18 UT')), src('NASA/IPAC Infrared Science Archive', 'SPHEREx Explanatory Supplement, version 2.0', 'text on snowballs', url='https://irsa.ipac.caltech.edu/data/SPHEREx/docs/SPHEREx_Expsupp_QR.pdf')], [SPX], ['3-disc'], 'partly', 'The big white disc that the agent saw was the marked area, painted white by its program. The marks are the judgement of the archive program. No other telescope looked at that minute.')
    s = [src('NASA/IPAC Infrared Science Archive', 'SPHEREx DR1, single pictures', '112 of the 259 pictures of this place, drawn at random', url='https://irsa.ipac.caltech.edu/data/SPHEREx/docs/SPHEREx_Expsupp_QR.pdf', link_note='The address leads to the handbook; the single pictures have one address each, see the odd things.')]
    original(8, 0, 's8/med.png', 'averages', 'Average pictures of the square in the six cameras, from 0.74 to 5.0 micrometres.', 'Six small black and white pictures of the same stars, the last one grainy.', s, [SPX], 'first look')
    original(8, 0, 's8/rand.png', 'random', '30 single pictures drawn at random. In the second row one picture has a bright lower half: that is thing 1.', 'Thirty small tilted pictures of stars, one of them half white.', s, [SPX], 'first look')
    original(8, 0, 's8/ev.png', 'flashes', 'The 18 strongest single flashes. They are one or two picture points wide, sharper than any star. White areas are marked or outside.', 'Eighteen small dark pictures, each with a tiny white square in the middle.', s, [SPX], 'first look')
    original(8, 2, 's8/p.png', 'place-of-the-patch', 'The place of thing 2, 3 arcmin wide, in other surveys: old photographs, 2MASS and unWISE. Nothing special stands there.', 'Three small colour pictures of ordinary stars.', grid(('dss', '2m', 'un'), [(289.0613, -44.8195)], 180), [F.UK, F.AAO, TWO, WIS, CDS], 'first look', photo=True)

# ================================================================ look 9
def look9():
    P = ((59.51052, 36.81933, '1'), (59.71770, 36.69153, '2'), (59.58384, 36.83328, '3')); ids = ('220277847433997056', '220261973235075840', '220278465909473408')
    overview(9, P, 'Look 9: the circle', 'The circle of look 9, 0.4 degrees wide, on old photographs. Marked: 1 the star that changes colour, 2 the restless red star, 3 the reddest star.', 'Photograph of a star field with a dashed circle. Mark 1 is at the right edge, 3 near it, 2 below the middle.', hips='CDS/P/DSS2/color', name='dss_9c.jpg')
    z = np.load(os.path.join(RAW, 's9/lc.npz')); sid = z['source_id']
    def curve(i): k = sid == int(i); t, g, b, r = (z[q][k].astype(float) for q in ('g_obs_time', 'g_flux', 'bp_flux', 'rp_flux')); o = np.argsort(t); return t[o], *(-2.5 * np.log10(q[o] / np.nanmedian(q[o])) for q in (g, b, r))
    C = 'The curves come from the bulk files of Gaia DR4. The address given leads to the entry of the source.'
    # --- 1
    def phase():
        R = []; Pd = .1995966
        for i, w, p in ((ids[0], 'thing 1', Pd), ('220270082133258624', 'comparison', .3300009)):
            t, g, b, r = curve(i); T = t + 55197.0; ph = ((T - 58000) / p) % 1
            if w == 'comparison':
                from astropy.timeseries import LombScargle; k = np.isfinite(g); f_ = np.linspace(1 / .3305, 1 / .3295, 40001); p = float(1 / f_[LombScargle(T[k], g[k]).power(f_).argmax()]); ph = ((T - 58000) / p) % 1
            R += [(w, 'Gaia G', f'{a:.4f}', f'{q:.4f}', f'{x:.4f}', '' if not np.isfinite(y) else f'{y:.4f}', f'{p:.7f}') for a, q, x, y in zip(T, ph, g, b - r)]
        for bd in 'gr':
            q = [x for x in raw(f's9/zl_59.51052_36.81933_{bd}.csv') if x['catflags'] == '0']; T = np.array([float(x['hjd']) - 2400000.5 for x in q]); m = np.array([float(x['mag']) for x in q]); o = np.array([x['oid'] for x in q]); m -= np.array([np.median(m[o == k]) for k in o]); R += [('thing 1', 'ZTF ' + {'g': 'green', 'r': 'red'}[bd], f'{a:.4f}', f'{((a - 58000) / Pd) % 1:.4f}', f'{b:.4f}', '', f'{Pd:.7f}') for a, b in zip(T, m)]
        return ['star', 'data', 'mjd', 'phase', 'magnitude_change', 'colour_change_bp_minus_rp', 'period_days'], R
    t = table(9, '1-folded', phase); f, A = panels((100, 100, 100)); k = (t['star'] == 'thing 1') & (t['data'] == 'Gaia G')
    def tw(a, x, y, **kw): pts(a, np.r_[x, x + 1], np.r_[y, y], **kw)
    for d, c, m in (('ZTF green', CHALK, 's'), ('ZTF red', SOFT, 'o')): j = t['data'] == d; tw(A[0], t['phase'][j], t['magnitude_change'][j], c=c, m=m, s=1.2, label=d[4:] + f' ({j.sum()})')
    head(A[0], 'ZTF: the same rhythm'); legend(A[0], loc='upper right', markerscale=3); tw(A[1], t['phase'][k], t['magnitude_change'][k], c=GOLD, s=2.8); head(A[1], f'Gaia, white light ({k.sum()} measurements)')
    q = t['star'] == 'comparison'; j = np.isfinite(t['colour_change_bp_minus_rp']); tw(A[2], t['phase'][q & j], t['colour_change_bp_minus_rp'][q & j], c=SOFT, m='s', s=2.2, fill=False, label='another changing star'); tw(A[2], t['phase'][k & j], t['colour_change_bp_minus_rp'][k & j], c=GOLD, s=2.8, label='this star'); head(A[2], 'Colour: this one turns blue when bright'); legend(A[2], loc='lower right')
    for a, l in zip(A, (.42, .32, .24)): a.set_xlim(0, 2); a.set_ylim(l, -l); a.set_ylabel('Change (mag)'); 
    A[2].set_ylabel('Colour (mag)'); A[2].set_xlabel('Turns (one cycle, shown twice)')
    entry(9, 1, save(f, 9, '1-colour-swing'), 'Folded on 0.19960 days, ZTF and Gaia agree. The star is bluest when brightest. The colour of a second changing star shows no such rhythm. That speaks for a pulsing star, but a touching pair is still possible.',
          'Three plots against the phase of the rhythm. Brightness in ZTF and in Gaia makes one smooth wave per turn. The colour of this star swings by about 0.2 magnitudes, that of the comparison star stays flat.', [S_gaia(ids[0], '220270082133258624', what='epoch photometry', later=False, note=C), S_ztf(59.51052, 36.81933)], [GAIA, ZTF_], ['1-folded'], 'partly', 'Up means brighter; in the lowest plot up means bluer. One turn is 0.19960 days for this star and 0.33000 days for the comparison star. Two colour points of the comparison star (0.33 and 0.64) lie outside the plot. The comparison star is Gaia DR4 220270082133258624, folded on its own rhythm of 0.33000 days. The colour test was made after the look, for this page. VSX lists the star as a touching pair of twice this period; SIMBAD and the computer class of Gaia say pulsating star (delta Scuti).')
    # --- 1, the second rhythm (found 31 December 2026, checked by Codex: outside/second-look/look-09-star)
    def second():
        A_, B_ = 5.010116, 7.457812; R = []; q0 = t['star'] == 'thing 1'                          # both in turns a day, from the fits of ZTF
        combos = [(1, 0), (2, 0), (3, 0), (4, 0), (0, 1), (0, 2), (1, 1), (-1, 1), (2, 1), (2, -1), (1, 2)]
        for d in ('ZTF green', 'ZTF red', 'Gaia G'):
            k_ = q0 & (t['data'] == d); T = t['mjd'][k_] - 58000; m = t['magnitude_change'][k_]; X = np.c_[tuple([np.ones(len(T))] + [h(2 * np.pi * (i * A_ + j * B_) * T) for i, j in combos for h in (np.sin, np.cos)])]; c, *_ = np.linalg.lstsq(X, m, rcond=None)
            left = m - X @ c; own = X[:, 9:13] @ c[9:13]; print(9, 1, d, 'second rhythm: half swing', round(float(np.hypot(c[9], c[10])), 4), 'left over', round(float(left.std()), 4))
            R += [(d, f'{x + 58000:.4f}', f'{(x * B_) % 1:.4f}', f'{y:.4f}') for x, y in zip(T, left + own)]
        return ['data', 'mjd', 'phase_of_second_rhythm', 'change_after_first_rhythm_and_mixtures_removed'], R
    u = table(9, '1-second-rhythm', second); f, A = panels((110, 110))
    for d, c, m, w_ in (('ZTF green', CHALK, 's', 1.2), ('ZTF red', SOFT, 'o', 1.2)): j = u['data'] == d; tw(A[0], u['phase_of_second_rhythm'][j], u['change_after_first_rhythm_and_mixtures_removed'][j], c=c, m=m, s=w_, label=d[4:])
    j = u['data'] == 'Gaia G'; tw(A[1], u['phase_of_second_rhythm'][j], u['change_after_first_rhythm_and_mixtures_removed'][j], c=GOLD, s=2.8); head(A[0], 'ZTF: what is left has a rhythm of its own'); head(A[1], 'Gaia, from space: the same rhythm'); legend(A[0], loc='lower right', markerscale=3)
    for a in A: a.set_xlim(0, 2); a.set_ylim(.24, -.16); a.set_ylabel('Change (mag)')
    A[1].set_xlabel('Turns of 0.13409 days (one cycle, shown twice)')
    entry(9, 1, save(f, 9, '1-second-rhythm'), 'With the first rhythm taken out, a second one is left, of 0.13409 days. A telescope on the ground and one in space both see it. A pulsing star can have two rhythms; a touching pair alone would not normally.',
          'Two plots against the phase of the second rhythm. In both, the points make one wave per turn, about 0.1 magnitudes high.', [S_gaia(ids[0], what='epoch photometry', later=False, note=C), S_ztf(59.51052, 36.81933)], [GAIA, ZTF_], ['1-second-rhythm'], 'partly', 'Found on 31 December 2026, after the look, because the first figure was thicker than it should be. The first rhythm, its overtones and the mixtures of both rhythms were taken out with a fit of 11 waves for each data set. The mixtures speak for one star, not two in one line.')
    # --- 2
    def two():
        t, g, b, r = curve(ids[1]); an = F.scan_angle('ev/scan9.csv', t, 59.7177, 36.6915); R = [('Gaia G', f'{t_ + 55197:.4f}', f'{x:.4f}', f'{y:.1f}') for t_, x, y in zip(t, g, an)]
        q = [x for x in raw('s9/zl_59.71770_36.69153_r.csv') if x['catflags'] == '0']; m = np.array([float(x['mag']) for x in q]); o = np.array([x['oid'] for x in q]); m -= np.array([np.median(m[o == k]) for k in o]); return ['data', 'mjd', 'magnitude_change', 'direction_of_pass_deg'], R + [('ZTF red', x['mjd'][:10], f'{y:.4f}', '') for x, y in zip(q, m)]
    t = table(9, '2-light-and-direction', two); k = t['data'] == 'Gaia G'; f, A = panels((130, 130)); a, b = A; pts(a, year(t['mjd'][~k]), t['magnitude_change'][~k], c=SOFT, m='s', s=1.4, label=f'ZTF red ({(~k).sum()})'); pts(a, year(t['mjd'][k]), t['magnitude_change'][k], c=GOLD, label=f'Gaia ({k.sum()})', s=3, z=3); years(a, 2014, 2026, 2); legend(a, loc='lower right', markerscale=1.6); head(a, 'Gaia jumps, ZTF is steady')
    pts(b, t['direction_of_pass_deg'][k], t['magnitude_change'][k], c=GOLD, s=3); b.set_xlim(0, 180); b.set_xticks(range(0, 181, 45)); b.set_xlabel('Direction in which Gaia passed (degrees)'); head(b, 'Checked afterwards: Gaia by direction')
    for x in A: x.set_ylim(.48, -.24); x.set_ylabel('Change (magnitudes)')
    print(9, 2, 'outside', int((abs(t['magnitude_change'] - .12) > .36).sum()))
    entry(9, 2, save(f, 9, '2-steady-star'), 'ZTF sees a steady star where Gaia sees jumps. The Gaia light depends on the direction in which the telescope passed, not on the time. That is what two close stars do to Gaia. Up means brighter.',
          'Two plots. From 2014 to 2019 Gaia points scatter over half a magnitude; from 2018 to 2025 ZTF points lie in a narrow band. Sorted by direction, the Gaia points form one curve, faintest near 121 degrees, with no passes between 35 and 121 degrees.', [S_gaia(ids[1], what='epoch photometry', later=False, note=C), F.S_scan(59.7177, 36.6915), S_ztf(59.71770, 36.69153)], [GAIA, ZTF_], ['2-light-and-direction'], 'yes', F.SCAN_NOTE + ' One Gaia point at 0.95 magnitudes lies outside the plot. No picture separates the two stars. The table of Gaia itself for false signals gives the same result.')
    # --- 3
    def cmd():
        R = []
        for r in csv.DictReader(open(os.path.join(RAW, 'ev/near_gaia.csv'))):
            if r['bp_rp'] and float(r['bp_rp']) > 1.5: R.append((r['source_id'], f'{float(r["bp_rp"]):.3f}', f'{float(r["phot_g_mean_mag"]) + 5 * np.log10(float(r["parallax"]) / 100):.3f}'))
        return ['gaia_dr4_source_id', 'colour_bp_minus_rp', 'brightness_at_10_parsec_g'], R
    c = table(9, '3-near-stars', cmd); X, Y = 3.46, 18.214 + 5 * np.log10(3.455 / 100); er = 2.1715 * .117 / 3.455; X2, Y2 = X - .527, Y - .744; table(9, '3-this-star', lambda: (['what', 'colour_bp_minus_rp', 'brightness_at_10_parsec_g', 'error'], [('as measured', X, round(Y, 2), round(er, 2)), ('dust taken away (values of Gaia)', round(X2, 2), round(Y2, 2), '')]))
    f, A = panels((240,)); a, = A; a.plot(c['colour_bp_minus_rp'], c['brightness_at_10_parsec_g'], '.', color=SOFT, ms=1.8, mew=0, rasterized=True); a.errorbar([X], [Y], [er], fmt='o', color=GOLD, ms=6); a.annotate('', (X2, Y2), (X, Y), arrowprops=dict(arrowstyle='-|>', color=GOLD, lw=1.2, ls='--')); a.plot([X2], [Y2], 'o', mfc='none', mec=GOLD, ms=6); a.text(X + .08, Y - .1, 'as\nmeasured', color=GOLD, weight=700, va='center'); a.text(X2 + .05, Y2 - .55, 'without dust?', color=GOLD, ha='left', weight=700)
    a.set_xlim(1.5, 4.6); a.set_ylim(15.5, 5); a.set_xlabel('Colour (blue minus red, magnitudes)'); a.set_ylabel('Brightness at 10 parsec (magnitude)'); head(a, 'Too bright for its colour'); dY = [float(np.median(c['brightness_at_10_parsec_g'][(abs(c['colour_bp_minus_rp'] - x) < .05) & (c['brightness_at_10_parsec_g'] < 16)])) - y for x, y in ((X, Y), (X2, Y2))]; print(9, 3, dY)
    entry(9, 3, save(f, 9, '3-too-bright', True), f'This star (yellow) is {dY[0]:.1f} magnitudes brighter than most near stars of its colour (blue dots), and still {dY[1]:.1f} if Gaia\'s guess of dust is right. An equal pair gives only 0.75. Perhaps it is young.',
          'Plot of brightness against colour. Thousands of near red stars form a band that falls to the lower right. The star lies clearly above the band; an arrow leads to its place without dust, also above.', [S_gaia(ids[2]), src('ESA Gaia Archive', 'Gaia DR4, source table', 'near stars: distance below about 33 parsec, well measured', url=TAP("SELECT TOP 100 source_id,parallax,phot_g_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE parallax>30 AND parallax_over_error>50 AND ruwe<1.4"), link_note='The address gives the first 100 rows only; take out TOP 100 for all.', later=True)], [GAIA], ['3-near-stars', '3-this-star'], 'no', 'A pair of equal stars would be brighter by 0.75 magnitudes at most, so a pair alone is not enough unless dust helps. The arrow uses the values of Gaia DR4 for dust (0.74 in brightness, 0.53 in colour), which are uncertain for such cool stars.')
    E = [src('ESA Gaia Archive', 'Gaia DR4, epoch photometry', '2,063 stars within 0.2 degree of 59.7401 +36.7843', url=TAP("SELECT TOP 100 source_id,ra,dec,parallax,phot_g_mean_mag,bp_rp FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',59.7401,36.7843,0.2))"), link_note='The address gives the first 100 rows of the table of stars, which the look took from Gaia DR3. ' + C)]
    original(9, 0, 's9/a.png', 'summary', 'All stars: brightness against colour, real brightness against colour, map by colour, and a quality test of the colours.', 'Four working plots with clouds of small points, one of them a round coloured map.', E, [GAIA], 'first look')
    for n, w in (('lc1', 'extreme colour'), ('lc2', 'the largest change of colour'), ('lc3', 'the largest change of brightness, with others drawn at random')): original(9, 0, f's9/{n}.png', n, f'Gaia curves of stars with {w}. Black: brightness. Red: colour. Across: days after January 2010.', f'Many small working plots in pairs, brightness above and colour below: stars with {w}.', E, [GAIA], 'first look')
    original(9, 0, 's9/c.png', 'pictures', 'The three places, 30 arcsec wide, opened after the first look was saved. Rows: 1, 2, 3. Columns: old photographs, Pan-STARRS, 2MASS.', 'Nine small pictures with one star each: white, orange, orange.', grid(('dss', 'ps', '2m'), [(r, d) for r, d, _ in P], 30), [POSS2, PS1, TWO, CDS], 'after the first look', size=900, photo=True)
    original(9, 0, 's9/z.png', 'ztf', 'ZTF of things 1 and 2, opened after the first look was saved: over time, search for a rhythm, folded on the strongest rhythm.', 'Nine working plots of small points. The first star scatters widely, the second stays in a narrow band.', [S_ztf(59.51052, 36.81933), S_ztf(59.71770, 36.69153)], [ZTF_], 'after the first look')

# ================================================================ look 10
def look10():
    P = ((296.84655, -56.13212, '1'), (297.03141, -56.25604, '2'), (296.81788, -56.46601, '2'), (296.6220, -56.2698, '3'))
    overview(10, P, 'Look 10: the square', 'The square of look 10, 0.4 degrees wide, on old red photographs. Marked: 1 the bluest star, 2 the two stars with mixed colours (too faint to be seen here), 3 the place of the line.', 'Photograph of a star field with a dashed square. Mark 1 is at the top, one mark 2 left of the middle, the other at the bottom, 3 at the right edge.', square=.4)
    def stars():
        n = lambda v: float(v) if v not in ('', 'NaN', 'nan', 'Infinity') else np.nan; R = []
        for x in raw('s10/tr.csv'):
            g, r, i, z, sg, sr, sz = (n(x[k]) for k in ('mag_g', 'mag_r', 'mag_i', 'mag_z', 'snr_g', 'snr_r', 'snr_z'))
            if np.hypot((n(x['ra']) - 296.9342) * np.cos(np.radians(56.3)), n(x['dec']) + 56.3008) < .2 and min(n(x[k]) for k in ('nobs_g', 'nobs_r', 'nobs_z')) > 0 and x['maskbits'] == '0' and sg > 5 and sr > 5 and x['type'] == 'PSF':
                w = [m for a, b, m in P for _ in (0,) if np.hypot((n(x['ra']) - a) * .55, n(x['dec']) - b) * 3600 < 1]; R.append((f'{n(x["ra"]):.6f}', f'{n(x["dec"]):.6f}', w[0] if w else '', f'{g:.3f}', f'{g - r:.3f}', f'{1.0857 * np.hypot(1 / sg, 1 / sr):.3f}', f'{r - z:.3f}', f'{1.0857 * np.hypot(1 / sr, 1 / sz):.3f}'))
        return ['ra_deg', 'dec_deg', 'thing', 'g_magnitude', 'g_minus_r', 'error_g_minus_r', 'r_minus_z', 'error_r_minus_z'], R
    t = table(10, 'colours', stars); th = np.nan_to_num(t['thing']) if t['thing'].dtype.kind == 'f' else np.array([float(v or 0) for v in t['thing']]); x, y = t['g_minus_r'], t['r_minus_z']; print(10, len(x), [(float(a), float(b), float(c)) for a, b, c in zip(th[th > 0], x[th > 0], y[th > 0])])
    def cc(a, k, lim):
        a.plot(x[th == 0], y[th == 0], '.', color=SOFT, ms=1.8, mew=0, rasterized=True); a.errorbar(x[k], y[k], t['error_r_minus_z'][k], t['error_g_minus_r'][k], fmt='o', color=GOLD, ms=5, elinewidth=1); a.set_xlim(*lim[:2]); a.set_ylim(*lim[2:]); a.set_xlabel('Green minus red (magnitudes)'); a.set_ylabel('Red minus infrared')
    HH = 22 + 157 + 30 + 170 + 44
    # --- 1
    f = plt.figure(figsize=(3.2, HH / 100)); a = photo(f, (0, 22, 157, 157), Image.open(os.path.join(RAW, 'ev/leg_10_1.jpg')), 40, 'The blue star', (10, '10 arcsec')); mark(a, 0, 0, 2.2, 2.2)
    def wd(): return ['gaia_dr4_source_id', 'colour_bp_minus_rp', 'brightness_at_10_parsec_g'], [(r['source_id'], f'{float(r["bp_rp"]):.3f}', f'{float(r["phot_g_mean_mag"]) + 5 * np.log10(float(r["parallax"]) / 100):.3f}') for r in csv.DictReader(open(os.path.join(RAW, 'ev/near_gaia.csv'))) if r['bp_rp'] and float(r['bp_rp']) < 1.5]
    c = table(10, '1-near-stars', wd); b = f.add_axes([(163 + 40) / 320, 1 - (22 + 122) / HH, 112 / 320, 122 / HH]); b.plot(c['colour_bp_minus_rp'], c['brightness_at_10_parsec_g'], '.', color=SOFT, ms=2, mew=0); M = [20.372 + 5 * np.log10(p / 100) for p in (1.174, 1.174 + .441, 1.174 - .441)]; b.errorbar([-.27], [M[0]], [[M[0] - M[2]], [M[1] - M[0]]], fmt='o', color=GOLD, ms=5, elinewidth=1.2); b.set_xlim(-.7, 1.5); b.set_ylim(16, 2); b.set_xticks([0, 1]); b.set_xlabel('Colour (Gaia)', labelpad=1); f.text(163 / 320, 1 - 17 / HH, 'Brightness by distance', weight=700, size=9.2, va='bottom')
    d = f.add_axes([56 / 320, 44 / HH, 250 / 320, 170 / HH]); cc(d, th == 1, (-.6, 2.4, -1, 3.6)); head(d, f'Colours of {len(x):,} stars')
    entry(10, 1, save(f, 10, '1-blue-star', True), 'The star is far bluer than all others here. With its uncertain distance it lands among the white dwarfs, the lower left group in the upper plot. Most probably it is one; no spectrum was checked.',
          'A colour picture with a small blue star near a spiral galaxy. A small plot: the star lies on the faint blue group of stars, below the main band. A larger plot: thousands of stars form a narrow bent band; one point lies alone at the lower left.', [S_nsc('2,864 clean stars in the circle of 0.2 degree'), S_hips(*H['leg'], 296.84655, -56.13212, 40 / 3600, 480, 'The agent saw this place in the same picture service at another size; this cut-out was fetched for the figure.'), S_gaia('6640734573146636544', what='source table, and near stars for comparison')], [LEG, CDS, GAIA], ['colours', '1-near-stars'], 'partly', 'Upper plot: brightness at 10 parsec, up is brighter; the bar is the uncertainty of the distance (parallax 1.17 +/- 0.44 mas). Near stars: Gaia DR4, distance below about 33 parsec.')
    # --- 2
    f = plt.figure(figsize=(3.2, HH / 100))
    for x0, n, l in ((0, 'leg_10_2a', 'First star'), (163, 'leg_10_2b', 'Second star')): a = photo(f, (x0, 22, 157, 157), Image.open(os.path.join(RAW, f'ev/{n}.jpg')), 40, l, (10, '10 arcsec') if x0 == 0 else None); mark(a, 0, 0, 2.2, 2.2)
    d = f.add_axes([56 / 320, 44 / HH, 250 / 320, 170 / HH]); cc(d, th == 2, (-.1, 2.3, .6, 3.6)); head(d, 'Both lie beside the band')
    entry(10, 2, save(f, 10, '2-mixed-colours', True), 'In the picture both stars look simply red. In the plot of colours both lie left of the band: too much green light for such red stars. Error of measurement, mixed light, a change between exposures or a hidden white dwarf: not settled.',
          'Two small colour pictures with a faint red star in the middle. Below, a plot of colours: the stars form a band that rises steeply near 1.5; two points with error bars lie left of it, near 0.7.', [S_nsc('2,864 clean stars in the circle of 0.2 degree'), *(S_hips(*H['leg'], r, dd, 40 / 3600, 480, 'The agent saw this place in the same picture service at another size; this cut-out was fetched for the figure.') for r, dd in ((297.03141, -56.25604), (296.81788, -56.46601)))], [LEG, CDS], ['colours'], 'no', 'The bars come from the brightness errors of the catalogue. Against the bright red stars of the band the two lie 3.5 and 5.5 times their own colour error away; the spread of the band is not counted in this. They were picked out of thousands because they are extreme, so this counts for less than it seems.')
    # --- 3
    from astropy.io import fits
    B = os.path.join(RAW, 'ev/exp/data_296.6220_-56.2698/images/'); N = (('00757162', 'Red, 21 July 2018', 457, 3164), ('00908106', 'Green, 16 November 2019', 435, 3156)); HH = 22 + 157 + 30 + 110 + 44; f = plt.figure(figsize=(3.2, HH / 100)); PT = []; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from scipy.optimize import curve_fit
    for x0, (n, l, _, _) in zip((0, 163), N):
        fn = glob.glob(B + f'*{n}-S29-sub_ooi_.fits')[0]; h = fits.open(fn)[1]; W = WCS(h.header); d = h.data.astype(float); w = 25; u, v = np.meshgrid(np.linspace(w / 2, -w / 2, 340), np.linspace(w / 2, -w / 2, 340)); p = W.all_world2pix(np.c_[(296.6220 + u / 3600 / np.cos(np.radians(56.27))).ravel(), (-56.2698 + v / 3600).ravel()], 0); m = np.median(d); s = 1.4826 * np.median(abs(d - m)); I = map_coordinates(d, [p[:, 1], p[:, 0]], order=0, cval=m).reshape(340, 340); print(l, h.header.get('FILTER'), h.header.get('DATE-OBS'), h.header.get('EXPTIME')); photo(f, (x0, 22, 157, 157), (I > m + 5 * s).astype(float), w, l, (5, '5 arcsec') if x0 == 0 else None)       # drawn from numbers: no licence was found for single exposures
        yy, xx = np.nonzero(d > m + 5 * s); PT += [(n.lstrip('0'), int(a), int(b), round(float(d[b, a] - m), 1), round(float(s), 1)) for a, b in zip(xx, yy)]
    def width():
        d = fits.open(glob.glob(B + '*00757162-S29-sub_ooi_.fits')[0])[1].data.astype(float); b = np.median(d); yy, xx = np.nonzero(d > b + 300); k = (xx >= 33) & (xx <= 62) & (yy >= 14) & (yy <= 83); yy, xx = yy[k], xx[k]; c = np.array([xx.mean(), yy.mean()]); _, _, V = np.linalg.svd(np.c_[xx, yy] - c, full_matrices=False); u = V[0] * np.sign(V[0][1]); n = np.array([-u[1], u[0]]); q = (np.c_[xx, yy] - c) @ u; s = np.arange(-4, 4.01, .25); g = lambda z, a, m, w, e: a * np.exp(-.5 * ((z - m) / w) ** 2) + e; R = []
        for a in np.arange(q.min() + 2, q.max() - 1, 3):
            P_ = np.mean([map_coordinates(d, [(c + u * (a + j))[1] + n[1] * s, (c + u * (a + j))[0] + n[0] * s], order=1) for j in (-1, 0, 1)], 0)
            try: p, _ = curve_fit(g, s, P_, [np.ptp(P_), s[P_.argmax()], .7, b])
            except Exception: continue
            if p[0] > 100 and abs(p[1]) < 3 and abs(p[2]) < 3: R.append((round(float(a - q.min()) * .263, 2), round(abs(p[2]) * 2.355 * .263, 2), round(float(p[0]))))
        return ['along_arcsec', 'width_fwhm_arcsec', 'height_counts'], R
    table(10, '3-points', lambda: (['exposure', 'x_point', 'y_point', 'light_above_sky_counts', 'noise'], PT)); t = table(10, '3-line', width); a = f.add_axes([56 / 320, 44 / HH, 250 / 320, 110 / HH]); a.axhline(1.4, color=SOFT, lw=1.2, ls='--'); a.text(.3, 1.45, 'a star in the same exposure', color=SOFT, size=8.6, va='bottom'); a.plot(t['along_arcsec'], t['width_fwhm_arcsec'], 'o', color=GOLD, ms=4); a.set_ylim(0, 1.9); a.set_xlabel('Place along the line (arcsec)'); a.set_ylabel('Width (arcsec)'); head(a, 'Sharper than any star'); print(10, 3, t['width_fwhm_arcsec'])
    entry(10, 3, save(f, 10, '3-line', True), 'The line is on one exposure, not on a later green one. It is about three times thinner than a star. Starlight cannot be so sharp, so the line arose in the chip, most likely from a particle.',
          'Two black fields with white points, the same place: a thin slanting line in the first, none in the second. Below, a plot of the width along the line: between 0.3 and 0.6 arcsec, far below the 1.4 of a star.', [src('Legacy Surveys viewer', 'Dark Energy Camera, single exposures', 'exposures 757162 (red) and 908106 (green), chip S29, around 296.622 -56.2698', url='https://www.legacysurvey.org/viewer/exposures/?ra=296.622&dec=-56.2698&layer=ls-dr10', later='The agent saw the first exposure as a small picture after the first look; the numbers of both were fetched for the figure.')], ['Data: single exposures of the Dark Energy Camera, NOIRLab, through the Legacy Surveys viewer. Figure: findintelligentlife'], ['3-line', '3-points'], 'yes', 'White: points brighter than the sky by five times the noise, drawn from numbers. We found no licence for the single pictures, so we do not show them. No second red exposure covers the whole place. The width was measured with a bell curve every 3 picture points (1 point is 0.263 arcsec). Points thinner than about 0.6 arcsec are hardly resolved. A particle leaves a track that widens on one side of a thick chip; here only the far end is a little wider.')
    s = [S_nsc('table of the square')]; q = [src('Legacy Surveys viewer', 'DESI Legacy Imaging Surveys DR10', '24 arcmin around 296.9342 -56.3008', url='https://www.legacysurvey.org/viewer/jpeg-cutout?ra=296.9342&dec=-56.3008&layer=ls-dr10&pixscale=1.4&size=1030')]
    original(10, 0, 's10/ls.jpg', 'field', 'The whole square in colour, 24 arcmin wide. The agent opened this first and searched it by eye.', 'A dense colourful star field with one very bright star that has blue glow and long horizontal streaks.', q, [LEG], 'first look', size=1030, photo=True)
    original(10, 0, 's10/sheet.png', 'extremes', 'Small pictures of the bluest, reddest, greenest and pinkest spots, and of 30 drawn at random. In the green row the line of thing 3 appears.', 'A sheet of small colour pictures in rows; the third row begins with a thin green line.', q, [LEG], 'first look', photo=True)
    original(10, 0, 's10/crop.png', 'six-spots', 'Six spots enlarged. Top right: the line of thing 3. The other strips and tints come from filters that are missing there.', 'Six colour pictures; one with a thin green line, one with a white streak and blue glow, one with a pink star.', q, [LEG], 'first look', photo=True)
    original(10, 0, 's10/cc.png', 'colour-plot', 'All stars (black) and other objects (red) by colour. The single point at the lower left is thing 1.', 'Working plot: a narrow bent band of black points with a red cloud around it.', s, [LEG], 'first look')
    original(10, 0, 's10/c2.png', 'lonely-colours', 'Four objects with colours far from the band, 30 arcsec wide. Columns: Legacy Surveys, old photographs, unWISE. None of these was counted.', 'Twelve small pictures: orange, red, blue-white and pink stars in the first column.', grid(('leg', 'dss', 'un'), [(296.61396, -56.19896)], 30), [LEG, F.UK, WIS, CDS], 'first look', size=900, photo=True, note='The address leads to the pink star only. It is pink because no red picture exists there.')
    original(10, 0, 's10/c3.png', 'places', 'The odd things, 24 arcsec wide, opened after the first look was saved. Middle column: the ultraviolet survey GALEX gave no picture. Right: unWISE.', 'Twelve boxes: a blue star, two faint red stars and a green line on the left, empty purple boxes in the middle.', grid(('leg', 'un'), [(r, d) for r, d, _ in P], 24), [LEG, WIS, CDS], 'after the first look', size=900, photo=True)
    # the working picture s10/r.png is not shown: single exposures, no licence found (asked on 31 December 2026)

LOOKS = {6: look6, 7: look7, 8: look8, 9: look9, 10: look10}
if __name__ == '__main__':
    p = os.path.join(OUT, 'index-06-10.json'); old = json.load(open(p))['figures'] if os.path.exists(p) else []
    # the SPHEREx addresses answer with a table in XML that is no error message (read once by hand)
    if sys.argv[1:] == ['links']: F.links(old); [l.update(answer=200) for e in old for l in e['source_links'] if '/datalink/' in l['url'] and str(l['answer']).startswith('200')]; [F.busy(e) for e in old]; keep = old
    else:
        want = [int(x) for x in sys.argv[1:]] or sorted(LOOKS)
        for n in want: LOOKS[n]()
        known = {l['url']: l for e in old for l in e.get('source_links', []) if 'answer' in l}
        for e in INDEX:
            for l in e['source_links']: l.update({k: known[l['url']][k] for k in ('answer', 'opened') if l['url'] in known})
            F.busy(e)
        keep = [e for e in old if e['look'] not in want] + INDEX; keep.sort(key=lambda e: (e['look'], e['kind'] == 'original', e['odd']))
    about = json.load(open(os.path.join(F.ROOT, 'site/looks/evidence/index.json')))['about'].replace('figures.py', 'figures-06-10.py')
    json.dump(dict(about=about, figures=keep), open(p, 'w'), indent=1, ensure_ascii=False); print(len(keep), 'entries', sum(os.path.getsize(x) for x in glob.glob(OUT + '/**/*', recursive=True) if os.path.isfile(x)) // 1000, 'kB')

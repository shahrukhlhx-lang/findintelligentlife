"""Draws the evidence figures for looks 26 to 30 and writes the numbers behind them.

    python trials/random/figures-26-30.py            all looks
    python trials/random/figures-26-30.py 29         only look 29
    python trials/random/figures-26-30.py links      opens every address and notes the answer

Same helpers and form as figures.py and figures-06-10.py to figures-16-20.py. Raw data: data/next-26-30 (unpacked from data/kept/look-26 to look-30; ev/ = fetched on 31 December 2026, every question in ev/asked.csv, programs in prog/).
VLASS pictures are not shown: on 31 December 2026 the pages of NRAO with its terms were offline. What VLASS measured is drawn from the numbers.
For the page font: PYTHONPATH with brotli.
"""
import csv, glob, importlib.util, json, os, re, sys, warnings
import numpy as np
from PIL import Image
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('f11', os.path.join(HERE, 'figures-11-15.py')); S11 = importlib.util.module_from_spec(_s); _s.loader.exec_module(S11)
F, S6 = S11.F, S11.S6; F.RAW = RAW = S6.RAW = S11.RAW = os.path.join(F.ROOT, 'data', 'next-26-30'); OUT = F.OUT = os.path.join(F.ROOT, 'site-next', 'looks', 'evidence'); INDEX = F.INDEX
for k in 'plt panels head pts legend table src original save entry mark HIPS TAP Q GOLD SOFT CHALK LINE BG'.split(): globals()[k] = getattr(F, k)
for k in 'PS1 LEG CDS GAIA POSS2 H S_hips photo overview'.split(): globals()[k] = getattr(S6, k)
NEW = '31 December 2026'
VLASS = 'Data: VLASS, NRAO, through the Canadian Astronomy Data Centre. Figure: findintelligentlife'
XMM = 'Data: XMM-Newton. Credit: ESA, Kajal Ghosh. Licence: CC BY-NC 3.0 IGO. Figure: findintelligentlife'
CXC = 'Data: Chandra, NASA/CXC/SAO. Figure: findintelligentlife'
DEC = 'Data: DECam exposures, NOIRLab Astro Data Archive. Figure: findintelligentlife'
DECN = 'Data: DECaPS DR2, Astro Data Lab. Figure: findintelligentlife'
TWO = '2MASS, IPAC/Caltech and University of Massachusetts'
_G = 'Gaia DR4 '
F.FIELD.update({26: (313.9901, 10.1302), 27: (123.8805, 48.6871), 28: (265.2357, -48.1063), 29: (313.9784, -37.3468), 30: (91.7855, -15.1970)})
B1, B2, B3, B4, B5 = '5948552249243427456', '5948269606056328704', '5948368081061985536', '5948454873788423296', '5948456007625972224'
W1, W2, R3 = '2993813378948040704', '2993824172203021312', '2993807194196618752'
PL = {(28, 1): (265.12949, -48.05766), (28, 2): (265.22359, -48.19010), (28, 3): (265.41683, -48.04885), (28, 4): (265.13046, -48.29121), (28, 5): (265.03441, -48.22774), (29, 1): (313.84707, -37.17730), (29, 2): (313.9654, -37.2176), (29, 3): (314.12060, -37.34540),
      (30, 1): (91.89297, -15.15153), (30, 2): (91.64834, -15.09120), (30, 3): (91.84414, -15.21099)}
F.OBJECT.update({(28, 1): _G + B1, (28, 2): _G + B2, (28, 3): _G + B3, (29, 1): 'No object: places without a picture', (29, 2): 'No object: a pattern in one picture of the camera DECam', (29, 3): 'No object: a patch in the added i picture', (30, 1): _G + W1, (30, 2): _G + W2, (30, 3): _G + R3})
def opened(path):
    t = [x['time_utc'] for x in csv.DictReader(open(os.path.join(HERE, 'kept/pictures-opened-26-30.csv'))) if x['file'].split('/data/random/')[-1] == path.split('/', 1)[1]]; return min(t) if t else None
F.opened = opened
def save(f, look, name, sky=False):
    """As in figures.py, but line drawings become lossless webp: in the svg form bold and normal letters of the page font share their names and get mixed."""
    if sky: return F.save(f, look, name, True)
    import io; d = os.path.join(OUT, f'look-{look:02d}'); os.makedirs(d, exist_ok=True); b = io.BytesIO(); f.savefig(b, format='png', dpi=300); i = Image.open(b).convert('RGB'); i.save(os.path.join(d, f'{name}.webp'), lossless=True, method=6); plt.close(f); return f'{name}.webp', i.width, i.height
def rd(p): return list(csv.DictReader(open(os.path.join(RAW, p))))
def im(p): return Image.open(os.path.join(RAW, p))
def fl(R, k): return np.array([float(r[k]) if r[k] not in ('', None) else np.nan for r in R])
def below(f, HH, y, h, left=56): return f.add_axes([left / 320, 1 - (y + h) / HH, (306 - left) / 320, h / HH])
def over(n, P, cap, alt, credit):
    overview(n, P, f'Look {n}: the circle', cap, alt); INDEX[-1]['sources'][0]['downloaded'] = NEW; INDEX[-1]['credit'] = credit + [CDS]
def S_gaia(*ids, what='source table'): return src('ESA Gaia Archive', 'Gaia DR4, ' + what, ', '.join(_G + i for i in ids), url=TAP(f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,ruwe,phot_g_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE source_id IN ({','.join(ids)})"), later='During the look the agent used Gaia DR3; the newer values were asked for on 31 December 2026.', day=NEW)
def S_near(): return src('ESA Gaia Archive', 'Gaia DR4, source table', '6,000 stars nearer than 100 parsec, for comparison', url=TAP('SELECT TOP 100 source_id,parallax,parallax_error,phot_g_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE parallax>10 AND parallax/parallax_error>20 AND ruwe<1.4 AND bp_rp IS NOT NULL AND random_index<60000000'), link_note='The address gives the first 100 rows; with TOP 6000 it gives all.', later=True, day=NEW)
def S_decn(): return src('NOIRLab Astro Data Lab', 'DECaPS DR2, object table', 'objects within 0.2 degree of 265.2357 -48.1063', url='https://datalab.noirlab.edu/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=' + Q("SELECT TOP 100 ra,dec,mean_mag_g,mean_mag_r,mean_mag_i,mean_mag_z,mean_mag_y FROM decaps_dr2.object WHERE 't'=Q3C_RADIAL_QUERY(ra,dec,265.2357,-48.1063,0.2)"), link_note='The address gives the first 100 rows of the table.')
def S_cut(o): return src('DESI Legacy Surveys viewer', 'DECaPS DR2 colour picture', '26 arcsec around {} {:+}'.format(*PL[o]), url='https://www.legacysurvey.org/viewer/cutout.jpg?ra={}&dec={}&layer=decaps2&pixscale=0.262&size=100'.format(*PL[o]))
def S_ls(what, ra, de): return src('DESI Legacy Surveys viewer', 'Legacy Surveys DR10', what, url=f'https://www.legacysurvey.org/viewer/cutout.fits?ra={ra}&dec={de}&layer=ls-dr10&pixscale=0.262&size=190')
def S_exp(what, ra, de, later=True): return src('DESI Legacy Surveys viewer', 'list of the single pictures used in DR10', what, url=f'https://www.legacysurvey.org/viewer/exposures/?ra={ra}&dec={de}&layer=ls-dr10', later=later)
CH = {'g658012': ('d347c00cff6b3f251e937c42c32ebd4e', 26, 'Picture 658012 (g), chip S2, 2 July 2017'), 'g448133': ('cbd5c7a934c312e2d887c82d95ecf6f9', 42, 'Picture 448133 (g), chip N12, 9 June 2015'), 'g448134': ('a5722e856a2296e98eed25de04d1c698', 47, 'Picture 448134 (g), chip N17, 9 June 2015'), 'i657948': ('c94914c93dbbabf0c79be3c9ad7028c8', 59, 'Picture 657948 (i), chip N28, 2 July 2017'), 'i659242': ('1217ed3412e8e3c08e3fe7ddd92333e5', 33, 'Picture 659242 (i), chip N2, 17 July 2017')}
def S_chip(*k): return [src('NOIRLab Astro Data Archive', 'DECam, single calibrated pictures', CH[x][2], url=f'https://astroarchive.noirlab.edu/api/retrieve/{CH[x][0]}/?hdus=0,{CH[x][1]}', later='Fetched only after the look, to find the cause.', day=NEW) for x in k]
def S_ps1(): return src('MAST at STScI', 'Pan-STARRS DR2, mean table', 'objects within 0.2 degree of 91.7855 -15.1970', url='https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra=91.7855&dec=-15.197&radius=0.2&nDetections.gte=8&rMeanPSFMag.gte=14&rMeanPSFMag.lte=20.5&pagesize=100&columns=[objID,raMean,decMean,gMeanPSFMag,rMeanPSFMag,iMeanPSFMag,zMeanPSFMag,yMeanPSFMag]', link_note='The address gives the first 100 rows of the table.')
def S_pp(o): return S_hips('Pan-STARRS DR1 colour', 'CDS/P/PanSTARRS/DR1/color-i-r-g', *PL[o], 30 / 3600, 300)
def absmag(g, p): return g + 5 * np.log10(p / 100)
G4 = {}
def gaia():
    if not G4: G4.update({r['source_id']: {k: float(r[k]) for k in ('ra', 'dec', 'parallax', 'parallax_error', 'pmra', 'pmdec', 'phot_g_mean_mag', 'bp_rp', 'ruwe')} | dict(var=r['phot_variable_flag'], teff=r['teff']) for r in rd('ev/gaia_rows.csv')})
    return G4
def near():
    R = rd('ev/near_stars.csv'); p, g, c = fl(R, 'parallax'), fl(R, 'phot_g_mean_mag'), fl(R, 'bp_rp'); return ['gaia_dr4_source_id', 'colour_bp_minus_rp', 'true_brightness_g_at_10_parsec'], [(r['source_id'], f'{a:.3f}', f'{b:.3f}') for r, a, b in zip(R, c, absmag(g, p))]
def rowstar(n, s, ag, ebr):
    """Colour and true brightness; if the distance is not measured (parallax below 3 errors) only the faintest value allowed."""
    r = gaia()[s]; p, e, g = r['parallax'], r['parallax_error'], r['phot_g_mean_mag']; ok = p > 3 * e; q = p if ok else p + 3 * e
    return (n, s, f'{g:.2f}', f'{r["bp_rp"]:.2f}', f'{p:.3f}', f'{e:.3f}', f'{np.hypot(r["pmra"], r["pmdec"]):.1f}', 'measured' if ok else 'faintest value that Gaia allows (3 errors)', f'{absmag(g, q):.2f}', f'{absmag(g, p - e):.2f}' if ok else '', f'{absmag(g, p + e):.2f}' if ok else '', f'{ag:.2f}', f'{ebr:.2f}')
STAR = ['number', 'gaia_dr4_source_id', 'g_magnitude', 'colour_bp_minus_rp', 'parallax_mas', 'error_mas', 'motion_mas_per_year', 'true_brightness_is', 'true_brightness_g', 'one_error_brighter', 'one_error_fainter', 'most_dust_dimming_mag', 'most_dust_reddening_mag']

# ================================================================ look 26
def look26():
    N = [(313.855258, 10.064817), (313.866058, 10.108703), (313.951943, 10.24415), (314.019301, 10.119906), (314.038088, 10.048209), (314.080716, 10.254303), (314.13504, 10.164102)]
    over(26, [(r, d, str(i)) for i, (r, d) in enumerate(N, 1)], 'The circle of look 26, 0.4 degrees wide, on an old red photograph. Marked are the seven radio sources that the search found. Radio waves themselves are not visible here.', 'Photograph of a star field with a dashed circle and seven numbered yellow marks inside it.', [POSS2])
    R = rd('look-26/s26/sources.csv'); day = {r['epoch']: r['date'][:10] for r in R}
    t = table(26, '0-motion', lambda: (['source', 'pass', 'date', 'east_arcsec_from_pass_2', 'north_arcsec_from_pass_2', 'error_arcsec_each_way', 'shift_in_errors'], [(r['id'], r['epoch'], r['date'][:10], r['dE_arcsec'], r['dN_arcsec'], r['err_arcsec'], r['sigma_shift']) for r in R if r['dE_arcsec']]))
    b = table(26, '0-brightness', lambda: (['source', 'pass', 'date', 'peak_mjy_per_beam', 'noise_mjy_per_beam', 'peak_over_noise'], [(r['id'], r['epoch'], r['date'][:10], r['peak_mJy'], r['noise_mJy'], r['snr']) for r in R]))
    mx = np.nanmax(t['shift_in_errors']); print(26, len(t['source']), 'shifts, largest', mx, day)
    f, A = panels([220, 150], gap=66); a = A[0]; br = np.isin(t['source'], (3, 6, 7))
    for k, c, m, l in ((~br, SOFT, 'o', 'faint sources (1, 2, 4)'), (br, GOLD, 's', 'bright sources (3, 6, 7)')): a.errorbar(t['east_arcsec_from_pass_2'][k], t['north_arcsec_from_pass_2'][k], xerr=t['error_arcsec_each_way'][k], yerr=t['error_arcsec_each_way'][k], fmt=m, ms=3.4, color=c, elinewidth=.5, label=l, zorder=3 if c == GOLD else 2)
    a.set_xlim(1.5, -1.5); a.set_ylim(-1.5, 1.8); a.set_xlabel('East (arcsec)'); a.set_ylabel('North (arcsec)'); a.axhline(0, color=LINE, lw=.6); a.axvline(0, color=LINE, lw=.6); head(a, 'Shift from the place in pass 2'); legend(a, loc='upper right')
    a = A[1]; s = t['shift_in_errors']; a.hist(s, np.arange(0, 4.6, .5), color=SOFT, rwidth=.9); a.axvline(4, color=GOLD, lw=1.4, ls=(0, (4, 2))); a.text(3.94, 5.6, 'our limit', color=GOLD, ha='right', size=9); a.set_xlim(0, 4.6); a.set_xlabel('Shift divided by its error'); a.set_ylabel('Number'); head(a, 'None of the 18 shifts reaches the limit')
    S = [src('Canadian Astronomy Data Centre', 'VLASS quick-look pictures, passes 1.1, 2.1, 3.1 and 4.1', 'tile T13t32, four fields around 313.9901 +10.1302', url='https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=' + Q("SELECT productID, time_bounds_lower FROM caom2.Plane AS p JOIN caom2.Observation AS o ON p.obsID=o.obsID WHERE o.collection='VLASS' AND p.productID LIKE '%T13t32.J205412+103000.quicklook'"))]
    entry(26, 0, save(f, 26, '0-motion'), f'How far each radio source lies from its place in the second pass, with errors. The largest of the 18 shifts is {mx:.1f} errors; our limit was 4. Slow motion of the faint sources would hide in their large errors.', 'Above, points with error crosses scattered around zero, the yellow ones close to it. Below, a bar chart: all bars lie left of a dashed yellow line at 4.', S, [VLASS], ['0-motion'], None, 'The faint points lean to one side: the three points of a source share the error of its place in pass 2, and other small errors of the pictures may add to it. Shifts exist only where a source stood out enough in a pass. Source 5 was seen once and has none. For all errors a floor of 0.1 arcsec was assumed, because only three bright sources were there to check it.')
    f, A = panels([230], top=22, bottom=44); a = A[0]; from matplotlib.ticker import NullFormatter; import matplotlib.dates; col = [GOLD, SOFT, CHALK, SOFT, SOFT, CHALK, CHALK]; yr = np.array([float(d[:4]) + (float(d[5:7]) - 1) / 12 + float(d[8:]) / 365.25 for d in b['date']])
    for i in range(1, 8): k = b['source'] == i; a.errorbar(yr[k], b['peak_mjy_per_beam'][k], yerr=b['noise_mjy_per_beam'][k], fmt='o-', ms=3.6, lw=1.1 if i in (1, 3, 6, 7) else .6, color=col[i - 1], elinewidth=.8); 
    lab = {6: 0, 3: .5, 7: -.5, 1: 0, 2: .1, 4: 0, 5: -.02}
    for i in range(1, 8): k = np.flatnonzero(b['source'] == i)[-1]; a.text(yr[k] + .25, max(b['peak_mjy_per_beam'][k] * (1 + .25 * lab[i]), .16) * {2: 1.15, 4: .97, 5: .8}.get(i, 1), str(i), color=col[i - 1], va='center', size=9.2)
    a.set_yscale('log'); a.set_ylim(.12, 15); a.set_xlim(2017, 2026.9); a.set_xticks([2018, 2020, 2022, 2024, 2026]); a.set_yticks([.2, .5, 1, 2, 5, 10], ['0.2', '0.5', '1', '2', '5', '10']); a.yaxis.set_minor_formatter(NullFormatter()); a.set_ylabel('Peak (mJy per beam)'); a.set_xlabel('Year'); head(a, 'Radio brightness in the four passes')
    q = b['source'] == 1; p, e = b['peak_mjy_per_beam'][q], b['noise_mjy_per_beam'][q]; d = p[3] - p[2]; de = np.hypot(e[2], e[3]); print('   No 1 brighter by', d, de, d / de)
    entry(26, 0, save(f, 26, '0-brightness'), f'Brightness of the seven sources in four passes. Number 1 looks brighter at the end, but only by {d / de:.1f} errors. Number 5 passed our limit once; it may be noise.', 'Seven lines over the years 2017 to 2025. Three upper lines are flat. The four lower lines wobble within their error bars; the yellow one rises at the end.', S, [VLASS], ['0-brightness'], None, f'Number 1 rose by {d:.2f} ± {de:.2f} mJy between the third and the fourth pass. With 7 sources and 4 passes, one such step by chance is no surprise. Every pass is one short look at this place; flashes between the passes were not seen.')

# ================================================================ look 27
def xr():
    sys.path.insert(0, os.path.join(RAW, 'look-27/s27')); cwd = os.getcwd(); os.chdir(os.path.join(RAW, 'look-27/s27'))
    try: import d_detect as D; X = D.xmm(); C = D.chandra(10383); B = D.back(X[0], X[1], X[3])
    finally: os.chdir(cwd)
    return D, X, C, B
def look27():
    D, X, C, B = xr(); from scipy.ndimage import gaussian_filter, map_coordinates
    over(27, [(123.79455, 48.54744, '6')], 'The circle of look 27, 0.4 degrees wide, on an old red photograph. Marked is the X-ray source with the longest shape, number 6. Only parts of the circle have X-ray data.', 'Photograph of a star field with a dashed circle and one yellow mark near its lower right edge.', [POSS2])
    ra0, de0 = F.FIELD[27]; cd = np.cos(np.radians(de0)); g = np.arange(-719, 720, 2.); gx, gy = np.meshgrid(g, g); inn = np.hypot(gx, gy) < 720
    def on(E, w, thr): p = w.all_world2pix(np.c_[(ra0 + gx / 3600 / cd).ravel(), (de0 + gy / 3600).ravel()], 0); return (map_coordinates(E, [p[:, 1], p[:, 0]], order=0, cval=0) > thr).reshape(gx.shape)
    x = on(X[1], X[2], .02 * X[1].max()); c = on(C[1], C[2], .5); S = rd('look-27/s27/xsrc.csv')
    n = [sum(s['in_circle'] == 'True' and s['obs'].startswith(o) for s in S) for o in ('XMM', 'Ch')]
    t = table(27, '0-coverage', lambda: (['telescope', 'share_of_circle_percent', 'x_ray_peaks_above_5_sigma_in_circle'], [('XMM-Newton 0604810101', f'{(x & inn).sum() / inn.sum() * 100:.0f}', n[0]), ('Chandra 10383', f'{(c & inn).sum() / inn.sum() * 100:.0f}', n[1]), ('both together', f'{((x | c) & inn).sum() / inn.sum() * 100:.0f}', '')])); cov = t['share_of_circle_percent']; print(27, dict(zip(t['telescope'], cov)), n)
    f = plt.figure(figsize=(3.2, 3.72)); a = f.add_axes([0, 0, 1, 340 / 372]); r, d = np.meshgrid(np.linspace(13.6, -13.6, 640), np.linspace(-19.4, 9.5, 680)); r0 = ra0 + 0; w = X[2]; p = w.all_world2pix(np.c_[(ra0 + r / 60 / cd).ravel(), (de0 + d / 60).ravel()], 0); Z = gaussian_filter(X[0], 1.5); E = gaussian_filter(X[1], 1.5); m = lambda q, o=1: map_coordinates(q, [p[:, 1], p[:, 0]], order=o, cval=0).reshape(r.shape)
    v = np.where(m(X[1], 0) > .02 * X[1].max(), m(Z), np.nan); cm = plt.get_cmap('gray').copy(); cm.set_bad(BG); a.imshow(np.arcsinh(v * 2), cmap=cm, vmin=0, vmax=3.4, extent=[13.6, -13.6, -19.4, 9.5], origin='lower', aspect='auto'); a.set_xlim(13.6, -13.6); a.set_ylim(-16.4, 12.5); a.set_axis_off(); o = np.linspace(0, 2 * np.pi, 200); a.plot(12 * np.cos(o), 12 * np.sin(o), color=CHALK, lw=1, ls=(0, (4, 3)))
    a.contour(gx / 60, gy / 60, np.where(inn, c, 0).astype(float), [.5], colors=[SOFT], linewidths=1.2)
    for s in S:
        if s['in_circle'] == 'True': xx, yy = (float(s['ra']) - ra0) * cd * 60, (float(s['dec']) - de0) * 60; a.plot(xx, yy, 'o' if s['obs'] == 'XMM' else 's', mfc='none', mec=GOLD if s['obs'] == 'XMM' else SOFT, ms=7 if s['obs'] == 'XMM' else 10, mew=1)
    a.plot([12.8, 7.8], [-15.7, -15.7], color=CHALK, lw=1.6); a.text(7.4, -15.7, '5 arcmin', va='center', size=8.6, bbox=dict(fc='#000000', ec='none', alpha=.6, pad=1)); a.text(0, 5, 'no X-ray data\nin this part', ha='center', va='center', size=9.4); f.text(6 / 320, 1 - 16 / 372, 'Where there were X-ray data', weight=700, size=9.4)
    SX = src('ESA XMM-Newton Science Archive', 'XMM-Newton observation 0604810101', '13 and 14 October 2009, three cameras', url='https://nxsa.esac.esa.int/nxsa-sl/servlet/data-action-aio?obsno=0604810101&level=PPS&extension=FTZ&name=OIMAGE', link_note='The look took the files from the copy at HEASARC, NASA.'); SC = src('NASA HEASARC', 'Chandra observation 10383', '9 December 2008, 6 kiloseconds', url='https://heasarc.gsfc.nasa.gov/FTP/chandra/data/byobsid/3/10383/primary/')
    entry(27, 0, save(f, 27, '0-coverage', True), f'X-ray picture of XMM-Newton (grey) and the circle of the look (dashed). Rings: XMM-Newton peaks; squares and thin line: Chandra. Together both cover {cov[2]:.0f}% of the circle; the rest was not seen in X-rays.', 'Above a dashed circle with text saying no data; a grey speckled X-ray field covers only its lower part. Small yellow rings and a few blue squares sit in the lower part.', [SX, SC], [XMM, CXC], ['0-coverage'], None, f'XMM-Newton covers {cov[0]:.0f}% and Chandra {cov[1]:.0f}% of the circle, partly the same places. Grey is smoothed over 6 arcsec. The telescope sees less towards its edges, so even the covered part was not searched evenly. The rings are {n[0]} peaks, the squares {n[1]}; several near the edges of the cameras are probably no real sources.')
    # shapes
    s_ = [s for s in S if s['obs'] == 'XMM' and float(s['sigma']) > 10 and float(s['offaxis_arcmin']) > 10]; six = next(s for s in S if s['id'] == '6'); 
    t = table(27, '0-shapes', lambda: (['x_ray_source', 'distance_from_middle_of_camera_arcmin', 'elongation_0_round_1_line', 'error', 'direction_against_line_to_middle_deg', 'in_circle'], [(s['id'], s['offaxis_arcmin'], s['elong'], s['e_elong'], s['pa_minus_radial'], s['in_circle']) for s in s_])); e = t['elongation_0_round_1_line']; i = int(np.flatnonzero(t['x_ray_source'] == 6)[0]); k = np.arange(len(e)) != i; ac = (abs(t['direction_against_line_to_middle_deg'][k] - 90) < 30).sum(); print('   shapes', k.sum(), np.median(e[k]), np.percentile(e[k], [16, 84]), e[k].max(), (e[k] >= e[i]).sum(), 'six', e[i], t['error'][i], ac, six['pa_minus_radial'])
    f, A = panels([190], top=22); a = A[0]; q = t['distance_from_middle_of_camera_arcmin']; a.errorbar(q[k], e[k], yerr=t['error'][k], fmt='o', ms=3.4, color=SOFT, elinewidth=.6, label='other X-ray sources'); a.errorbar(q[i], e[i], yerr=t['error'][i], fmt='s', ms=5.5, color=GOLD, elinewidth=1.2, label='number 6'); a.set_ylim(0, 1.32); a.set_xlabel('Distance from the middle of the camera (arcmin)'); a.set_ylabel('Length of shape (0 = round)'); head(a, 'Far from the middle many look long'); legend(a, loc='upper right')
    entry(27, 0, save(f, 27, '0-shapes'), f'How long the X-ray sources look. Number 6 has {e[i]:.2f} ± {t["error"][i]:.2f}, the longest inside the circle. Of {k.sum()} comparison sources, {(e[k] >= e[i]).sum()} is longer. At this distance from the middle the telescope itself stretches points.', 'Points with error bars at distances from 10 to 15 arcminutes. A yellow square is near the top, with a long error bar; many blue points are below, a few near it.', [SX], [XMM], ['0-shapes'], None, f'Compared: all XMM-Newton sources above 10 times the noise and more than 10 arcmin from the middle, wherever they lie. Of the {k.sum()} others, {ac} are stretched across the line to the middle, as the blur of this telescope does it; number 6 too.')
    # band
    a0, b0 = np.array([190, 452]), np.array([350, 503]); u = (b0 - a0) / np.hypot(*(b0 - a0)); nn = np.array([-u[1], u[0]]); L = int(np.hypot(*(b0 - a0)))
    def strips():
        o = []
        for k in range(-24, 25, 4): q = np.array([a0 + u * i + nn * (k + j) for i in range(L) for j in range(4)]).round().astype(int); y, x = q[:, 1], q[:, 0]; c = X[0][y, x]; o.append((round((k + 1.5) * 4), f'{c.mean():.3f}', f'{np.sqrt(c.sum()) / len(q):.3f}', f'{B[y, x].mean():.3f}'))
        return ['distance_from_edge_arcsec', 'counts_per_pixel', 'error', 'smoothed_background_per_pixel'], o
    t = table(27, '0-band', strips); print('   band', list(zip(*t.values()))); f, A = panels([190], top=22); a = A[0]; xx = t['distance_from_edge_arcsec']; a.errorbar(xx, t['counts_per_pixel'], yerr=t['error'], fmt='o', color=SOFT, ms=4, elinewidth=1, label='X-rays counted'); a.step(xx, t['smoothed_background_per_pixel'], where='mid', color=GOLD, lw=1.4, label='our smoothed background'); a.axvline(0, color=LINE, lw=.8); a.set_xlabel('Distance from the edge of a camera (arcsec)'); a.set_ylabel('X-rays per picture point'); a.set_ylim(0, 2.3); head(a, 'A bright band that we made ourselves'); legend(a, loc='upper right')
    entry(27, 0, save(f, 27, '0-band'), 'In our first picture a bright band ran along the edge of a camera. The counted X-rays mainly step down there. Our smoothed background is too low beside the step; subtracting it left a false band.', 'Blue points stay near 1.6 and drop to 0.6 at a vertical line. A yellow line falls more slowly and lies below the points just left of the line.', [SX], [XMM], ['0-band'], None, 'The last point before the edge (1.71) lies about a tenth above the others, 2.8 errors; a small real or instrumental rim there is possible. Measured along 11 arcmin of one edge, partly outside the circle. The arcs at the other edges of our picture were not measured; probably they have the same reason.')
    for n_, fi, cap, alt in (('field', 'xmm_field', 'Our working picture of the whole X-ray field: X-rays minus background, divided by the noise. The band along the edges was made by our own background. Red: the circle of the look.', 'Grey X-ray field with dark points and a dark band along its edge; a red circle covers its upper right part.'), ('sources', 'xmm_src', 'The X-ray peaks inside the circle, one by one.', 'Rows of small grey pictures with a dark spot in the middle.'), ('random', 'xmm_rnd', 'Places drawn at random in the X-ray data, for comparison.', 'Rows of small grey pictures, most with noise only.')): original(27, 0, f'look-27/s27/{fi}.png', n_, cap, alt, [SX], [XMM], 'first look', photo=True)

# ================================================================ stars: shared pictures
def hrpanel(a, S, who, xl, yl, t=None):
    n = t or table(who[0], 'near-stars', near); a.plot(n['colour_bp_minus_rp'], n['true_brightness_g_at_10_parsec'], '.', color=LINE, ms=1.4, rasterized=True, zorder=1)
    for i in range(len(S['number'])):
        me = S['number'][i] == who[1]; c = GOLD if me or not who[1] else SOFT; x, y = S['colour_bp_minus_rp'][i], S['true_brightness_g'][i]
        if S['true_brightness_is'][i] == 'measured': a.errorbar(x, y, yerr=[[y - S['one_error_brighter'][i]], [S['one_error_fainter'][i] - y]], fmt='s' if me else 'o', color=c, ms=5 if me else 4, elinewidth=1, zorder=4)
        else: a.plot(x, y, 's' if me else 'o', color=c, ms=5 if me else 4, zorder=4); a.annotate('', (x, y - (yl[0] - yl[1]) * .1), (x, y), arrowprops=dict(arrowstyle='->', color=c, lw=1.2), zorder=4)
        a.text(x + (xl[1] - xl[0]) * .025, y, f'{S["number"][i]:.0f}', color=c, va='center', size=9.6, weight=700 if me else 400, zorder=5)
    a.set_xlim(*xl); a.set_ylim(*yl); a.set_xlabel('Colour BP − RP (left: blue, right: red)'); a.set_ylabel('True brightness (mag)')

# ================================================================ look 28
def look28():
    over(28, [(*PL[28, i], str(i)) for i in (1, 2, 3, 4)], 'The circle of look 28, 0.4 degrees wide, on old red photographs. Marked are four very blue stars: 1 to 3 from the search, and 4, a real blue star that the look first left out.', 'Photograph packed with stars. A dashed circle holds four yellow marks: 1 above the middle, 2 below it, 3 at the upper left, 4 near the lower edge.', [F.UK, F.AAO])
    def find():
        R = rd('look-28/s28/raw/decaps_box.csv'); ix = np.load(os.path.join(RAW, 'look-28/s28/rated.npz'), allow_pickle=True)['idx']; ra, de, g, r, i = (fl(R, k) for k in ('ra', 'dec', 'mean_mag_g', 'mean_mag_r', 'mean_mag_i')); o = []
        for j in ix:
            n = next((str(k[1]) for k, p in PL.items() if k[0] == 28 and np.hypot((ra[j] - p[0]) * .668, de[j] - p[1]) * 3600 < 1), ''); n = n or next((l for l, p in (('false a', (265.09214, -48.20298)), ('false b', (265.10502, -48.02003))) if np.hypot((ra[j] - p[0]) * .668, de[j] - p[1]) * 3600 < 1 and g[j] - i[j] < -.3), ''); o.append((f'{ra[j]:.5f}', f'{de[j]:.5f}', f'{r[j]:.2f}', f'{g[j] - i[j]:.2f}', n))
        return ['ra_deg', 'dec_deg', 'r_magnitude', 'colour_g_minus_i', 'mark'], o
    t = table(28, '0-colours', find); c, r, m = t['colour_g_minus_i'], t['r_magnitude'], t['mark']; print(28, len(c), 'median', np.median(c), 'bluer than -0.3:', (c < -.3).sum(), [(x, a, b) for x, a, b in zip(m, c, r) if x])
    f, A = panels([240], top=22); a = A[0]; a.plot(c, r, '.', color=LINE, ms=1.2, zorder=1); off = {'1': (.1, 0), '2': (.1, 0), '3': (-.24, 0), '4': (-.07, .38), '5': (.1, .12)}
    for i in np.flatnonzero(m != ''):
        fa = m[i].startswith('false'); a.plot(c[i], r[i], 'x' if fa else ('s' if m[i] in '1234' else 'D'), color=SOFT if fa else GOLD, ms=6 if fa else 5, mew=1.6, zorder=3)
        if not fa: a.text(c[i] + off[m[i]][0], r[i] + off[m[i]][1], m[i], color=GOLD, weight=700, size=9.6, va='center', zorder=4, bbox=dict(fc=BG, ec='none', alpha=.7, pad=.6))
    out = ((c < -1.3) | (c > 4) | (r > 20.6) | (r < 13.8)).sum(); a.set_xlim(-1.3, 4); a.set_ylim(20.6, 13.8); a.set_xlabel('Colour g − i (left: blue, right: red)'); a.set_ylabel('Brightness r (mag)'); head(a, 'Very few stars are this blue'); 
    entry(28, 0, save(f, 28, '0-colours', True), f'Colour and brightness of {len(c):,} stars. Yellow: the five blue stars we checked. Crosses: two places where the list gives a false colour because two stars touch.', 'A dense cloud of points around colour 1. Far to its left four yellow squares with numbers and two crosses; a yellow diamond, number 5, sits nearer to the cloud.', [S_decn()], [DECN], ['0-colours'], None, f'Stars outside the plot: {out}. Number 4 was the sixth bluest and was not on our list, because the list ended after five. Number 5 is less blue and was found only in the second check. Most stars with strange colours in the list are pairs whose light is mixed.')
    S = table(28, 'stars', lambda: (STAR, [rowstar(i + 1, s, .186 * 2.74, .186 * 1.339) for i, s in enumerate((B1, B2, B3, B4, B5))])); print('   ', [tuple(x) for x in zip(*[S[k] for k in STAR])])
    near_ = table(28, 'near-stars', near)
    f, A = panels([270], top=22); a = A[0]; hrpanel(a, S, (28, 0), (-.8, 2), (16, -.5), near_); a.text(1.02, 3.6, 'most stars', size=9, color=SOFT); a.text(-.72, 14.6, 'white dwarfs', size=9, color=SOFT); a.annotate('', (-.55, 1.5), (-.55 + .186 * 1.339, 1.5 + .186 * 2.74), arrowprops=dict(arrowstyle='->', color=CHALK, lw=1.2)); a.text(-.5, 1.2, 'without dust', size=8.8); head(a, 'How bright the five blue stars really are')
    entry(28, 0, save(f, 28, '0-true-brightness', True), 'Colour and true brightness of the five blue stars, with near stars for comparison (points). Numbers 4 and 5 lie with the white dwarfs. For 2 and 3 only the faintest allowed value is known; they may be brighter (arrow).', 'A band of points runs from upper left to lower right and a second, lower band at the left. Two yellow points lie on the lower band, one far above it, two carry arrows upward.', [S_gaia(B1, B2, B3, B4, B5), S_near()], [GAIA], ['stars', 'near-stars'], None, 'The dust in this direction dims and reddens the stars by at most the short arrow. The 6,000 near stars were chosen by distance only, not by colour; about 70% are redder than this plot shows. Faintest allowed value: three errors of Gaia. The two objects with false colours are not shown.')
    Gg = gaia(); NAMES = {1: 'the bright blue star', 2: 'the second blue star', 3: 'the faint blue star'}
    for n, s, nm, txt in ((1, B1, '1-blue-star', ''), (2, B2, '2-blue-star', ''), (3, B3, '3-blue-star', '')):
        r = Gg[s]; g_, p, e = r['phot_g_mean_mag'], r['parallax'], r['parallax_error']; K = (('white dwarf', 8., 12.), ('hot subdwarf', 3.5, 5.5), ('hot star of ordinary size', -.5, 1.5))
        def exp():
            o = [('Gaia DR4 measured', '', f'{p - e:.3f}', f'{p:.3f}', f'{p + e:.3f}', '', '')]
            for l, a_, b_ in K:
                lo, hi = (100 * 10 ** ((M - g_ + q) / 5) for M, q in ((a_, 0), (b_, .186 * 2.74))); d = 0 if lo <= p <= hi else min((lo, hi), key=lambda z: abs(z - p)) - p; o.append((l, f'{a_} to {b_}', f'{lo:.3f}', '', f'{hi:.3f}', f'{abs(d) / e:.1f}', f'{4.74 * np.hypot(r["pmra"], r["pmdec"]) / hi:.0f} to {4.74 * np.hypot(r["pmra"], r["pmdec"]) / lo:.0f}'))
            return ['what', 'true_brightness_mag', 'parallax_low_mas', 'parallax_mas', 'parallax_high_mas', 'errors_away_from_measurement', 'speed_across_sky_km_s'], o
        t = table(28, f'{n}-distance', exp); print('   ', n, [tuple(x) for x in zip(*t.values())])
        HH = 22 + 200 + 30 + 150 + 44; f = plt.figure(figsize=(3.2, HH / 100)); q = im(f'look-28/s28/raw/cut{22 + n}.jpg').convert('RGB'); W_ = q.width; h_ = round(W_ * 200 / 320); a = photo(f, (0, 22, 320, 200), q.crop((0, (W_ - h_) // 2, W_, (W_ - h_) // 2 + h_)).resize((960, 600), Image.LANCZOS), 26, 'The star (between the strokes)', (5, '5 arcsec')); mark(a, 0, 0, 1.5, 1.6); a.set_xlim(13, -13)
        b = below(f, HH, 22 + 200 + 30, 150, 14); y = [3, 2, 1]
        for (l, a_, b_), j, u in zip(K, y, range(1, 4)): lo, hi = t['parallax_low_mas'][u], t['parallax_high_mas'][u]; b.barh(j, hi - lo, left=lo, height=.34, color=SOFT); b.text(1, j + .22, l, transform=b.get_yaxis_transform(), size=9, va='bottom', ha='right')
        xm = {1: 6, 2: 2.8, 3: 2.6}[n]; b.axvspan(p - e, p + e, color=GOLD, alpha=.35, lw=0, zorder=0); b.axvline(p, color=GOLD, lw=1.4, zorder=0); b.set_ylim(.5, 3.9); b.set_yticks([]); b.spines['left'].set_visible(False); hi3 = t['parallax_high_mas'][1]; b.set_xlim(min(-.15, p - 1.6 * e), hi3 * 1.05); b.set_xlabel('Parallax (mas): large = near'); head(b, 'Measured (yellow) and expected'); hw = t['errors_away_from_measurement']
        cap = {1: f'The blue star, and its parallax: measured by Gaia (yellow, with error) and expected for three kinds of star. A white dwarf would be {hw[1]:.0f} errors away. A hot subdwarf fits. There is no spectrum.', 2: f'The second blue star. A hot subdwarf and a hot star of ordinary size both fit the measured parallax (yellow), but the ordinary star would have to move very fast. The hottest white dwarfs would be {hw[1]:.1f} errors away.', 3: f'The faint blue star. Even the hottest white dwarfs would be {hw[1]:.1f} errors away from the measured parallax (yellow). Other hot kinds fit the parallax, but then the star would move very fast. Its kind stays open.'}[n]
        entry(28, n, save(f, 28, nm, True), cap, f'Blue star {n}: colour picture of a crowded star field; a {"bright " if n == 1 else ""}blue star lies between four yellow strokes. Below, three blue bars at different places and a yellow stripe near zero.', [S_cut((28, n)), S_gaia(s)], [LEG, GAIA], [f'{n}-distance', 'stars'], 'partly', 'The bars use usual true brightnesses, given in the table, from no dust to all dust in this direction. A close pair in which one star draws gas from the other can have nearly any of these values; it is not in the figure.' + (' If it were a hot subdwarf, it would cross the sky with {} km per second.'.format(t['speed_across_sky_km_s'][2]) if n == 3 else ''))
    E = [src('DESI Legacy Surveys viewer', 'DECaPS DR2 colour picture', 'field around 265.2357 -48.1063', url='https://www.legacysurvey.org/viewer/cutout.jpg?ra=265.2357&dec=-48.1063&layer=decaps2&pixscale=1&size=512')]
    original(28, 0, 'look-28/s28/field5.png', 'middle', 'The middle one of the nine pictures in which the agent looked at the whole circle.', 'Colour picture packed with stars.', E, [LEG], 'first look', photo=True, size=1000); original(28, 0, 'look-28/s28/extremes3.png', 'extremes', 'The bluest and reddest stars in colour and in five single colours, during the look. Numbers 23 to 25 here are the stars 1 to 3 on this page.', 'Ten rows of small pictures: one in colour, five in grey.', E, [LEG], 'first look', photo=True)
    original(28, 0, 'look-28/s28/randoms.png', 'random', 'Thirty stars drawn at random, for comparison.', 'A grid of small colour pictures with ordinary stars.', E, [LEG], 'first look', photo=True)

# ================================================================ look 29
def explist(p):
    s = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', open(os.path.join(RAW, p)).read())); return [(b, e, c, int(x), int(y)) for b, e, c, x, y in re.findall(r'decam (\w) (\d+) (\w+) , [\d.]+ sec \(x,y ~ (-?\d+),(-?\d+)\)', s)]
def inside(L, b): return sum(q[0] == b and 0 <= q[3] <= 2046 and 0 <= q[4] <= 4094 for q in L)
def chip(k):
    from astropy.io import fits; from astropy.wcs import WCS
    h = fits.open(os.path.join(RAW, f'ev/chip_{k}.fits.fz'))[1]; return h.data.astype(float), WCS(h.header)
def look29():
    from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates, gaussian_filter
    over(29, [(*PL[29, i], str(i)) for i in (1, 2, 3)], 'The circle of look 29, 0.4 degrees wide, on old red photographs. Marked: 1 one of the empty rectangles, 2 the middle of the area with the wave, 3 the dark diamond.', 'Photograph of a sparse star field with a dashed circle and three yellow marks: 1 and 2 in the upper half, 3 left of the middle.', [F.UK, F.AAO])
    INDEX[-1]['note'] += ' The black corner at the lower right has no old plate; it lies outside the circle.'
    # rings: both searches
    def rings():
        o = []
        A1 = rd('look-29/s29/artificial.csv'); v = [int(r[k]) for r in A1 for k in r if 'rings_n' in k]; o += [('first search, centres every 2 arcsec', i, sum(x == i for x in v), 2) for i in range(0, 8)]
        p = os.path.join(RAW, 'ev/rings2.csv'); v = [int(r['rings']) for r in csv.DictReader(open(p))]; o += [('repaired search, centres every 1 arcsec', i, sum(x == i for x in v), 3) for i in range(0, 8)]
        return ['search', 'rings_found', 'artificial_skies_of_100', 'rings_in_real_sky'], o
    t = table(29, '0-rings', rings); f, A = panels([120, 120], gap=66)
    for a, k, h, real in ((A[0], slice(0, 8), 'First search: missed a planted ring', 2), (A[1], slice(8, 16), 'Repaired search: found all 20 planted', 3)):
        x, y = t['rings_found'][k], t['artificial_skies_of_100'][k]; a.bar(x, y, color=SOFT, width=.8); a.axvline(real, color=GOLD, lw=2); a.text(real + .15, y.max() * .9, f'real sky: {real}', color=GOLD, size=9); a.set_xlim(-.6, 7.6); a.set_ylabel('Artificial skies'); a.set_xlabel('Rings found by the search'); head(a, h); print(29, h, 'as many or more:', y[x >= real].sum(), y.sum())
    y1, y2 = (t['artificial_skies_of_100'][k][t['rings_found'][k] >= r].sum() for k, r in ((slice(0, 8), 2), (slice(8, 16), 3)))
    SL = src('NOIRLab Astro Data Lab', 'DESI Legacy Imaging Surveys DR10, tractor table', '2,827 objects brighter than r = 22 in the circle', url='https://datalab.noirlab.edu/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=' + Q("SELECT TOP 100 ra,dec,type,mag_g,mag_r,mag_i FROM ls_dr10.tractor WHERE 't'=Q3C_RADIAL_QUERY(ra,dec,313.9784,-37.3468,0.2) AND mag_r<22"), link_note='The address gives the first 100 rows of the table.')
    entry(29, 0, save(f, 29, '0-rings'), f'Rings of eight or more objects in 100 artificial skies (bars) and in the real one (line). In the repaired search {y2:.0f} of 100 artificial skies had as many. So there is no convincing excess of rings.', 'Two bar charts. In the upper one most bars are at zero and a yellow line stands at 2. In the lower one the bars spread from 0 to 5 and the line stands at 3.', [SL], [LEG], ['0-rings'], None, f'By the first search the rings would have been odd: only {y1:.0f} of 100 artificial skies had two or more. But that search missed a ring that we had planted ourselves, so we repaired it. The repair came after we had seen the first result. Rows of objects with equal steps: none in the real sky, none in the artificial ones.')
    # 1 rectangles
    P = {'r1': ('r', 314.04625, -37.26031), 'r2': ('r', 313.84707, -37.17730), 'g1': ('g', 314.04721, -37.26285), 'g2': ('g', 313.85153, -37.42672)}; em = {(e['band'], e['ra']): e for e in rd('look-29/s29/empty.csv')}
    def rect():
        o = []
        for k, (b, r, d) in P.items(): L = explist(f'ev/exp_{k}.html'); e = next(v for (bb, rr), v in em.items() if bb == b and abs(float(rr) - r) < 1e-4); o.append((k, b, r, d, e['width_arcsec'], e['height_arcsec'], inside(L, 'g'), inside(L, 'r')))
        cd = np.cos(np.radians(-37.3468))
        for j, y in enumerate((600, 480, 360, 240, 120, 0, -240, -480)):
            for i, x in enumerate((480, 160, -160, -480)): L = explist(f'ev/expgrid_{j}_{i}.html'); o.append((f'grid {j * 4 + i + 1}', '', f'{313.9784 + x / 3600 / cd:.5f}', f'{-37.3468 + y / 3600:.5f}', '', '', inside(L, 'g'), inside(L, 'r')))
        return ['place', 'empty_in', 'ra_deg', 'dec_deg', 'width_arcsec', 'height_arcsec', 'g_pictures_on_a_chip', 'r_pictures_on_a_chip'], o
    t = table(29, '1-rectangles', rect); gr = np.array([str(x).startswith('grid') for x in t['place']]); ng, nr = t['g_pictures_on_a_chip'], t['r_pictures_on_a_chip']; print('   rect', [(a, b, c, d) for a, b, c, d in zip(t['place'], t['empty_in'], ng, nr) if not a.startswith('grid')], 'grid g', sorted(ng[gr]), 'r', sorted(nr[gr]))
    # size of the gap between two chips, from the lists: rows along declination (x), one column of grid places
    gap = []
    for i, x in enumerate((480, 160, -160, -480)):
        V = [(y, q) for j, y in enumerate((600, 480, 360, 240, 120, 0, -240, -480)) for q in explist(f'ev/expgrid_{j}_{i}.html') if q[1] == '448133']; a1, b1 = [(y, q[3]) for y, q in V if y == 360][0], [(y, q[3]) for y, q in V if y == 240][0]; s = .2634; gap.append((a1[0] - (2046 - a1[1]) * s) - (b1[0] + b1[1] * s))
    print('   gap between chips from the list (arcsec)', np.round(gap, 1))
    HH = 22 + 210 + 32 + 150 + 44; f = plt.figure(figsize=(3.2, HH / 100)); d = fits.open(os.path.join(RAW, 'look-29/s29/raw/piece3.fits'))[0].data[1].astype(float); x0, y0 = 399.5 - ((313.84707 - 313.9784) * .795 * 3600 + 480.2) / .6, 399.5 + (-37.17730 + 37.3468 - .1334) * 3600 / .6; w = 150 / .6; hh = w * 210 / 320; c = d[int(y0 - hh / 2):int(y0 + hh / 2), int(x0 - w / 2):int(x0 + w / 2)][::-1]; s = 1.4826 * np.median(abs(d[d != 0] - np.median(d[d != 0]))); z = np.clip(c / s * 9 + 60, 25, 255); z[c == 0] = 0; a = photo(f, (0, 22, 320, 210), np.uint8(z), 150, 'Red picture (r) with an empty rectangle', (30, '30 arcsec')); a.text(0, 0, 'no data', ha='center', va='center', size=9.4)
    b = below(f, HH, 22 + 210 + 32, 150, 128); L = [('empty in g, place 1', ng[t['place'] == 'g1'][0], GOLD), ('empty in g, place 2', ng[t['place'] == 'g2'][0], GOLD), ('32 other places, g', np.median(ng[gr]), SOFT), ('empty in r, place 1', nr[t['place'] == 'r1'][0], GOLD), ('empty in r, place 2', nr[t['place'] == 'r2'][0], GOLD), ('32 other places, r', np.median(nr[gr]), SOFT)]
    for j, (l, v, c_) in enumerate(L): b.barh(-j, v, color=c_, height=.6); b.text((v if c_ == GOLD else (ng if j == 2 else nr)[gr].max()) + .3, -j, f'{v:g}', va='center', size=9, color=c_); b.text(-.02, -j, l, transform=b.get_yaxis_transform(), ha='right', va='center', size=8.8)
    for q, n_ in ((-2, ng[gr]), (-5, nr[gr])): b.plot([n_.min(), n_.max()], [q, q], color=CHALK, lw=1)
    b.set_xlim(0, max(nr[gr].max(), ng[gr].max()) + 1); b.set_yticks([]); b.set_xlabel('Pictures of that colour'); head(b, 'How many pictures the survey has there')
    entry(29, 1, save(f, 29, '1-rectangles', True), 'One of the empty rectangles. The survey lists no picture of that colour at any of the four empty places. At 32 other places it always names at least one (bar and number: middle value; line: range).', 'Above, a grey picture with faint stars and a black rectangle in the middle. Below, bars: zero for the four empty places, longer bars for other places.', [S_ls('part of piece 3, r', *PL[29, 1]), S_exp('four empty places and 32 others', *PL[29, 1])], [LEG], ['1-rectangles'], 'yes', f'Counted are pictures whose chip really covers the place. The camera is a mosaic of chips with gaps; from the lists we get a gap of about {np.mean(gap):.0f} arcsec between two rows of chips, as high as the empty rectangles in r (54.6 arcsec). The lists of the 32 places were asked for after the look.')
    # 2 wave: same piece of sky in three single pictures and in the added one
    ra0, de0 = F.FIELD[29]; cd = np.cos(np.radians(de0)); box = (-235., 160., 350., 580.)
    def spec(a, s): a = a - np.median(a); q = 1.4826 * np.median(abs(a)); m = abs(gaussian_filter(a, 1.5)) > 1.2 * q; a = np.where(m, np.nan, np.clip(a, -4 * q, 4 * q)); a = a - np.nanmedian(a, 0); l = np.nanmean(a, 1); l = np.where(np.isfinite(l), l, 0); l = l - gaussian_filter(l, 30); P_ = abs(np.fft.rfft(l * np.hanning(len(l)))) ** 2; fr = np.fft.rfftfreq(len(l), s); k = (fr > .3) & (fr < 1.65); return fr[k], P_[k] / np.median(P_[k])
    def wave():
        o = []
        for k in ('g658012', 'g448133', 'g448134'):
            a, w = chip(k); c = w.all_world2pix([[ra0 + x / 3600 / cd, de0 + y / 3600] for x in box[:2] for y in box[2:]], 0); x1, x2 = int(c[:, 0].min()), int(c[:, 0].max()); y1, y2 = int(c[:, 1].min()), int(c[:, 1].max()); print('   chip', k, x1, x2, y1, y2, a.shape); x1, y1 = max(x1, 0), max(y1, 0); q = a[y1:y2, x1:x2]; fr, p = spec(q, .2620); o += [(CH[k][2], f'{u:.4f}', f'{v:.1f}') for u, v in zip(fr, p)]
            if k == 'g658012': ref = (w, x1, x2, y1, y2)
        w, x1, x2, y1, y2 = ref; yy, xx = np.mgrid[y1:y2:2, x1:x2:2]; r, d = w.all_pix2world(xx.ravel(), yy.ravel(), 0); h = fits.open(os.path.join(RAW, 'look-29/s29/raw/piece2.fits'))[0]; W = WCS(h.header).celestial; u, v = W.all_world2pix(r, d, 0); D_ = h.data[0].astype(float); n = map_coordinates(D_, [v, u], order=1, cval=0).reshape(xx.shape); fr, p = spec(n, .5240); k = fr < .84; return ['picture', 'waves_per_arcsec', 'strength_over_middle_value'], o + [('Added g picture of the survey', f'{a:.4f}', f'{b:.1f}') for a, b in zip(fr[k], p[k])]
    t = table(29, '2-wave', wave); f, A = panels([78, 78, 78, 78], gap=30, top=22); NM = nm = [CH['g658012'][2], CH['g448133'][2], CH['g448134'][2], 'Added g picture of the survey']; top = {}
    for a, n_ in zip(A, nm):
        k = t['picture'] == n_; x, y = t['waves_per_arcsec'][k], t['strength_over_middle_value'][k]; nw = abs(x - .6563) < .0013; top[n_] = (y[nw].max(), x[y.argmax()], y.max()); a.plot(x, y, color=GOLD if n_ in (nm[0], nm[3]) else SOFT, lw=.9); a.axvline(.656, color=LINE, lw=.7, ls=(0, (2, 2)), zorder=0); a.set_xlim(.3, 1.65); a.set_ylim(0, max(y.max() * 1.1, 20)); a.set_ylabel('Strength'); head(a, n_)
        if a is not A[-1]: a.set_xticklabels([])
    A[-1].set_xlabel('Waves per arcsec'); print('   wave', top)
    x = t['picture'] == nm[0]; o = np.argsort(-t['strength_over_middle_value'][x])[:8]; print('   peaks of 658012', [(t['waves_per_arcsec'][x][i], t['strength_over_middle_value'][x][i]) for i in o])
    entry(29, 2, save(f, 29, '2-wave', True), 'The same piece of sky in three single pictures and in the added one. The wave (dashed line) is strong in only one single picture. So it came from that picture into the survey, not from the sky.', 'Four line plots. The top one has a few tall narrow spikes, one of them at the dashed line. The second and third have only low, thin spikes. The bottom one has a spike at the dashed line.', S_chip('g658012', 'g448133', 'g448134') + [S_ls('piece 2, g', *PL[29, 2])], [DEC, LEG], ['2-wave'], 'partly', f'Strength at the line: {top[nm[0]][0]:.0f} times the middle value in picture 658012, {top[nm[1]][0]:.0f} and {top[nm[2]][0]:.0f} in the two others, {top[nm[3]][0]:.0f} in the added picture. In picture 658012 the wave runs exactly along the rows of the chip. Strength means: divided by the middle value of the whole curve. Picture 448133 has a weaker spike (14) close to the line, but at another spacing (0.662). All pictures were treated the same way; the added one has a coarser grain, so its right half is empty. The single pictures had already gone through the first cleaning by the observatory, so the figure does not tell camera and cleaning apart.')
    # 3 diamond
    X = np.load(os.path.join(RAW, 'ev/diam.npy')); yy, xx = np.indices(X[0].shape); D = abs(xx - 95) + abs(yy - 94) < 16
    def dia():
        o = []; Z = [q - gaussian_filter(np.where(np.isfinite(q), q, np.nanmedian(q)), 4) for q in X]; g = np.random.default_rng(29); dd = lambda x, y: abs(xx - x) + abs(yy - y) < 16
        def cc(m): return [np.corrcoef(Z[0][m], Z[i][m])[0, 1] for i in (1, 2)]
        o.append(('diamond', 95, 94, *(f'{v:.3f}' for v in cc(D)), f'{np.median(X[0][D]):.4f}'))
        n = 0
        while n < 60:
            x, y = g.integers(20, 170), g.integers(18, 118)
            if abs(x - 95) + abs(y - 94) < 34: continue
            m = dd(x, y)
            if np.nanmax(gaussian_filter(X[0], 1.5)[m]) > .06 or not np.isfinite(X[1:, m]).all(): n += 0; g.random(); tries.append(1) if len(tries) < 5000 else None; 
            if np.nanmax(gaussian_filter(X[0], 1.5)[m]) > .06 or not np.isfinite(X[1:, m]).all():
                if len(tries) >= 5000: break
                continue
            o.append((f'other {n + 1}', x, y, *(f'{v:.3f}' for v in cc(m)), f'{np.median(X[0][m]):.4f}')); n += 1
        return ['place', 'x_pixel', 'y_pixel', 'likeness_to_picture_657948', 'likeness_to_picture_659242', 'middle_brightness_nanomaggies'], o
    tries = []; t = table(29, '3-diamond', dia); k = t['place'] == 'diamond'; u, v = t['likeness_to_picture_657948'], t['likeness_to_picture_659242']; print('   diamond', u[k], v[k], 'others', (~k).sum(), np.percentile(u[~k], [0, 50, 100]), np.percentile(v[~k], [0, 50, 100]), 'brightness', t['middle_brightness_nanomaggies'][k], np.median(t['middle_brightness_nanomaggies'][~k]))
    HH = 22 + 157 + 28 + 157 + 0; HH = 22 + 157 + 32 + 170 + 44; f = plt.figure(figsize=(3.2, HH / 100))
    def g8(q): m = np.nanmedian(q[60:130, 60:130]); s = 1.4826 * np.nanmedian(abs(q[60:130, 60:130] - m)); return np.uint8(np.clip((np.nan_to_num(q, nan=m) - m) / s * 32 + 90, 0, 255))[::-1][30:160, 30:160]
    w_ = 130 * .262
    for x, n_ in ((0, 'Added i picture'), (163, 'The same, with the mask')): a = photo(f, (x, 22, 157, 157), g8(gaussian_filter(X[0], .7)), w_, n_, (10, '10 arcsec') if x == 0 else None)
    MK = np.load(os.path.join(RAW, 'ev/mask.npy'))[1][30:160, 30:160]; g = (64.5 - np.arange(130)) * .262; a.contour(g, -g, MK, [.5], colors=[GOLD], linewidths=1.1); share = (np.load(os.path.join(RAW, 'ev/mask.npy'))[:, D] > 0).mean(1); print('   masked share of the diamond', share)
    HH0 = 22 + 157 + 32; b = below(f, HH, HH0, HH - HH0 - 44); b.plot(u[~k], v[~k], 'o', color=SOFT, ms=3.6, label='60 other places near it' if (~k).sum() == 60 else f'{(~k).sum()} other places near it'); b.plot(u[k], v[k], 'D', color=GOLD, ms=7, label='in the diamond'); b.set_xlabel('Likeness to single picture 657948'); b.set_ylabel('Likeness to 659242'); b.set_xlim(-.2, 1.02); b.set_ylim(-.2, 1.02); b.axhline(0, color=LINE, lw=.6); b.axvline(0, color=LINE, lw=.6); head(b, 'Which picture is inside the diamond?'); legend(b, loc='center left', bbox_to_anchor=(.06, .42))
    entry(29, 3, save(f, 29, '3-diamond', True), 'The survey added two single pictures here. Its own list of removed points cuts nearly exactly the dark diamond (yellow line) out of one of them, 659242. Below: inside the diamond the grain matches only the other picture.', 'The same grey picture twice, with a dark diamond in the middle. On the right a yellow line runs around the diamond. Below, blue points in a cloud and one yellow diamond far to the lower right.', [S_ls('i picture', *PL[29, 3])] + S_chip('i657948', 'i659242') + [src('DESI Legacy Surveys, files at NERSC', 'Legacy Surveys DR10, outlier mask', 'brick 3141m372', url='https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/dr10/south/metrics/314/outlier-mask-3141m372.fits.fz', later='Fetched only after the look, to find the cause.', day=NEW)], [LEG, DEC], ['3-diamond'], 'yes', f'Likeness: how well the fine grain agrees, from 0 (not at all) to 1. Diamond: {u[k][0]:.2f} with 657948 and {v[k][0]:.2f} with 659242. {(~k).sum()} other places without bright stars: middle values {np.median(u[~k]):.2f} and {np.median(v[~k]):.2f}. The numbers use the unsmoothed pictures; the picture above is smoothed a little. The list of the survey ("outlier mask") marks {share[1] * 100:.0f}% of the diamond in 659242 and nothing in 657948. In 659242 the glow of a bright star lies here; that is probably why the program took it for a fault. The two single pictures are not shown, because we found no licence for them; the diamond cannot be seen in them.')
    E = [S_ls('nine pieces of the circle', *PL[29, 1])]
    original(29, 0, 'look-29/s29/field5.png', 'middle', 'The middle one of the nine pictures in which the agent looked at the whole circle.', 'Colour picture of a sparse field with stars and small galaxies.', E, [LEG], 'first look', photo=True, size=1000); original(29, 0, 'look-29/s29/waves.png', 'waves', 'The search for repeating patterns: 18 pictures of all waves, nine pieces in two colours. The wave named as odd thing 2 is too weak to be seen here by eye.', 'Eighteen grey, even squares of fine noise.', E, [LEG], 'first look', photo=True); original(29, 0, 'look-29/s29/randoms.png', 'random', 'Thirty places drawn at random, for comparison.', 'A grid of small colour pictures.', E, [LEG], 'first look', photo=True); original(29, 3, 'look-29/s29/diamond.png', 'diamond', 'The diamond in four colours, during the look. It is only in i. There is no z picture.', 'Three grey pictures below a bright star, the third with a dark diamond, and a black square.', [S_ls('g, r, i, z', *PL[29, 3])], [LEG], 'first look', photo=True)

# ================================================================ look 30
def look30():
    over(30, [(*PL[30, i], str(i)) for i in (1, 2, 3)], 'The circle of look 30, 0.4 degrees wide, on old red photographs. Marked: 1 and 2, two of the three bluest objects, and 3, the reddest.', 'Photograph of a star field with a dashed circle and three yellow marks: 1 at the left, 2 at the upper right, 3 left of the middle.', [F.UK, F.AAO])
    def find():
        R = rd('look-30/s30/raw/ps1_mean.csv'); M = {}; n = 0
        for b in 'grizy': m, e, c = fl(R, b + 'MeanPSFMag'), fl(R, b + 'MeanPSFMagErr'), fl(R, b + 'MeanPSFMagNpt'); ok = (m > 5) & (m < 30) & (e >= 0) & (e < .05) & (c >= 3); M[b] = np.where(ok, m, np.nan); n = n + ok
        base = (n >= 4) & np.isfinite(M['g'] - M['i']); ra, de = fl(R, 'raMean'), fl(R, 'decMean'); o = []
        for j in np.flatnonzero(base): o.append((f'{ra[j]:.5f}', f'{de[j]:.5f}', *(f'{M[b][j]:.3f}' if np.isfinite(M[b][j]) else '' for b in 'grizy'), next((str(k[1]) for k, p in PL.items() if k[0] == 30 and np.hypot((ra[j] - p[0]) * .965, de[j] - p[1]) * 3600 < 1), '')))
        return ['ra_deg', 'dec_deg', 'g_magnitude', 'r_magnitude', 'i_magnitude', 'z_magnitude', 'y_magnitude', 'mark'], o
    t = table(30, '0-colours', find); c1, c2 = t['g_magnitude'] - t['r_magnitude'], t['r_magnitude'] - t['i_magnitude']; mk = np.array(['' if x in ('nan', '') else str(x)[0] for x in map(str, t['mark'])]); print(30, len(c1), 'with g-r and r-i', np.isfinite(c1 + c2).sum(), {m: (round(float(c1[i]), 2), round(float(c2[i]), 2), round(float(c1[i] + c2[i]), 2), int((c1 + c2 < c1[i] + c2[i]).sum())) for i, m in enumerate(mk) if m})
    f, A = panels([240], top=22); a = A[0]; a.plot(c1, c2, '.', color=SOFT, ms=2.2)
    for i in np.flatnonzero(mk != ''): a.plot(c1[i], c2[i], 's', color=GOLD, ms=5); a.text(c1[i] + (.05 if mk[i] != '1' else -.1), c2[i] - .02, mk[i], color=GOLD, weight=700, size=10, va='center')
    a.set_xlim(-.2, 1.9); a.set_ylim(-.15, 2.1); out = int(((c1 < -.2) | (c1 > 1.9) | (c2 < -.15) | (c2 > 2.1)).sum()); a.set_xlabel('Colour g − r (left: blue, right: red)'); a.set_ylabel('Colour r − i'); head(a, 'The three stars are at the ends of the band')
    entry(30, 0, save(f, 30, '0-colours'), f'Two colours of {np.isfinite(c1 + c2).sum():,} stars. Most lie on a bent band. The three odd ones are at its two ends. Our search looked for distance from the usual colour, so ends come out on top.', 'A bent band of points: rising slowly, then steeply upward at the right. Two yellow squares at the lower left end, one near the upper end.', [S_ps1()], ['Pan-STARRS1 Surveys (PS1); full thanks: see the page of credits.'], ['0-colours'], None, f'Stars outside the plot: {out}. The search compared each star with the 300 nearest in colour. At the ends of the band there are no neighbours on one side, so stars there look farther off than they are. None of the three lies clearly beside the band. A star of a strange colour in the middle of the band would be a different kind of find; we saw none.')
    S = table(30, 'stars', lambda: (STAR, [rowstar(i + 1, s, .384 * 2.74, .384 * 1.339) for i, s in enumerate((W1, W2, R3))])); print('   ', [tuple(x) for x in zip(*[S[k] for k in STAR])]); nr_ = table(30, 'near-stars', near)
    for n, nm, file_, cap in ((1, '1-white-star', 'p1', 'Star 1, and its colour and true brightness against 6,000 near stars (points). Gaia finds no measurable distance, so the star is at least this bright (arrow: brighter). A white dwarf lies far below and is excluded.'), (2, '2-white-star', 'p2', 'Star 2, and its colour and true brightness against 6,000 near stars (points). It is so far away that Gaia gives only the faintest allowed value (arrow: brighter). A white dwarf lies far below and is excluded.'), (3, '3-red-star', 'p3', 'Star 3 lies among the red dwarfs: small, cool, near stars (points: 6,000 near stars). Its distance is measured well. A red giant would lie far above. A spectrum is missing.')):
        HH = 22 + 170 + 30 + 220 + 44; f = plt.figure(figsize=(3.2, HH / 100)); q = im(f'look-30/s30/raw/{file_}.jpg').convert('RGB'); w = q.width; h = round(w * 170 / 320); a = photo(f, (0, 22, 320, 170), q.crop((0, (w - h) // 2, w, (w - h) // 2 + h)).resize((960, 510), Image.LANCZOS), 30, 'The star (between the strokes)', (5, '5 arcsec')); mark(a, 0, 0, 2.2, 1.6); a.set_xlim(15, -15)
        b = below(f, HH, 22 + 170 + 30, 220); hrpanel(b, S, (30, n), (-.6, 5), (16, -2), nr_); head(b, 'Colour and true brightness'); b.annotate('', (3.6 - .384 * 1.339, .8 - .384 * 2.74), (3.6, .8), arrowprops=dict(arrowstyle='->', color=CHALK, lw=1.2)); b.text(3.65, .4, 'without dust', size=8.8); b.text(-.5, 15.6, 'white dwarfs', size=8.8, color=SOFT)
        entry(30, n, save(f, 30, nm, True), cap, f'Colour picture with a {["", "pale blue", "blue-white", "yellow"][n]} star between four yellow strokes. Below, a band of points from upper left to lower right; a yellow square lies {"above the lower band, at the upper left" if n < 3 else "on the band at the lower right"}.', [src('MAST at STScI', 'Pan-STARRS DR2, stack pictures y, i, g', '30 arcsec around {} {:+}'.format(*PL[30, n]), url='https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos={}+{}&filter=color&output_size=120'.format(*PL[30, n])), S_gaia((W1, W2, R3)[n - 1]), S_near()], [PS1, GAIA], ['stars', 'near-stars'], 'partly', 'The arrow "without dust" shows how far the star would move at most if the dust were taken away. ' + ('White stars of this brightness are of several kinds: young and heavy, old and in a late stage of life, or made from two stars. The figure cannot tell them apart.' if n < 3 else 'The colours of the survey pictures (y, i, g) are not those the eye would see.'))
    E = [src('MAST at STScI', 'Pan-STARRS DR2, stack pictures', 'field around 91.7855 -15.1970', url='https://ps1images.stsci.edu/cgi-bin/ps1cutouts?pos=91.7855+-15.1970&filter=color&output_size=240')]
    original(30, 0, 'look-30/s30/field6.png', 'field-gap', 'One of the nine pictures of the circle. The white parts are empty: they lie in a third file that the agent did not load.', 'Colour picture of a star field; white areas at the upper right and lower left have no data.', E, [PS1], 'first look', photo=True, size=1000); original(30, 0, 'look-30/s30/extremes1.png', 'extremes', 'The first 15 of the 30 most extreme stars, in two colour mixtures, during the look.', 'Rows of small colour pictures with one star in the middle of each.', E, [PS1], 'first look', photo=True); original(30, 0, 'look-30/s30/randoms.png', 'random', 'Thirty stars drawn at random, for comparison.', 'A grid of small colour pictures with ordinary stars.', E, [PS1], 'first look', photo=True)

LOOKS = {26: look26, 27: look27, 28: look28, 29: look29, 30: look30}
if __name__ == '__main__':
    p = os.path.join(OUT, 'index-26-30.json'); old = json.load(open(p))['figures'] if os.path.exists(p) else []
    if sys.argv[1:] == ['links']:
        F.links(old); [F.busy(e) for e in old]; keep = old
    else:
        want = [int(x) for x in sys.argv[1:]] or sorted(LOOKS)
        for n in want: LOOKS[n]()
        known = {l['url']: l for e in old for l in e.get('source_links', []) if 'answer' in l}
        for e in INDEX:
            for l in e['source_links']: l.update({k: known[l['url']][k] for k in ('answer', 'opened') if l['url'] in known})
            F.busy(e)
        keep = [e for e in old if e['look'] not in want] + INDEX; keep.sort(key=lambda e: (e['look'], e['kind'] == 'original', e['odd']))
    about = json.load(open(os.path.join(F.ROOT, 'site/looks/evidence/index.json')))['about'].replace('figures-06-10.py', 'figures-26-30.py').replace('figures.py', 'figures-26-30.py')
    json.dump(dict(about=about, figures=keep), open(p, 'w'), indent=1, ensure_ascii=False); print(len(keep), 'entries')

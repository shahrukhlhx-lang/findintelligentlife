# Our own check of Codex's main number: how wide is the line of 1976 across, against stars of similar brightness?
import numpy as np
from scipy.optimize import curve_fit
from scipy.ndimage import maximum_filter, map_coordinates
a = np.genfromtxt('outside/second-look/look-03/A-raw.csv', delimiter=','); a = a[~np.isnan(a).all(1)]; print(a.shape); bg = np.median(a); d = a - bg
g = lambda x, A, m, s, c: A*np.exp(-(x-m)**2/2/s**2)+c
def fwhm(y, x, ang):
    t = np.arange(-5, 5.01, .5); p = map_coordinates(d, [y+t*np.sin(ang), x+t*np.cos(ang)], order=1)
    try: q, _ = curve_fit(g, t, p, (p.max(), 0, 1.2, 0)); return abs(q[2])*2.355 if q[0] > 300 and abs(q[1]) < 1.5 else np.nan
    except Exception: return np.nan
ys = np.arange(60, 97); t = (ys-77.5)/20.5; xs = 80.573+11.130*t+1.146*t**2; slope = (11.130+2*1.146*t)/20.5; ang = -np.arctan(slope)
L = np.array([fwhm(y, x, b) for y, x, b in zip(ys, xs, ang)]); peak = np.nanmedian([d[int(y), int(round(x))] for y, x in zip(ys, xs)])
m = (maximum_filter(d, 7) == d) & (d > .5*peak) & (d < 2*peak); S = []
for y, x in zip(*np.where(m)):
    if 8 < y < 181 and 8 < x < 181 and np.min(np.hypot(ys-y, xs-x)) > 8: S.append(fwhm(y, x, np.median(ang)))
S = np.array(S); S = S[~np.isnan(S)]; L = L[~np.isnan(L)]; r = np.random.default_rng(1)
b = [np.median(r.choice(L, len(L)))/np.median(r.choice(S, len(S))) for _ in range(4000)]
sc = 300/190; print('samples: line', len(L), 'stars', len(S)); print(f'width in samples: line {np.median(L):.2f}, stars {np.median(S):.2f}; ratio {np.median(L)/np.median(S):.2f}, 95% {np.percentile(b,2.5):.2f} to {np.percentile(b,97.5):.2f}; stars as narrow as the line: {(S<=np.median(L)).sum()} of {len(S)}')

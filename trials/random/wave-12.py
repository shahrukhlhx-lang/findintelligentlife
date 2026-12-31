"""Look 12: does the fine wave stay at the same place in the sky picture when the picture points change size?
   python trials/random/wave-12.py file.fits ...      (one plane is enough; writes wave-12.txt beside this file)"""
import sys, os, numpy as np
from astropy.io import fits
out = []
for p in sys.argv[1:]:
    h = fits.open(p)[0]; d = np.asarray(h.data, float); s = abs(h.header.get('CDELT1') or h.header['CD1_1']) * 3600
    for k, a in enumerate(d if d.ndim == 3 else [d]):
        ok = np.isfinite(a); a = np.where(ok, a, np.nanmedian(a)); m = np.median(a); q = 1.4826 * np.median(abs(a - m)); a = np.clip(a - m, -3 * q, 3 * q)
        n = min(a.shape); a = a[:n, :n] * np.outer(np.hanning(n), np.hanning(n)); w = abs(np.fft.fftshift(np.fft.fft2(a))) ** 2
        f = np.fft.fftshift(np.fft.fftfreq(n, s)); fx, fy = np.meshgrid(f, f); r = np.hypot(fx, fy)
        b = (r / (r.max() / 150)).astype(int); med = np.array([np.median(w[b == i]) if (b == i).any() else np.nan for i in range(b.max() + 1)]); z = w / med[b]; z[r < .3] = 0; z[(fx < 0) | ((fx == 0) & (fy < 0))] = 0
        top = []
        for _ in range(4):
            i = np.unravel_index(np.argmax(z), z.shape); top.append(f'{1 / r[i]:.3f} arcsec (across {fx[i]:+.3f}, up {fy[i]:+.3f} per arcsec) x{z[i]:.0f}'); z[max(0, i[0] - 6):i[0] + 7, max(0, i[1] - 6):i[1] + 7] = 0
        out.append(f'{os.path.basename(p)} plane {k} points {s:.3f} arcsec, {n} wide: ' + '; '.join(top))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wave-12.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))

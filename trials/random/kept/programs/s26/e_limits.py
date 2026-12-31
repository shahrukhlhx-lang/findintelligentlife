# e_limits.py : numbers for the text: largest shifts, limit on steady motion of the three bright sources, noise peaks expected by chance
import csv,numpy as np
from scipy.stats import norm
from datetime import datetime
R=list(csv.DictReader(open('sources.csv'))); D={r['epoch']:datetime.fromisoformat(r['date']) for r in R}
yr=(D['4']-D['1']).days/365.25; print('years between epoch 1 and 4: %.2f'%yr)
v=[(float(r['sigma_shift']),r['id'],r['epoch']) for r in R if r['sigma_shift']]; print('shifts measured',len(v),'largest (sigma,id,epoch)',sorted(v)[-3:])
for i in sorted({r['id'] for r in R}):
    q={r['epoch']:r for r in R if r['id']==i}
    if not(q['1']['dE_arcsec'] and q['4']['dE_arcsec']): continue
    dx,dy=[float(q['4'][k])-float(q['1'][k]) for k in('dE_arcsec','dN_arcsec')]; s1,s4=float(q['1']['snr']),float(q['4']['snr']); e=np.sqrt((2.7/2/s1)**2+(2.4/2/s4)**2+2*.1**2)
    print(f'src {i}: epoch 4 minus 1: {dx:+.3f} {dy:+.3f} +- {e:.3f} arcsec = {np.hypot(dx,dy)/e:.1f} sigma, {np.hypot(dx,dy)/yr:.3f} +- {e/yr:.3f} arcsec/yr; peak mJy '+' '.join(f"{float(q[k]['peak_mJy']):.2f}+-{float(q[k]['noise_mJy']):.2f}" for k in '1234'))
nb=np.pi*720**2/(1.1331*2.7*2.2); print('beams in circle per epoch %.0f; chance peaks above 5 sigma in 4 epochs (Gaussian noise) %.2f'%(nb,4*nb*norm.sf(5)))

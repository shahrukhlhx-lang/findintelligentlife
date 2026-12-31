# c_numbers.py : shot 13: numbers and one picture of the three odd things
import sys; sys.path[:0]=['../s11']; from pages import lcs; import csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
L=lcs(13); P={r['source_id']:r for r in csv.DictReader(open('picked.csv')) if r['why']!='chance'}; G={r['source_id']:r for r in csv.DictReader(open('gaia.csv'))}; fig,ax=plt.subplots(3,1,figsize=(13,12))
for s,a in zip(('4170921390587193984','4170983757828722944','4170970460608084608'),ax):
    r,g=P[s],G[s]; t,f,e=L[s]; k=e<.1*f; t,f,e=t[k],f[k],e[k]; m=25.6874-2.5*np.log10(f); pl,ep=float(g['parallax']),float(g['parallax_error']); pm=np.hypot(float(g['pmra']),float(g['pmdec'])); v=lambda p:4.74*pm/p
    print(s,r['ra'],r['dec'],'motion %.3f mas/yr (%.3f, %.3f, err %.3f)'%(pm,float(g['pmra']),float(g['pmdec']),float(g['pmra_error'])),'parallax %.3f+-%.3f'%(pl,ep),'speed %.0f (%.0f to %.0f) km/s'%(v(pl),v(pl+ep),v(pl-ep)),'RV',g['radial_velocity'],g['radial_velocity_error'],'ruwe',g['ruwe'],'double peak %',g['ipd_frac_multi_peak'],'class',g['phot_variable_best_class']); print('  n',len(m),'middle %.3f, range %.3f to %.3f, error %.4f'%(np.median(m),m.min(),m.max(),np.median(1.0857*e/f)))
    if s.endswith('4608'): b=m<18.375; print('  bright group',b.sum(),m[b].mean().round(3),m[b].std().round(3),'faint group',(~b).sum(),m[~b].mean().round(3),m[~b].std().round(3),'times bright',t[b].round(1),'pairs <0.3 d that jump',((np.diff(t)<.3)&(b[1:]!=b[:-1])).sum(),'of',(np.diff(t)<.3).sum())
    a.errorbar(t,m,1.0857*e/f,fmt='k.'); a.invert_yaxis(); a.set(xlabel='days since 2010.0',ylabel='Gaia G (mag)',title=f"Gaia DR4 {s} at {r['ra']} {r['dec']}, {v(pl):.0f} km/s across the sky if the distance is right")
plt.tight_layout(); plt.savefig('odd3.png',dpi=60)

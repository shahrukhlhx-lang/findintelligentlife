# j_dist.py : distance and true brightness of the three blue stars over the whole range of the Gaia parallax; reference counts in SIMBAD; VSX
import csv,numpy as np
from net import get
G={r['source_id']:r for r in csv.DictReader(open('raw/gaia.csv'))}
for n,s in((23,'5948552249243427456'),(24,'5948269606056328704'),(25,'5948368081061985536')):
    r=G[s]; p,e,m=float(r['parallax']),float(r['parallax_error']),float(r['phot_g_mean_mag']); pm=np.hypot(float(r['pmra']),float(r['pmdec'])); print(n,f'parallax {p:.2f} +- {e:.2f} mas ({p/e:.1f} sigma), motion {pm:.1f} mas/yr')
    for k in(-3,-1,0,1,3):
        q=p+k*e; print('   %+d sigma:'%k,'no distance' if q<=0 else f'{1/q:.2f} kpc, M_G {m+5*np.log10(q/100):.1f} (dust not removed), sideways speed {4.74*pm/q:.0f} km/s')
    for M in(4.5,10): d=10**((m-M-10)/5); print(f'   if M_G were {M}: {d:.2f} kpc, {4.74*pm*d:.0f} km/s')
for r in csv.DictReader(open('raw/simbad.csv')):
    if any(s in r['main_id'] for s in G): print('SIMBAD',r['main_id'],r['otype'],'references',r['nbref'])
P={p['n']:p for p in csv.DictReader(open('picks.csv'))}
for n in('23','24','25'):
    b=get('https://www.aavso.org/vsx/index.php',f'vsx{n}.json',release='VSX',params=dict(view='api.list',ra=P[n]['ra'],dec=P[n]['dec'],radius='0.003',format='json'),timeout=60); print('VSX',n,b[:300] if b is not None else 'NOT CHECKED')

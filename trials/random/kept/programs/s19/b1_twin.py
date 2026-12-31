# b1_twin.py : odd thing 2: how bright would the star be if Gaia sometimes measures it and its neighbour as one? and the neighbour's own light curve; odd thing 3: brightness change against the 62.97 day clock
import csv,numpy as np
D={r['source_id']:r for r in csv.DictReader(open('raw/gaia_dr3.csv'))}; R={r['source_id']:r for r in csv.DictReader(open('raw/gaia_dr4.csv'))}
a,b=D['4836134794500044544'],D['4836134794498740480']; g=float(a['phot_g_mean_mag']),float(b['phot_g_mean_mag']); print('DR3 G',g,'both together %.2f times the star'%(1+10**(-.4*(g[1]-g[0]))))
print('neighbour in DR4 source table:',[ (k,R[k]['phot_g_mean_mag'],R[k]['phot_g_n_obs']) for k in R if abs(float(R[k]['ra'])-54.73062)<.001 and abs(float(R[k]['dec'])+44.6597)<.001])
z=np.load('raw/lc.npz')
for s in('4836134794500044544','4836134794498740480'): k=z['sid']==int(s); print(s,'measurements',k.sum(),'days',np.round(np.sort(z['t'][k]),1)[:60])
for s in ('4836134721484411008','4836148194796721536','4836152313670481280','4836135000658477184'): r=R[s]; print(s,'ruwe',r['ruwe'][:5],'double peaks in the scans (percent)',r['ipd_frac_multi_peak'],'galaxy',r['classprob_dsc_combmod_galaxy'][:6],'plx',r['parallax'][:5],r['parallax_error'][:4])

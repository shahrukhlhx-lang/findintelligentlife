# h_excess.py : photons of the glow above the background, from the rings in g_glow.txt; colours; spread over time
import numpy as np,re,pathlib
H=pathlib.Path(__file__).parent; L=open(H/'g_glow.txt').read().split('error\n')[1].split('\n'); r=np.array([[float(v) for v in l.split()] for l in L if l])
i=r[:,1]<=200; n,a,nb,ab=r[i,2].sum(),r[i,3].sum(),r[~i,2].sum(),r[~i,3].sum(); ex=n-nb/ab*a; er=np.sqrt(n+nb*(a/ab)**2)
print(f'inside 200": {n:.0f} photons in {a:.1f} sq arcmin; background {nb/ab:.2f} per sq arcmin; excess {ex:.0f} +- {er:.0f} ({ex/er:.1f} sigma)')
e=np.load(H/'field.npz'); x=(e['RA']-131.0582)*np.cos(np.radians(-70.4024))*3600-251; y=(e['DEC']+70.4024)*3600+277; E=e['PI']/1000; T=e['TIME']; k=np.hypot(x,y)<200; m=(np.hypot(x,y)>200)&(np.hypot(x,y)<400)
s=((T-T.min())/14400).round().astype(int); b=(E>.6)&(E<2.3)
print('scans with glow photons',len(set(s[k&b])),'most in one scan',np.bincount(s[k&b]).max(),'of',(k&b).sum()); t=np.median(T[k&b])
for w,g in (('first half of time',T<t),('second half',T>=t)): print(w,(k&b&g).sum(),'inside,',(m&b&g).sum(),'ring 200-400, ratio of densities',round((k&b&g).sum()*3/(m&b&g).sum(),2))

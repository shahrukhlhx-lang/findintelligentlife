# a5_numbers.py : numbers of the odd things of shot 16: distance and speed over the whole range of the parallax, and brightness change of the riser
import csv,numpy as np
R={r['source_id']:r for r in csv.DictReader(open('raw/gaia_dr4.csv'))}; z=np.load('raw/lc.npz')
for s in('3466440105711540608','3466438937480143744','3466441063488454272'):
    r=R[s]; p,e,a,b,ea,eb=[float(r[k]) for k in('parallax','parallax_error','pmra','pmdec','pmra_error','pmdec_error')]; m=np.hypot(a,b); em=np.hypot(a*ea,b*eb)/m
    print(s,'motion %.2f+-%.2f mas/yr'%(m,em),'parallax %.3f+-%.3f'%(p,e))
    for n in(-3,-2,-1,0,1,2,3):
        q=p+n*e; print('   parallax %+d errors: '%n+('distance %.0f pc, speed %.0f km/s, abs G %.1f'%(1000/q,4.74*m/q,float(r['phot_g_mean_mag'])+5*np.log10(q/100)) if q>0 else 'no distance'))
    for D in(100,300,500,1000,2000,5000): print('   at %d pc: %.0f km/s, abs G %.1f'%(D,4.74*m*D/1000,float(r['phot_g_mean_mag'])-5*np.log10(D/10)))
for s in(3466436596722446464,3466443846626785152):
    k=z['sid']==s; t,f,e=z['t'][k],z['f'][k],z['e'][k]; g=np.isfinite(t*f*e); t,f,e=t[g],f[g],e[g]; o=np.argsort(t); t,f,e=t[o],f[o],e[o]; m=np.median(f)
    print(s,'n',len(t),'days %.0f to %.0f'%(t[0],t[-1]),'min %.2f max %.2f of median'%(f.min()/m,f.max()/m),'middle error %.3f'%np.median(e/m)); 
    for a in range(1700,3700,250):
        q=(t>=a)&(t<a+250); 
        if q.sum(): print('   days',a,a+250,'n',q.sum(),'median %.3f'%np.median(f[q]/m),'spread %.3f'%np.std(f[q]/m))

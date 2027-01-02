# The change between the matched nights as measured, not per six years. Written after the result of pair-place-test.py; same pairs, same light.
import runpy,sys,io,contextlib,numpy as np
sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(__import__('pathlib').Path(__file__).parent/'pair-place-test.py'),run_name='x')
for b in('zr','zg'):
    P,t,W,me,ctrl,ns,n=Q['right'](b,'m15'); A=np.array([[float(Q['PL'][b,p][k]) for k in('seeing','airmass','logsky','x','y')] for p in P]); e,l=Q['pairs'](t,A,0); y=Q['clip'](t,np.where(Q['ecl'](t),np.nan,W[:,me]))[0]; m=y[l]-y[e]; r=np.random.default_rng(1); d=(t[l]-t[e])/365.25
    print(b,'pairs',len(e),'different pictures',len(set(e)|set(l)),'different nights',len(set(np.floor(t[np.r_[e,l]]))),'as measured %.4f +- %.4f'%(m.mean(),m[r.integers(0,len(m),(4000,len(m)))].mean(1).std()),'mean years %.2f median %.2f'%(d.mean(),np.median(d)),'pairs later fainter',int((m>0).sum()))

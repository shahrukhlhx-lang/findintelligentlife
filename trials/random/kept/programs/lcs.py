import sys; sys.path.insert(0,'./data/random')
from c import *; import glob; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def lcs(sh):
    L={}
    for p in glob.glob(f'random/s{sh}/lc_*.npz'):
        z=np.load(p); o=np.argsort(z['sid'],kind='stable'); s=z['sid'][o]; c=np.flatnonzero(np.diff(s))+1
        for i in np.split(o,c):
            t,f,e=z['t'][i],z['f'][i],z['e'][i]; k=np.isfinite(t)&np.isfinite(f)&np.isfinite(e)&(f>0)
            j=np.argsort(t[k]); L[str(z['sid'][i[0]])]=(t[k][j],f[k][j],e[k][j])
    return L
def stat(t,f,e):
    m=np.median(f); r=f/m-1; mad=1.4826*np.median(np.abs(r)); 
    n=len(t); h=n//2; A=np.polyfit((t-t.mean())/1000,r,1)[0] if n>5 else np.nan
    return dict(n=n,mad=mad,err=np.median(e/m),slope=A,lo=r.min(),hi=r.max(),step=np.median(r[-n//4:])-np.median(r[:n//4]) if n>8 else np.nan, vn=np.sum(np.diff(r)**2)/np.sum((r-r.mean())**2) if n>5 else np.nan)

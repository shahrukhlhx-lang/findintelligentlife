import sys; sys.path.insert(0,'./data/random')
from lcs import *; from scipy.spatial import cKDTree
d=load('random/s4/g.csv'); L=lcs(4); ix={s:i for i,s in enumerate(d['source_id'])}
r=list(csv.DictReader(open('random/s4/z.csv'))); z={k:np.array([float(x[k] or 'nan') for x in r]) for k in('ra','dec','ngoodobsrel','medianmag','medmagerr','magrms','minmag','maxmag')}; fc=np.array([x['filtercode'] for x in r])
C=np.cos(np.radians(15.885)); X=lambda a,b:np.c_[(a-139.5519)*C*3600,(b+15.885)*3600]
rows=[]; G=d['phot_g_mean_mag']; full=X(d['ra'],d['dec']); T=cKDTree(full); nb=np.array([len(q)-1 for q in T.query_ball_point(full,5)])
out={}
for b in('zg','zr'):
    m=(fc==b)&(z['ngoodobsrel']>40); t=cKDTree(X(z['ra'][m],z['dec'][m])); D,I=t.query(full); ok=D<1.2
    v={k:np.where(ok,z[k][m][np.minimum(I,m.sum()-1)],np.nan) for k in z}; out[b]=v
def run(x,y,n=60):
    o=np.argsort(np.where(np.isfinite(x+y),x,99)); k=np.isfinite(x+y).sum(); o=o[:k]; res=np.full(len(x),np.nan)
    for j,q in enumerate(o): w=o[max(0,j-n):j+n+1]; md=np.median(y[w]); res[q]=(y[q]-md)/(1.48*np.median(abs(y[w]-md))+1e-9)
    return res
gm=np.full(len(G),np.nan); st=np.full(len(G),np.nan)
for s,q in L.items():
    if len(q[0])>15: S=stat(*q); gm[ix[s]]=S['mad']; st[ix[s]]=S['step']
eg=run(G,np.log10(gm)); er=run(out['zr']['medianmag'],np.log10(out['zr']['magrms'])); ezg=run(out['zg']['medianmag'],np.log10(out['zg']['magrms']))
col=d['bp_rp']; resid=run(col,out['zr']['medianmag']-d['phot_rp_mean_mag']) ; resg=run(col,out['zg']['medianmag']-d['phot_bp_mean_mag'])
print('curves',len(L),'matched zr',np.isfinite(out['zr']['ra']).sum(),'both scatter',np.isfinite(eg+er).sum(),'compared mags',np.isfinite(resid).sum())
def pr(o,t):
    print('==',t)
    for i in o: print(f"{d['source_id'][i]} {d['ra'][i]:.5f} {d['dec'][i]:+.5f} G{G[i]:.2f} c{col[i]:.2f} | Gmad{gm[i]:.4f} ({eg[i]:+.1f}) step{st[i]:+.3f} | zr rms{out['zr']['magrms'][i]:.3f} ({er[i]:+.1f}) zg({ezg[i]:+.1f}) | dr{resid[i]:+.1f} dg{resg[i]:+.1f} r{out['zr']['medianmag'][i]:.2f} g{out['zg']['medianmag'][i]:.2f} n{out['zr']['ngoodobsrel'][i]:.0f} nb{nb[i]} ruwe{d['ruwe'][i]:.1f} mp{d['ipd_frac_multi_peak'][i]:.0f} pm{np.hypot(d['pmra'][i],d['pmdec'][i]):.0f} plx{d['parallax'][i]:.1f} {d['phot_variable_best_class'][i]}")
bright=(G<18.5)
sel=lambda y,m:np.array([i for i in np.argsort(-np.where(m,np.nan_to_num(y,nan=-99),-99))[:14]])
A={}
A['Gaia varies, ZTF quiet']=sel(eg,(er<1.5)&(ezg<1.5)&(nb==0)); A['ZTF varies in both, Gaia quiet']=sel(np.minimum(er,ezg),(eg<1.5)&(nb==0)&(G<18.8))
A['both vary']=sel(np.minimum(eg,np.maximum(er,ezg)),nb==0)
A['mag disagree']=sel(np.minimum(abs(resid),abs(resg)),(nb==0)&(G<19)); 
for k,o in A.items(): pr(o,k)
m=(nb==0)&(G<18.5)&~np.isfinite(out['zr']['ra'])&~np.isfinite(out['zg']['ra']); print('Gaia bright without ZTF',m.sum()); pr(np.flatnonzero(m)[:12],'no ztf')
f,a=plt.subplots(1,3,figsize=(21,7)); a[0].plot(eg,er,'.',ms=3); a[0].set_xscale('symlog');a[0].set_yscale('symlog');a[0].set_xlabel('Gaia excess scatter');a[0].set_ylabel('ZTF r excess'); a[1].plot(col,out['zr']['medianmag']-d['phot_rp_mean_mag'],'.',ms=3); a[1].set_ylim(-1,2.5); a[2].plot(resid,resg,'.',ms=3);a[2].set_xscale('symlog');a[2].set_yscale('symlog'); plt.tight_layout(); plt.savefig('random/s4/cmp.png',dpi=50)
f,a=plt.subplots(6,7,figsize=(28,18))
for x,i in zip(a.ravel(),[i for k in list(A)[:3] for i in A[k]]):
    s=d['source_id'][i]
    if s in L: t,fl,e=L[s]; q=np.median(fl); x.errorbar(t,fl/q,e/q,fmt='.',ms=4,lw=.5)
    x.set_title(f"{d['ra'][i]:.4f} {d['dec'][i]:.4f} G{G[i]:.1f}",fontsize=9)
plt.tight_layout(); plt.savefig('random/s4/lc.png',dpi=48)

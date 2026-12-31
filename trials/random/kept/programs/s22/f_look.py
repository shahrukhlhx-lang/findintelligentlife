# f_look.py : the four kinds of "too regular" for every usable object. Output table.csv, printed extremes, pictures pic_*.png
import numpy as np,csv,pathlib; from astropy.timeseries import LombScargle; from scipy.stats import chi2,t as stt; from scipy.spatial import cKDTree
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=pathlib.Path(__file__).parent; rng=np.random.default_rng(22); S={int(r['source_id']):r for r in csv.DictReader(open(H/'stars.csv'))}; z=np.load(H/'lc.npz')
v=lambda r,k:float(r[k]) if r[k] not in ('','nan','None') else np.nan
ids=list(S); xy=np.array([(v(S[i],'ra')*np.cos(np.radians(8.2451))*3600,v(S[i],'dec')*3600) for i in ids]); nn=dict(zip(ids,cKDTree(xy).query(xy,k=2)[0][:,1]))
L={}; why=dict(ruwe=0,neighbour=0,few=0,nolc=0)
for i in ids:
    r=v(S[i],'ruwe')
    if not r<=1.4: why['ruwe']+=1; continue
    if nn[i]<.5: why['neighbour']+=1; continue
    k=(z['sid']==i); 
    if not k.any(): why['nolc']+=1; continue
    t,f,e=[z[q][k].astype(float) for q in 'tfe']; g=np.isfinite(t+f+e)&(f>0)&(e>0); t,f,e=t[g],f[g],e[g]; o=np.argsort(t); t,f,e=[q[o].astype(float) for q in (t,f,e)]
    m=np.median(f); mad=max(1.4826*np.median(abs(f-m)),np.median(e)); g=abs(f-m)<8*mad; 
    if len(t)<15: why['few']+=1; continue
    L[i]=(t,f/m,e/m,g)
n=len(L); print('in circle',len(ids),'thrown out',why,'usable',n)
rows=[]
for i,(t,f,e,g) in L.items():
    T,F,E=t[g],f[g],e[g]; w=1/E**2; mu=(w*F).sum()/w.sum(); c=(((F-mu)/E)**2).sum(); N=len(F); s=max(1,np.sqrt(c/(N-1)))
    A=np.vstack([np.ones(N),(T-T.mean())/365.25]).T; C=np.linalg.inv(A.T@(A*w[:,None])); b=C@(A.T@(w*F)); cr=(((F-A@b)/E)**2).sum()
    ls=LombScargle(T,F,E*s); fr=np.arange(.001,20,1/(T.max()-T.min())/5); p=ls.power(fr); j=p.argmax(); fap=ls.false_alarm_probability(p[j],method='baluev',minimum_frequency=.001,maximum_frequency=20)
    rows.append(dict(id=i,ra=round(v(S[i],'ra'),5),dec=round(v(S[i],'dec'),5),G=round(v(S[i],'phot_g_mean_mag'),2),n=len(t),cut=int((~g).sum()),scatter_pct=round(100*F.std(),3),err_pct=round(100*np.median(E),3),chi2r=round(c/(N-1),3),p_quiet=chi2.cdf(c,N-1),slope_pct_yr=round(100*b[1],3),slope_sig=round(b[1]/np.sqrt(C[1,1])/s,1),chi2r_line=round(cr/(N-2),3),period=1/fr[j],power=round(p[j],3),fap=float(fap)))
with open(H/'table.csv','w',newline='') as o: w=csv.DictWriter(o,rows[0].keys()); w.writeheader(); w.writerows(rows)
R={k:np.array([r[k] for r in rows]) for k in rows[0]}; bad=lambda P:any(abs(P/q-1)<.02 for q in (31.4,15.6,8.14))
def show(name,o): print(name); [print('  ',{k:(f'{x:.7g}' if isinstance(x,float) else x) for k,x in rows[j].items()}) for j in o]; return list(o)
ex=[]; ok=np.array([not bad(P) for P in R['period']]); print('thrown out for camera rhythms',(~ok).sum())
ex+=show('a clock (chance*stars < 1e-3 needs fap < %.1e)'%(1e-3/n),[j for j in np.argsort(R['fap']) if ok[j]][:6])
ex+=show('b too quiet',np.argsort(R['p_quiet'])[:6]); q=np.where(R['chi2r_line']<1.3,abs(R['slope_sig']),0); ex+=show('c too straight',np.argsort(-q)[:6]); print('median chi2r by brightness',[(a,round(float(np.median(R['chi2r'][(R['G']>=a)&(R['G']<a+2)])),2),int(((R['G']>=a)&(R['G']<a+2)).sum())) for a in range(9,21,2)])
# d twins: common passages within 0.002 d
K=list(L); D=[(L[i][0][L[i][3]],((L[i][1]-1)/1)[L[i][3]]) for i in K]; tw=[]; pairs=0
for a in range(n):
    for b in range(a+1,n):
        ta,fa=D[a]; tb,fb=D[b]; j=np.searchsorted(tb,ta); j=np.clip(j,1,len(tb)-1); j=np.where(abs(tb[j]-ta)<abs(tb[j-1]-ta),j,j-1); m=abs(tb[j]-ta)<.002
        if m.sum()<15: continue
        ra=np.argsort(np.argsort(fa[m])); rb=np.argsort(np.argsort(fb[j[m]])); c=np.corrcoef(ra,rb)[0,1]; M=m.sum(); pairs+=1; tw.append((stt.sf(c*np.sqrt((M-2)/max(1-c*c,1e-9)),M-2),c,M,a,b))
tw.sort(); print('d twins, pairs',pairs,'need p <',1e-3/max(pairs,1)); 
for p,c,M,a,b in tw[:8]: print('  p %.1e rank corr %.2f common %d'%(p,c,M),K[a],K[b],'G',rows[a]['G'],rows[b]['G'],'apart arcsec',round(float(np.hypot(*(xy[ids.index(K[a])]-xy[ids.index(K[b])]))),1))
rd=sorted(rng.choice(n,30,replace=False)); 
def draw(js,name,cols,ttl):
    r=-(-len(js)//cols); fig,ax=plt.subplots(r,cols,figsize=(5*cols,3*r)); 
    for a,j in zip(ax.ravel(),js):
        t,f,e,g=L[rows[j]['id']]; a.errorbar(t,f,e,fmt='k.',ms=4,lw=.6); a.set_title(f"{rows[j]['ra']} {rows[j]['dec']} G {rows[j]['G']}",fontsize=9); a.set_xlabel('DR4 time, days',fontsize=8); a.set_ylabel('G flux / median',fontsize=8)
    fig.suptitle(ttl); plt.tight_layout(); plt.savefig(H/name,dpi=50); plt.close()
draw(rd,'pic_random30.png',6,'shot 22, Gaia DR4, 30 random stars'); draw(ex[6:],'pic_quiet_straight.png',4,'shot 22: rows 1-2 too quiet, rows 2-3 too straight')
fig,ax=plt.subplots(6,2,figsize=(14,20))
for a,j in zip(ax,ex[:6]):
    t,f,e,g=L[rows[j]['id']]; P=rows[j]['period']; a[0].errorbar(t,f,e,fmt='k.'); a[1].errorbar(np.r_[t/P%1,t/P%1+1],np.r_[f,f],np.r_[e,e],fmt='k.'); a[0].set_title(f"{rows[j]['ra']} {rows[j]['dec']} G {rows[j]['G']}"); a[1].set_title(f"folded on {P:.6g} d, chance {rows[j]['fap']:.1e}"); a[0].set_xlabel('DR4 time, days'); a[1].set_xlabel('phase'); a[0].set_ylabel('G flux / median')
plt.tight_layout(); plt.savefig(H/'pic_clocks.png',dpi=50)

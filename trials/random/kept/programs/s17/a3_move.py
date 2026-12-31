# a3_move.py : place and brightness of each star in 12 ZTF exposures against the neighbours; compares with Gaia; seed 17. Makes a3.png, stars.csv, pick.json
import json,csv,numpy as np; from astropy.io import fits; from scipy.spatial import cKDTree; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
RA,DE=129.5285,34.7125; E=json.load(open('epochs.json')); C=[]
def pl(r,d): return np.c_[(r-RA)*np.cos(np.radians(d))*3600,(d-DE)*3600]
for e in E:
    h=fits.open(e['file']); d=h[1].data; zp=h[0].header.get('MAGZP',h[1].header.get('MAGZP',26.2)); C.append((pl(d['ra'],d['dec']),d['mag']+zp,d['sigmag'].astype(float),d['flags'],d['chi'],d['sharp'])); e['zp']=float(zp)
T=np.array([e['jd'] for e in E]); yr=(T-T.mean())/365.25; ref=int(np.argmax([len(c[0]) for c in C])); print('reference exposure',ref,'zero points',[round(e['zp'],2) for e in E])
# all places: join lists into one
X=C[ref][0]; M=[(X,)]; allp=X.copy()
for c in C:
    dd,_=cKDTree(allp).query(c[0]); allp=np.r_[allp,c[0][dd>1.8]]
n=len(allp); P=np.full((n,len(C),2),np.nan); G=np.full((n,len(C)),np.nan); SG=G.copy()
for k,c in enumerate(C):
    dd,j=cKDTree(c[0]).query(allp); g=dd<1.8; P[g,k]=c[0][j[g]]; G[g,k]=c[1][j[g]]; SG[g,k]=c[2][j[g]]
cnt=np.isfinite(G).sum(1); med=np.nanmedian(P,axis=1); 
good=(cnt>=9)&(np.nanmedian(G,axis=1)<18.5)&(np.nanmedian(G,axis=1)>14)
for it in range(3):
    for k in range(len(C)):
        q=good&np.isfinite(G[:,k]); A=np.c_[np.ones(q.sum()),P[q,k],P[q,k]**2,P[q,k,0]*P[q,k,1]]; D=med[q]-P[q,k]; w=np.hypot(*D.T)<.5
        S=np.linalg.lstsq(A[w],D[w],rcond=None)[0]; a=np.isfinite(G[:,k]); P[a,k]+=np.c_[np.ones(a.sum()),P[a,k],P[a,k]**2,P[a,k,0]*P[a,k,1]]@S
        G[:,k]+=np.median(np.nanmedian(G[q],axis=1)-G[q,k])
    med=np.nanmedian(P,axis=1)
mg=np.nanmedian(G,axis=1); r=np.hypot(*med.T); S=(cnt>=9)&(r<720)&(mg<19.5)&(mg>13.5); I=np.flatnonzero(S); print('places',n,'in circle',(r<720).sum(),'judged',len(I))
V=np.full((n,2),np.nan); eV=V.copy(); rms=V.copy(); dm=np.full(n,np.nan); 
for i in I:
    a=np.isfinite(G[i]); 
    for x in(0,1):
        y=P[i,a,x]; A=np.c_[np.ones(a.sum()),yr[a]]; s=np.linalg.lstsq(A,y,rcond=None)[0]; V[i,x]=s[1]; rms[i,x]=np.sqrt(np.sum((y-A@s)**2)/(a.sum()-2))
    if a[:4].sum()>1 and a[-4:].sum()>1: dm[i]=np.nanmedian(G[i,-4:])-np.nanmedian(G[i,:4])
sx=np.sqrt(np.sum(np.where(np.isfinite(G),yr,0)**2,1)); ty=np.array([np.median(rms[I][abs(mg[I]-m)<.6]) for m in mg[I]]); eV[I]=np.maximum(rms[I],ty[:,None])/sx[I,None]; nb=np.nanmedian(V[I],axis=0); print('neighbours median motion',nb*1000,'mas/yr, usual error by brightness',[(m,round(1000*float(np.median(eV[I][abs(mg[I]-m)<.5])),1)) for m in(14,16,18,19)])
sm=np.array([1.4826*np.nanmedian(abs(dm[I][abs(mg[I]-m)<.6]-np.nanmedian(dm[I][abs(mg[I]-m)<.6]))) for m in mg[I]]); sg=np.nanmedian(SG,axis=1)
g=list(csv.DictReader(open('raw/gaia_dr3.csv'))); f=lambda k:np.array([float(q[k]) if q[k] else np.nan for q in g]); gp=pl(f('ra')+np.nan_to_num(f('pmra'))*6/3.6e6/np.cos(np.radians(DE)),f('dec')+np.nan_to_num(f('pmdec'))*6/3.6e6); gn=cKDTree(gp).query(gp,k=2)[0][:,1]; dd,j=cKDTree(gp).query(med[I]); gpm=np.c_[f('pmra'),f('pmdec')]/1000; ru=f('ruwe'); gmed=np.nanmedian(gpm,axis=0)
rows=[]
for a,i in enumerate(I):
    m=dd[a]<1.5; q=j[a]; bad=bool(m and ((not ru[q]<=1.4 and np.isfinite(ru[q])) or gn[q]<.5)); gm=gpm[q] if m else (np.nan,np.nan); s=np.hypot(*((V[i]-nb)/eV[i])); dg=np.hypot((V[i,0]-nb[0]-(gm[0]-gmed[0]))/eV[i,0],(V[i,1]-nb[1]-(gm[1]-gmed[1]))/eV[i,1])
    rows.append(dict(i=int(i),ra=RA+med[i,0]/3600/np.cos(np.radians(DE+med[i,1]/3600)),dec=DE+med[i,1]/3600,r=mg[i],n=int(cnt[i]),pmra=1000*(V[i,0]-nb[0]),pmdec=1000*(V[i,1]-nb[1]),epm=1000*eV[i].mean(),score=s,gaia=g[q]['source_id'] if m else '',gpmra=1000*gm[0],gpmdec=1000*gm[1],diff=dg,dm=dm[i],dmscore=abs(dm[i]-np.nanmedian(dm[I]))/np.hypot(sm[a],sg[i]*.7),bad=bad,G=g[q]['phot_g_mean_mag'][:5] if m else '',col=g[q]['bp_rp'][:4] if m else ''))
csv.DictWriter(open('stars.csv','w',newline=''),rows[0]).writeheader(); w=csv.DictWriter(open('stars.csv','a',newline=''),rows[0]); w.writerows(rows)
ok=[q for q in rows if not q['bad']]; print('kept',len(ok),'thrown out by Gaia rules',len(rows)-len(ok),'without Gaia',sum(not q['gaia'] for q in ok))
def sh(t,L): print(t); [print('  '+' '.join(f'{k}={v:.5f}' if k in('ra','dec') else f'{k}={v:.2f}' if isinstance(v,float) else f'{k}={v}' for k,v in q.items())) for q in L]
A=sorted(ok,key=lambda q:-q['score'])[:10]; B=sorted(ok,key=lambda q:-np.nan_to_num(q['diff']))[:10]; D=sorted(ok,key=lambda q:-np.nan_to_num(q['dmscore']))[:10]; Z=[ok[k] for k in np.random.default_rng(17).choice(len(ok),30,replace=False)]
sh('MOTION',A); sh('DIFFERENT FROM GAIA',B); sh('BRIGHTNESS',D); sh('RANDOM',Z)
O=[i for i in np.flatnonzero((cnt<=2)&(r<720)&(mg<19.5))]; print('PASSING POINTS',len(O)); O.sort(key=lambda i:mg[i]); ps=[]
for i in O[:12]:
    k=np.flatnonzero(np.isfinite(G[i])); near=np.sort(np.hypot(*(med[(cnt>=9)]-med[i]).T))[0]; ps.append((RA+med[i,0]/3600/np.cos(np.radians(DE)),DE+med[i,1]/3600,mg[i],[int(x) for x in k])); print('  %.5f %.5f r %.2f in exposures %s nearest steady star %.1f arcsec'%(*ps[-1],near))
json.dump(dict(motion=A,diff=B,bright=D,random=Z,passing=ps),open('pick.json','w'),default=float)
fig,a=plt.subplots(1,4,figsize=(28,7)); v=lambda k:np.array([q[k] for q in ok],float)
a[0].errorbar(v('pmra'),v('pmdec'),v('epm'),v('epm'),fmt='k.',lw=.3,ms=3); a[0].set_xlabel('ZTF motion RA (mas/yr)'); a[0].set_ylabel('ZTF motion Dec (mas/yr)'); a[0].set_title('ZTF motion against the neighbours, 2018-2026')
a[1].plot(v('gpmra'),v('pmra'),'r.',v('gpmdec'),v('pmdec'),'b.',ms=3); a[1].plot([-80,80],[-80,80],'k-',lw=.5); a[1].set_xlabel('Gaia DR3 motion (mas/yr)'); a[1].set_ylabel('ZTF motion (mas/yr)'); a[1].set_title('red RA, blue Dec')
a[2].plot(v('r'),v('dm'),'k.',ms=3); a[2].set_ylim(1,-1); a[2].set_xlabel('r (mag)'); a[2].set_ylabel('last year minus first year (mag)'); a[2].set_title('brightness change')
a[3].quiver((v('ra')-RA)*np.cos(np.radians(DE))*3600,(v('dec')-DE)*3600,v('pmra'),v('pmdec'),scale=1200,width=.002); a[3].invert_xaxis(); a[3].set_xlabel('RA offset (arcsec, east left)'); a[3].set_ylabel('Dec offset (arcsec)'); a[3].set_title('map of ZTF motions'); plt.tight_layout(); plt.savefig('a3.png',dpi=60)
np.savez('curves.npz',P=P,G=G,T=T)

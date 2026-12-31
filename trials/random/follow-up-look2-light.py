# star 3 of look 2: light. ZTF (kept file of look 2), Gaia DR4 G (store), NEOWISE (kept), at the ATLAS period and others; slow wave by colour; ten neighbours in ZTF
import runpy,pathlib,numpy as np,pickle,csv,io
D=pathlib.Path(__file__).parent; V=runpy.run_path(str(D/'follow-up-look2-velocity.py'),run_name='x'); gls=V['gls']; H=V['H']; N=V['G']['N']; get=N['get']; rng=np.random.default_rng(3)
P_AT=1.998524
def ztf(b):
    o={}
    for r in csv.DictReader(io.StringIO(b)): 
        if int(r['catflags'])==0: o.setdefault((r['oid'],r['filtercode']),[]).append([float(r[k]) for k in('mjd','mag','magerr','ra','dec')])
    return {k:np.array(sorted(v)) for k,v in o.items() if len(v)>60}
Z=ztf(open(N['ROOT']/'data/random/s2/z_43.6029.csv').read())
d=pickle.load(open(H/'look2_EpochPhotometry.pkl','rb')); g=np.isfinite(d['g_flux']+d['g_obs_time']); T=np.array(d['g_obs_time'])[g]; F=np.array(d['g_flux'])[g]; E=np.array(d['g_flux_error'])[g]; o=np.argsort(T); T,F,E=T[o],F[o],E[o]
C={'Gaia G':(T+55197,-2.5*np.log10(F/np.median(F)),np.maximum(1.0857*E/F,.002))}
for (oid,f),v in Z.items(): 
    k='ZTF '+f[1]; a=(v[:,0],v[:,1]-np.median(v[:,1]),np.maximum(v[:,2],.008)); C[k]=tuple(np.r_[C[k][i],a[i]] for i in(0,1,2)) if k in C else a; print(k,oid,len(v))
def slow(t,y,w=60): return np.array([np.median(y[abs(t-x)<w]) for x in t])  # running middle over 120 days
def amp(t,y,e,P): 
    x=2*np.pi*t/P; A=np.c_[np.ones(len(t)),np.sin(x),np.cos(x)]/e[:,None]; c,*_=np.linalg.lstsq(A,y/e,rcond=None); s=np.sqrt(np.diag(np.linalg.inv(A.T@A)))*np.sqrt((((y/e)-A@c)**2).mean()); return np.hypot(*c[1:]),s[1:].mean()
if __name__=='__main__':
    print('\nhalf swing in magnitudes at fixed periods, slow wave taken out (running middle, 120 days)')
    for n,(t,y,e) in C.items():
        k=abs(y-np.median(y))<.3; t,y,e=t[k],y[k],e[k]; q=y-slow(t,y); print(n,len(t),'scatter',round(y.std(),4),'after slow',round(q.std(),4),*[f'P {P}: {amp(t,q,e,P)[0]:.4f} +- {amp(t,q,e,P)[1]:.4f}' for P in (P_AT,P_AT/2,2.7097,5.4194,1.35485)])
        f=np.arange(.02,2.2,1/np.ptp(t)/5); p=gls(t,q,e,f)[:,0]; o=np.argsort(-p); s=[]
        for i in o:
            if all(abs(f[i]-x)>.004 for x in s): s.append(f[i])
            if len(s)==6: break
        m=np.array([gls(t,q[rng.permutation(len(q))],e,f)[:,0].max() for _ in range(200 if len(t)>300 else 1000)]); print('   strongest',[(round(1/x,4),round(float(p[np.argmin(abs(f-x))]),3)) for x in s],'shuffles as strong',(m>=p.max()).sum(),'of',len(m))
    print('\nslow wave: yearly middle (July to June), magnitudes against the middle of all')
    for n,(t,y,e) in C.items():
        Y=np.floor((t-57204)/365.25).astype(int)+2015; print(n,{int(u):round(float(np.median(y[Y==u])),3) for u in np.unique(Y) if (Y==u).sum()>4})
    # colours of the slow wave: ZTF half-year steps, r and i against g
    b={}
    for n in ('ZTF g','ZTF r','ZTF i','Gaia G'):
        if n in C: t,y,e=C[n]; q=np.floor(t/45).astype(int); b[n]={u:np.median(y[q==u]) for u in np.unique(q) if (q==u).sum()>3}
    for n in b:
        if n!='ZTF g': c=[u for u in b[n] if u in b['ZTF g']]; X=np.array([b['ZTF g'][u] for u in c]); W=np.array([b[n][u] for u in c]); s=W.std()/X.std() if len(c)>2 else np.nan; print('45-day middles',n,'against g:',len(c),'steps, correlation',round(float(np.corrcoef(X,W)[0,1]),2),'ratio of swing',round(float(s),2))
    # NEOWISE
    R=[r for r in csv.DictReader(open(N['ROOT']/'data/random/s2/n.csv')) if abs(float(r['ra'])-43.6029)<.0006 and abs(float(r['dec'])-36.8483)<.0006]; t=np.array([float(r['mjd']) for r in R]); y=np.array([float(r['w1mpro']) for r in R]); q=np.round(t/182.6); print('NEOWISE W1',len(R),[(int(np.median(t[q==u])),round(float(np.median(y[q==u])),3)) for u in np.unique(q)])
    # neighbours
    a=get('https://irsa.ipac.caltech.edu/TAP/sync','ztf_neigh.csv',dict(FORMAT='csv',QUERY="SELECT oid,ra,dec,filtercode,ngoodobs,medianmag,magrms FROM ztf_objects_dr24 WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',43.6029,36.8483,0.12))=1 AND ngoodobs>=300 AND medianmag BETWEEN 12.7 AND 14.8 AND filtercode='zg'"))
    L=sorted(csv.DictReader(io.StringIO(a.decode())),key=lambda r:abs(float(r['medianmag'])-13.8)); print(len(L),'neighbours in green'); L=[r for r in L if np.hypot((float(r['ra'])-43.6029)*.8,float(r['dec'])-36.8483)*3600>5][:10]
    me=b['ZTF g']; r_=[]
    for r in L:
        x=get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',f"ztf_n_{r['oid']}.csv",dict(ID=r['oid'],FORMAT='CSV',BAD_CATFLAGS_MASK=32768)); v=list(ztf(x.decode()).values())[0]; q=np.floor(v[:,0]/45).astype(int); w={u:np.median(v[q==u,1]) for u in np.unique(q) if (q==u).sum()>3}; c=[u for u in w if u in me]; X=np.array([me[u] for u in c]); W=np.array([w[u] for u in c]); print(r['oid'],r['medianmag'],'steps',len(c),'swing (scatter of 45-day middles)',round(W.std(),4),'star itself',round(X.std(),4),'correlation',round(float(np.corrcoef(X,W)[0,1]),2))

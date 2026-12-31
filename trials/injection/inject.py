"""inject.py <look> run | test <n> : puts made-up signals into the saved data of one look, one at a time, and runs the look's own search again (plan.md).
run  : fast copy of the search (recalculates only what a signal can change); first compared with the saved lists; writes look-NN-places.csv
run <signal> : only that signal (look 19 is run in two parts, because no run may last above 30 minutes)
test : the same for n places (test <n> <first place> <strength steps up>), but with the look's own UNCHANGED program in a folder of its own (WORK), and compares hit or not
Start from the project folder: data/random/env/bin/python trials/injection/inject.py 13 run . No network. WORK is a folder filled by setup.sh."""
import sys,csv,os,io,json,shutil,subprocess,pathlib,warnings,numpy as np; warnings.filterwarnings('ignore')
H=pathlib.Path(__file__).resolve().parent; D=H.parents[1]/'data/random'; WORK=pathlib.Path(os.environ.get('WORK','/tmp/inj')); SEED=20261231
fl=lambda x:float(x) if x not in('','null','None','nan') else np.nan
rd=lambda p:list(csv.DictReader(open(p)))
def orig(d,prog,out='o.txt'):
    r=subprocess.run(['nice','-n','19',sys.executable,prog],cwd=WORK/d,capture_output=True,text=True); assert r.returncode==0,r.stderr[-800:]; (WORK/d/out).write_text(r.stdout); return r.stdout

class L13:
    signals={'motion':[3,6,12,25,50,100,200]}; unit='mas per year'
    def __init__(s):
        from scipy.spatial import cKDTree; s.T=cKDTree; s.R=rd(D/'s13/gaia.csv'); g={k:np.array([fl(r[k]) for r in s.R]) for k in 'ra dec pmra pmdec ruwe parallax parallax_error pmra_error'.split()}; s.g=g
        x=(g['ra']-271.2712)*np.cos(np.radians(-7.8492))*3600; y=(g['dec']+7.8492)*3600; X=np.c_[x,y]; nn=cKDTree(X).query(X,k=2)[0][:,1]; ok=(g['ruwe']<=1.4)&(nn>.5)&np.isfinite(g['pmra']); s.I=np.flatnonzero(ok); s.inv={i:j for j,i in enumerate(s.I)}; s.Y=X[s.I]; s.j=cKDTree(s.Y).query(s.Y,k=51)[1][:,1:]; s.po=(g['parallax']/g['parallax_error'])[s.I]
        s.base=s.lists(g['pmra'],g['pmdec']); A1,A2,Q,z,v=s.base; sid=lambda a:[s.R[s.I[i]]['source_id'] for i in a]; P=rd(D/'s13/picked.csv')
        s.same=all(sid(a)==[r['source_id'] for r in P if r['why']==w] for a,w in((A1,'motion'),(A2,'speed'),(dict.fromkeys(sum(Q,())),'pair')))
        s.pool=[i for i in range(len(s.R)) if s.inv.get(i) not in set(A1)|set(A2)|set(sum(Q,()))]
    def lists(s,pa,pd):
        V=np.c_[pa,pd][s.I]; N=V[s.j]; m=np.median(N,1); sp=1.4826*np.median(abs(N-m[:,None]),1); z=np.hypot(*((V-m)/sp).T); v=np.where(s.po>5,4.74*np.hypot(*V.T)/s.g['parallax'][s.I],np.nan)
        A1=np.argsort(-z)[:20]; A2=np.argsort(-np.nan_to_num(v,nan=-1))[:10]; F=np.flatnonzero(z>5); Q=[(F[p],F[q]) for p,q in s.T(s.Y[F]).query_pairs(60) if np.hypot(*(V[F[p]]-V[F[q]]))<1]; return A1,A2,Q,z,v
    def shape(s,sig,i,rng): return dict(angle=rng.uniform(0,2*np.pi))
    def mod(s,i,x,p): pa,pd=s.g['pmra'].copy(),s.g['pmdec'].copy(); pa[i]+=x*np.sin(p['angle']); pd[i]+=x*np.cos(p['angle']); return pa,pd
    def ev(s,sig,i,x,p):
        k=s.inv.get(i)
        if k is None: return 0,0,0,0,''
        A1,A2,Q,z,v=s.lists(*s.mod(i,x,p)); return s.judge(k,A1,A2,Q,z[k],v[k])
    def judge(s,k,A1,A2,Q,z,v):
        a,b,c=k in A1 and z>5,k in A2 and v>400,k in sum(Q,()); lim=z>5 or v>400; op=k in A1 or k in A2 or c; return 1,int(lim),int(op),int((a and k in A1[:3]) or (b and k in A2[:3])),f'z {z:.1f} v {v:.0f}'
    def original(s,sig,i,x,p):
        pa,pd=s.mod(i,x,p); R=[dict(r) for r in s.R]
        if np.isfinite(pa[i]): R[i]['pmra'],R[i]['pmdec']=repr(float(pa[i])),repr(float(pd[i]))
        w=csv.DictWriter(open(WORK/'s13/gaia.csv','w'),R[0]); w.writeheader(); w.writerows(R); del w; orig('s13','b_motion.py'); P=rd(WORK/'s13/picked.csv'); d=R[i]['source_id']; q={w:[r for r in P if r['why']==w] for w in('motion','speed','pair')}; f=lambda w:[r['source_id'] for r in q[w]]
        r=[r for w in q for r in q[w] if r['source_id']==d]
        if not r: return 0
        z,v=fl(r[0]['z']),fl(r[0]['speed_kms']); return int(z>5 or v>400)

class L30:
    signals={'one_colour':[.02,.05,.1,.2,.3,.5,1,2]}; unit='magnitudes'
    def __init__(s):
        s.R=rd(D/'s30/raw/ps1_mean.csv'); f=lambda k:np.array([fl(r[k]) for r in s.R]); s.m={b:f(b+'MeanPSFMag') for b in'grizy'}; s.e={b:f(b+'MeanPSFMagErr') for b in'grizy'}; s.n={b:f(b+'MeanPSFMagNpt') for b in'grizy'}
        base,q,S,top,fill,blue,red=s.lists(s.m); P=rd(D/'s30/picks.csv'); s.same=[s.R[i]['objID'] for i in top+fill+blue+red]==[r['objID'] for r in P if r['kind']!='random'] and all(abs(S[i]-float(r['sum']))<.051 for i,r in zip(top+fill,P)); s.pool=[i for i in range(len(s.R)) if i not in set(top+fill+blue+red)]
    def lists(s,m):
        M,E={},{}
        for b in'grizy': ok=(m[b]>5)&(m[b]<30)&(s.e[b]>=0)&(s.e[b]<.05)&(s.n[b]>=3); M[b]=np.where(ok,m[b],np.nan); E[b]=np.where(ok,np.hypot(s.e[b],.01),np.nan)
        n=sum(np.isfinite(M[b]).astype(int) for b in'grizy'); gi=M['g']-M['i']; base=(n>=4)&np.isfinite(gi)&(m['r']<=20.5); o=np.where(base)[0]; o=o[np.argsort(gi[o])]; D_=[]
        st=np.clip(np.arange(len(o))-150,0,len(o)-301)
        for a,b in('gr','ri','iz','zy'):
            c=M[a]-M[b]; W=np.lib.stride_tricks.sliding_window_view(c[o],301); mm=np.nanmedian(W,1); ss=1.4826*np.nanmedian(abs(W-mm[:,None]),1); d=np.full(len(m['g']),np.nan); d[o]=(c[o]-mm[st])/np.maximum(np.maximum(np.hypot(E[a][o],E[b][o]),ss[st]),1e-3); D_.append(d)
        Z=np.nan_to_num(np.abs(np.array(D_))); q=base&(((Z>4).sum(0)>=2)|(Z.max(0)>10)); S=np.where(base,Z.sum(0),0); od=[int(i) for i in np.argsort(-S) if base[i]]; top=[i for i in od if q[i]][:20]; fill=[i for i in od if i not in top][:20-len(top)]; blue=[int(i) for i in o if i not in top+fill][:5]; red=[int(i) for i in o[::-1] if i not in top+fill][:5]; return base,q,S,top,fill,blue,red
    def shape(s,sig,i,rng): return dict(band='grizy'[rng.integers(5)])
    def ev(s,sig,i,x,p):
        m=dict(s.m); m[p['band']]=m[p['band']].copy(); m[p['band']][i]-=x; base,q,S,top,fill,blue,red=s.lists(m); return int(base[i]),int(q[i]),int(i in top+fill+blue+red),int(i in top[:3]),f'sum {S[i]:.1f}'
    def original(s,sig,i,x,p):
        R=[dict(r) for r in s.R]; k=p['band']+'MeanPSFMag'; R[i][k]=repr(float(s.m[p['band']][i]-x)) if R[i][k] else ''; w=csv.DictWriter(open(WORK/'s30/raw/ps1_mean.csv','w'),R[0]); w.writeheader(); w.writerows(R); del w; orig('s30','b_pick.py'); return int(any(r['objID']==R[i]['objID'] and r['kind']=='distance' for r in rd(WORK/'s30/picks.csv')))

class L22:
    signals={'wave':[.3,1,2,5,10,20,40],'flash':[3,10,30,100,300,1000]}; unit='percent of the light'
    def __init__(s):
        from scipy.spatial import cKDTree; s.S=rd(D/'s22/stars.csv'); s.z=dict(np.load(D/'s22/lc.npz')); s.T={r['id']:r for r in rd(D/'s22/table.csv')}; v=lambda k:np.array([fl(r[k]) for r in s.S]); X=np.c_[v('ra')*np.cos(np.radians(8.2451))*3600,v('dec')*3600]; nn=cKDTree(X).query(X,k=2)[0][:,1]; s.ok=(v('ruwe')<=1.4)&~(nn<.5); s.n=len(s.T)
        s.ids=[r['source_id'] for r in s.S]; s.same=True; s.fap={k:float(r['fap']) for k,r in s.T.items()}; bad=lambda P:any(abs(P/q-1)<.02 for q in(31.4,15.6,8.14)); s.bad=bad; s.lst=sorted((k for k in s.T if not bad(float(s.T[k]['period']))),key=lambda k:s.fap[k]); txt=(D/'s22/f_look.txt').read_text().split('a clock')[1].split('b too quiet')[0]
        for i,k in enumerate(s.ids):
            r=s.one(i,s.z['f']); 
            if (r is None)!=(k not in s.T) or (r and not np.isclose(r[0],s.fap[k],rtol=1e-6)): s.same=False
        s.top=s.lst[:6]; s.same&=all(k in txt for k in s.top); s.pool=[i for i,k in enumerate(s.ids) if k not in s.top]
    def one(s,i,F_):
        from astropy.timeseries import LombScargle
        if not s.ok[i]: return None
        k=s.z['sid']==int(s.ids[i])
        if not k.any(): return None
        t,f,e=[q[k].astype(float) for q in(s.z['t'],F_,s.z['e'])]; g=np.isfinite(t+f+e)&(f>0)&(e>0); t,f,e=t[g],f[g],e[g]; o=np.argsort(t); t,f,e=t[o],f[o],e[o]; m=np.median(f); mad=max(1.4826*np.median(abs(f-m)),np.median(e)); g=abs(f-m)<8*mad
        if len(t)<15: return None
        T,F,E=t[g],f[g]/m,e[g]/m; w=1/E**2; mu=(w*F).sum()/w.sum(); c=(((F-mu)/E)**2).sum(); N=len(F); q=max(1,np.sqrt(c/(N-1))); ls=LombScargle(T,F,E*q); fr=np.arange(.001,20,1/(T.max()-T.min())/5); p=ls.power(fr); j=p.argmax(); return float(ls.false_alarm_probability(p[j],method='baluev',minimum_frequency=.001,maximum_frequency=20)),1/fr[j],int((~g).sum())
    def shape(s,sig,i,rng): return dict(period=float(np.exp(rng.uniform(np.log(.2),np.log(200)))),phase=rng.uniform())
    def mod(s,sig,i,x,p):
        k=s.z['sid']==int(s.ids[i]); ph=(s.z['t'][k]/p['period']+p['phase'])%1; h=1+x/100*np.sin(2*np.pi*ph) if sig=='wave' else 1+x/100*(ph<.05); F=s.z['f'].copy(); F[k]=(F[k]*h).astype(F.dtype); return F
    def ev(s,sig,i,x,p):
        r=s.one(i,s.mod(sig,i,x,p)); k=s.ids[i]
        if r is None: return 0,0,0,0,''
        rank=sum(s.fap[q]<r[0] for q in s.lst if q!=k); op=(not s.bad(r[1])) and rank<6; return 1,int(r[0]*s.n<1e-3 and not s.bad(r[1])),int(op),int(op and rank<3),f"true {p['period']:.4g} found {r[1]:.4g} right {int(abs(r[1]/p['period']-1)<.01)} cut {r[2]}"
    def original(s,sig,i,x,p):
        z=dict(s.z); z['f']=s.mod(sig,i,x,p); np.savez_compressed(WORK/'s22/lc.npz',**z); o=orig('s22','f_look.py').split('a clock')[1].split('b too quiet')[0]; q=[l for l in o.splitlines() if s.ids[i] in l]; return int(bool(q) and float(q[0].split("'fap': '")[1].split("'")[0])<1e-3/s.n)

class L19:
    signals={'dips':[1,2,5,10,20,40,60,90],'fading':[.5,1,2,5,10,20,40,60]}; unit='percent of the light'
    def __init__(s):
        from scipy.spatial import cKDTree; s.R=rd(D/'s19/raw/gaia_dr4.csv'); F=lambda c:np.array([fl(r[c]) for r in s.R]); X=np.c_[(F('ra')-54.6027)*np.cos(np.radians(-44.5419))*3600,(F('dec')+44.5419)*3600]; nn=cKDTree(X).query(X,k=2)[0][:,1]; ru=F('ruwe'); s.G=F('phot_g_mean_mag'); s.ok=~((np.isfinite(ru)&(ru>1.4))|(nn<.5)); s.z=dict(np.load(D/'s19/raw/lc.npz')); s.sid=[int(r['source_id']) for r in s.R]
        s.t0,s.t1=np.nanmin(s.z['t']),np.nanmax(s.z['t']); T=rd(D/'s19/shapes.csv'); s.A=[]
        for r in T: i=int(r['i']); s.A.append(dict(i=i,G=s.G[i],lc=s.lc(i,s.z['f']),power=float(r['power']),period=float(r['period']),raw=r))
        for a in s.A: s.basic(a)
        s.usual(s.A); [s.shapes(a) for a in s.A]; s.same=all(np.isclose(a[k],float(a['raw'][k]),rtol=1e-9) for a in s.A for k in('mad','usual','scatter','smooth','skew','far','low','high','step')) and len(s.A)==sum(s.ok[i] and len(s.lc(i,s.z['f'])[0])>=15 for i in range(len(s.R)))
        for a in s.A[::40]: s.same&=bool(np.isclose(s.rhythm(a),float(a['raw']['power'])))
        s.pos={a['i']:n for n,a in enumerate(s.A)}; s.op=set(s.opened(s.A)); s.nop=len(s.op); have=set(s.z['sid'].tolist()); txt=(D/'s19/a1.txt').read_text(); s.same&=f'different stars in the six lists {s.nop}' in txt and all(str(s.sid[i]) in txt.split('RANDOM')[0] for i in s.op); s.pool=[i for i in range(len(s.R)) if i not in s.op and s.sid[i] in have]
    def lc(s,i,F_): k=s.z['sid']==s.sid[i]; t,f,e=s.z['t'][k],F_[k],s.z['e'][k]; g=np.isfinite(t*f*e)&(f>0); j=np.argsort(t[g]); return t[g][j],f[g][j],e[g][j]
    def basic(s,a): t,f,e=a['lc']; m=np.median(f); a['mad']=1.4826*np.median(abs(f/m-1))
    def usual(s,A,only=None):
        g=np.array([a['G'] for a in A]); m=np.array([a['mad'] for a in A])
        for a in A: k=abs(g-a['G'])<.4; k=k if k.sum()>8 else np.argsort(abs(g-a['G']))[:9]; a['usual']=float(np.median(m[k]))
    def shapes(s,a):
        t,f,e=a['lc']; M=np.median(f); q=f/M-1; sg=np.hypot(e/M,a['usual']*.6); u=q/sg; h=(t.min()+t.max())/2; a['scatter']=a['mad']/a['usual']; a['smooth']=float(np.sum(np.diff(q)**2)/np.sum((q-q.mean())**2)); d=u-np.median(u); a['skew']=float(np.mean(d**3)/np.mean(d**2)**1.5); a['far']=int((abs(u)>5).sum()); a['low']=int((u<-5).sum()); a['high']=int((u>5).sum()); w=1/sg**2; b=t<h; a['step']=float(abs(np.average(q[b],weights=w[b])-np.average(q[~b],weights=w[~b]))/np.sqrt(1/w[b].sum()+1/w[~b].sum())) if b.any() and (~b).any() else 0.; a['n']=len(t)
    def rhythm(s,a):
        from astropy.timeseries import LombScargle
        t,f,e=a['lc']; M=np.median(f); q=f/M-1; sg=np.hypot(e/M,a['usual']*.6); fr=np.linspace(1/1000,20,400000); P=LombScargle(t,np.clip(q,np.median(q)-8*a['mad'],np.median(q)+8*a['mad']),sg).power(fr)
        for per in(31.4,15.6,8.14): P[abs(fr*per-1)<.02]=0
        return float(P.max())
    K=dict(scatter=lambda a:-a['scatter'],smooth=lambda a:a['smooth'],dips=lambda a:(-a['low'],a['skew']),flares=lambda a:(-a['high'],-a['skew']),step=lambda a:-a['step'],rhythm=lambda a:-a['power']*(a['n']-3)/(1.0001-a['power']))
    def opened(s,A,n=8): s.per={k:[a['i'] for a in sorted(A,key=f)[:n]] for k,f in s.K.items()}; return [i for v in s.per.values() for i in v]
    def shape(s,sig,i,rng): return dict(mid=[float(c) for c in rng.uniform(s.t0,s.t1,3)])
    def mod(s,sig,i,x,p):
        k=s.z['sid']==s.sid[i]; t=s.z['t'][k]; h=1-x/100*(np.min([abs(t-c) for c in p['mid']],0)<15) if sig=='dips' else 1-x/100*(t-s.t0)/(s.t1-s.t0); F=s.z['f'].copy(); F[k]=(F[k]*h).astype(F.dtype); return F
    def ev(s,sig,i,x,p):
        if i not in s.pos: return 0,0,0,0,''
        B=[dict(a) for a in s.A]; b=B[s.pos[i]]; b['lc']=s.lc(i,s.mod(sig,i,x,p)); s.basic(b); old=[a['usual'] for a in B]; s.usual(B); [s.shapes(a) for a,o in zip(B,old) if a is b or a['usual']!=o]; lim=b['far']>=3 or b['step']>5; op=i in s.opened(B); st=any(i in v[:3] for v in s.per.values()); re=''
        if lim and not st: b['power']=s.rhythm(b); op=i in s.opened(B); st=any(i in v[:3] for v in s.per.values())   # the slow rhythm search is done only where it can change a hit or a strict hit
        elif not lim: re=' rhythm not recalculated'
        return 1,int(lim),int(op),int(st),f"far {b['far']} step {b['step']:.1f} lists {'+'.join(k for k,v in s.per.items() if i in v)}{re}"
    def original(s,sig,i,x,p):
        z=dict(s.z); z['f']=s.mod(sig,i,x,p); np.savez_compressed(WORK/'s19/raw/lc.npz',**z); o=orig('s19','a1_shapes.py').split('RANDOM')[0]; q=[l for l in o.splitlines() if str(s.sid[i]) in l]
        if not q: return 0
        r=[r for r in rd(WORK/'s19/shapes.csv') if int(r['i'])==i][0]; return int(int(r['far'])>=3 or float(r['step'])>5)

class L24:
    signals={'extra_light':[5,10,20,30,50,100,200]}; unit='percent of the expected light'; DET=('D2','D3','D4','D6')
    def __init__(s):
        src=(D/'s24/e_measure.py').read_text(); head=src.split("g=np.arange(-9,10)")[0].replace("H=pathlib.Path(__file__).resolve().parent","H=pathlib.Path(%r)"%str(D/'s24')); ns={}; exec(head,ns); s.ns=ns   # the first part of the look's own program: star list, rules, bad pictures points
        from astropy.io import fits; from astropy.wcs import WCS; A,ra,de,M,W,LF,use,xy,w1=[ns[k] for k in 'A ra de M W LF use xy w1'.split()]; s.use,s.M=use,M; g=np.arange(-9,10); s.GX,s.GY=np.meshgrid(g,g); s.om=(6.15/206265)**2*1e12; s.im=[]
        for r in csv.DictReader(open(D/'s24/cuts.csv')):
            if not r['file']: continue
            b=(D/'s24'/r['file']).read_bytes(); h=fits.open(io.BytesIO(b+b'\0'*4000000),ignore_missing_end=True); hd=h[1].header; I=h[1].data.astype(float); FL=h[2].data; cx,cy,wv=ns['wave'](r['det']); px,py=WCS(hd,key=' ').all_world2pix(ra,de,0); ny,nx=I.shape; bad=(FL&ns['BAD'])!=0; I[bad&~np.isfinite(I)]=np.nan; q=dict(det=r['det'],file=r['file'],st={},px=px,py=py); lam=np.full(len(A),np.nan)
            for i in range(len(A)):
                x0,y0=int(round(px[i])),int(round(py[i]))
                if not(9<=x0<nx-9 and 9<=y0<ny-9): continue
                sl=(slice(y0-9,y0+10),slice(x0-9,x0+10)); v=s.ph(I[sl],bad[sl],x0-px[i],y0-py[i])
                if v is None: continue
                lam[i]=float(wv((py[i]+cy-hd['CRPIX2'],px[i]+cx-hd['CRPIX1'])))
                if use[i]: q['st'][i]=(I[sl].copy(),bad[sl].copy(),x0-px[i],y0-py[i],v)
            l=np.nanmedian(lam); q['ex']=np.array([np.interp(np.log(l),np.log(W),LF[:,i]) if np.isfinite(LF[:,i]).all() else np.nan for i in range(len(A))])+np.log(1e6); q['zero'],q['meas']=s.fit(q); s.im.append(q)
        s.rows={d:s.sum(d) for d in s.DET}; T=rd(D/'s24/stars.csv'); mine={(i,d):(r[1],r[2],r[0]) for d in s.DET for i,r in s.rows[d].items()}; s.same=len(T)==len(mine) and all(abs(mine[int(r['star']),r['det']][0]-float(r['diff']))<.00051 and mine[int(r['star']),r['det']][2]==r['kind'] for r in T); o=s.order(s.rows); a=[]; [a.append(int(r['star'])) for r in T if r['kind'] and int(r['star']) not in a]; s.same&=o==a
        s.pool=[(int(i),d) for i in np.flatnonzero(np.isfinite(M).all(0)&(w1>7)&(w1<13.5)&(np.hypot(*xy.T)<720)) if i not in a for d in s.DET]
    def ph(s,S,bad,dx,dy):
        q=np.hypot(s.GX+dx,s.GY+dy); a=q<2.5; rg=(q>5)&(q<8)&np.isfinite(S)&~bad
        if bad[a].any() or not np.isfinite(S[a]).all() or rg.sum()<40: return None
        m=np.median(S[rg]); sd=1.4826*np.median(abs(S[rg]-m)); return (S[a]-m).sum()*s.om,sd*np.sqrt(a.sum()*(1+a.sum()/rg.sum()*1.57))*s.om
    def fit(s,q,ch=None):
        n=len(s.use); out,er=np.full(n,np.nan),np.full(n,np.nan)
        for i,v in q['st'].items(): out[i],er[i]=v[4]
        if ch: out[ch[0]],er[ch[0]]=ch[1]
        j=s.M[0]-s.M[2]; k=s.use&(out>10*er); y=np.log(out)-q['ex']; t=k.copy()
        for _ in range(6): p=np.polyfit(j[t],y[t],1); r=y-np.polyval(p,j); sg=1.4826*np.median(abs(r[t])); t=k&(abs(r)<3*sg)
        z=np.exp(np.polyval(p,j)); return z,{i:(round(out[i]),round(er[i]),round(np.exp(q['ex'][i])*z[i])) for i in q['st']}
    def sum(s,d,meas=None):
        S={}; [S.setdefault(i,[]).append(v) for m in (meas or [q['meas'] for q in s.im if q['det']==d]) for i,v in m.items()]; R={}
        for i,v in S.items():
            f,e,x=np.array(v,float).T; k=f/x-1; m=np.median(k); u=1.2533*k.std(ddof=1)/np.sqrt(len(k)) if len(k)>2 else np.nan; u=max(u,np.median(e/x)*1.25/np.sqrt(len(k))) if u==u else u; miss=((x>10*e)&(f<3*e)).sum(); a=len(v)>=5 and abs(m)>.25 and abs(m)>6*u; R[i]=(('a' if a else '')+('b' if miss>=3 else ''),m,u,len(v))
        return R
    def order(s,rows): L=sorted(((-len(r[0]),-abs(round(r[1],3)),i,d) for d in rows for i,r in rows[d].items() if r[0]),key=lambda t:t[:2]); return list(dict.fromkeys(int(t[2]) for t in L))
    def shape(s,sig,h,rng): return {}
    def spot(s,GX,GY,dx,dy):
        from scipy.special import erf; g=1.2/2.3548*2**.5; f=lambda u:.5*(erf((u+.5)/g)-erf((u-.5)/g)); return f(GX+dx)*f(GY+dy)
    def ev(s,sig,h,x,p):
        i,d=h
        if not s.use[i]: return 0,0,0,0,'not alone'
        if i not in s.rows[d] or s.rows[d][i][3]<5: return 0,0,0,0,'fewer than 5 good pictures'
        ms=[]
        for q in s.im:
            if q['det']!=d: continue
            if i not in q['st']: ms.append(q['meas']); continue
            S,bad,dx,dy,_=q['st'][i]; amp=x/100*np.exp(q['ex'][i])*q['zero'][i]/s.om; ms.append(s.fit(q,(i,s.ph(S+amp*s.spot(s.GX,s.GY,dx,dy),bad,dx,dy)))[1])
        rows=dict(s.rows); rows[d]=s.sum(d,ms); o=s.order(rows); r=rows[d][i]; a='a' in r[0]; return 1,int(a),int(i in o[:6]),int(i in o[:3]),f'diff {r[1]:.3f} err {r[2]:.3f} n {r[3]}'
    def original(s,sig,h,x,p):
        from astropy.io import fits; i,d=h
        for q in s.im:
            b=bytearray((D/'s24'/q['file']).read_bytes()); 
            if q['det']==d and np.isfinite(q['ex'][i]):
                hh=fits.open(io.BytesIO(bytes(b)+b'\0'*4000000),ignore_missing_end=True); off=hh[1].fileinfo()['datLoc']; a=hh[1].data; assert a.dtype==np.dtype('>f4'); ny,nx=a.shape; Y,X=np.mgrid[0:ny,0:nx]; amp=x/100*np.exp(q['ex'][i])*q['zero'][i]/s.om; n=(a.astype(float)+amp*s.spot(X,Y,-q['px'][i],-q['py'][i])).astype('>f4').tobytes(); b[off:off+len(n)]=n[:len(b)-off]
            (WORK/'s24'/q['file']).write_bytes(b)
        orig('s24','e_measure.py'); T=rd(WORK/'s24/stars.csv'); a=[]; [a.append(int(r['star'])) for r in T if r['kind'] and int(r['star']) not in a]; return int(i in a[:6] and any(int(r['star'])==i and r['det']==d and 'a' in r['kind'] for r in T))

if __name__=='__main__':
    n=int(sys.argv[1]); s={13:L13,19:L19,22:L22,24:L24,30:L30}[n](); print('look',n,'untouched data: fast copy gives the same lists as the look:',bool(s.same),'; pool',len(s.pool),flush=True); assert s.same
    rng=np.random.default_rng(SEED+n); pl=[s.pool[k] for k in rng.choice(len(s.pool),300,replace=False)]; sh={g:[s.shape(g,h,rng) for h in pl] for g in s.signals}
    hit=lambda r:int(r[0] and r[1] and r[2])
    if sys.argv[2]=='run':
        only=sys.argv[3] if len(sys.argv)>3 else ''
        with open(H/f"look-{n}-places{'-'+only if only else ''}.csv",'w',newline='') as o:
            w=csv.writer(o); w.writerow('look,signal,strength,unit,place,good_data,passes_limit,opened,first_three,hit,strict_hit,note,shape'.split(','))
            for g,X in s.signals.items():
                if only and g!=only: continue
                for x in X:
                    t=[0]*4
                    for h,p in zip(pl,sh[g]):
                        r=s.ev(g,h,x,p); a=hit(r); b=int(a and r[3]); w.writerow([n,g,x,s.unit,'/'.join(map(str,h)) if isinstance(h,tuple) else h,*r[:4],a,b,r[4],json.dumps(p)]); t=[t[0]+r[0],t[1]+a,t[2]+b,t[3]+r[2]]
                    print(g,x,'good data',t[0],'hits',t[1],'strict',t[2],'opened',t[3],flush=True)
    else:
        m=int(sys.argv[3]); a0=int(sys.argv[4]) if len(sys.argv)>4 else 0; up=int(sys.argv[5]) if len(sys.argv)>5 else 0; G=[(g,X[min(len(X)-1,len(X)//2-1+(k//len(s.signals))%2+up)],k) for k in range(a0,a0+m) for g,X in list(s.signals.items())[k%len(s.signals):][:1]]; bad=0; good=[k for k,h in enumerate(pl) if s.ev(G[0][0],h,G[0][1],sh[G[0][0]][k])[0]]
        for g,x,k in G: k=good[k]; a=hit(s.ev(g,pl[k],x,sh[g][k])); b=s.original(g,pl[k],x,sh[g][k]); bad+=a!=b; print(g,x,'place',pl[k],'fast copy',a,'own program',b,'' if a==b else 'DIFFERENT',flush=True)
        print('different',bad,'of',m)

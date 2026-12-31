# The main test after the change of pair-atlas-plan.md of 1 January 2027. Without words: trial on the comparison stars, our files are not opened. "--ours": the test, run once.
import runpy,pathlib,csv,sys,collections,datetime,numpy as np
D=pathlib.Path(__file__).parent; T_=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); X,C,ME,P,T0,PH1,PH2,season,mids=[T_[k] for k in('X','C','ME','P','T0','PH1','PH2','season','mids')]
O=D.parents[1]/'data/candidates/pair/atlas'; BAD={'5683296301698391040','5683367941752992768','5683367946048568960','5683372374159367936','5683373031289840256'}; S=[r for r in csv.DictReader(open(D/'pair-atlas-stars.csv')) if r['source_id'] not in BAD]; ME_=S[0]['source_id']; YS=list(range(2018,2025))
mjd=lambda y,m,d:(datetime.date(y,m,d)-datetime.date(1858,11,17)).days
WIN={y:(mjd(y,10 if y==2018 else 11,1),mjd(y+1,*{2018:(6,30),2021:(5,31)}.get(y,(3,31)))+1) for y in YS}
def ecl(m): ph=((m-T0)/P)%1; d=lambda c:abs((ph-c+.5)%1-.5); return (d(PH1-.016)<.075)|(d(PH2+.0045)<.050)
def files(i): # short pieces, or one whole file that reaches the end of the last window
    w=O/(i+'.txt'); last=float(w.read_text().split('\n')[-2].split()[0]) if w.exists() else 0; q=[]
    for y in YS:
        f=O/f'{i}_{y}.txt'
        if f.exists(): q.append(f)
        elif last>WIN[y][1]: q.append(w)
        else: return None
    return list(dict.fromkeys(q))
def nights(i,flt='o'):
    q=collections.defaultdict(set)
    for f in files(i):
        L=f.read_text().splitlines()
        if not L: continue
        h=L[0].lstrip('#').split()
        for l in L[1:]:
            r=dict(zip(h,l.split())); g=lambda k:float(r[k]); m=g('MJD'); s=r['Obs'][:2]
            if r['F']!=flt or int(r['err'])!=0 or not any(a<=m<b for a,b in WIN.values()): continue
            if 0<g('dm')<.1 and g('m')>0 and g('mag5sig')>18 and g('Sky')>17 and -1<g('apfit')<-.1 and 1.6<g('maj')<5 and 1.6<g('min')<5 and 100<g('x')<10460 and 100<g('y')<10460: q[(s,int(np.floor(m+(.5 if s in('03','04') else 0))))].add((m,g('m')))
    a=[(*np.median(list(v),0),k[0]) for k,v in q.items()]; t=np.array([x[0] for x in a]); y=np.array([x[1] for x in a]); s=np.array([x[2] for x in a])
    if i==ME_: k=~ecl(t); t,y,s=t[k],y[k],s[k]
    return t,y,s
def solve(d,drop=None):
    t,y,s=d; u=season(t); tel=[x for x in np.unique(s) if x!=drop and sum(((s==x)&(u==q)).sum()>=3 for q in YS)>=2]; k=np.isin(s,tel); Y=[q for q in YS if (k&(u==q)).sum()>=10]; k&=np.isin(u,Y)
    if len(Y)<6 or 2018 not in Y or 2024 not in Y: return None
    has={x:{q for q in Y if ((s==x)&(u==q)).sum()>=3} for x in tel}; seen={tel[0]}; more=True
    while more: new={x for x in tel if x not in seen and any(has[x]&has[z] for z in seen)}; seen|=new; more=bool(new)
    if len(seen)<len(tel): return None
    A=np.c_[np.array([s[k]==x for x in tel]).T.astype(float),np.array([u[k]==q for q in Y[1:]]).T.astype(float)]; v=y[k]; w=np.ones(len(v))
    for _ in range(30):
        b=np.linalg.lstsq(A*w[:,None],v*w,rcond=None)[0]; r=v-A@b; e=1.4826*np.median(abs(r))+1e-4; w=np.sqrt(np.minimum(1,1.5*e/np.maximum(abs(r),1e-9)))
    return dict(zip(Y,np.r_[0,b[len(tel):]])),tel
def slope(Y,v): return np.polyfit(Y,v,1)[0]*6
def lerr(Y,v):
    Y=np.array(Y); v=np.array(v); q=np.polyfit(Y,v,1); r=v-np.polyval(q,Y); n=len(Y); a=6*np.sqrt((r**2).sum()/(n-2)/((Y-Y.mean())**2).sum()); j=np.array([slope(np.delete(Y,i),np.delete(v,i)) for i in range(n)]); return max(a,np.sqrt((n-1)/n*((j-j.mean())**2).sum()))
def middle(R,Y): M=np.array([[r[q] for q in Y] for r in R]); M-=M.mean(1)[:,None]; return np.median(M,0),M
def study(d,others,drop=None): # others: solved comparison stars
    a=solve(d,drop)
    if a is None: return None
    v,tel=a; Y=[q for q in v if sum(q in r for r in others)>=.8*len(others)]; th=[r for r in others if set(Y)<=set(r)]
    if len(Y)<6 or len(th)<10: return None
    E,M=middle(th,Y); y=np.array([v[q] for q in Y])-E; L=np.array([slope(Y,m-E) for m in M]); return slope(Y,y),lerr(Y,y),1.4826*np.median(abs(L-np.median(L))),L,Y,y-y[0],tel
def full(d,others):
    a=study(d,others)
    if a is None: return None
    out={}
    for x in a[6]:
        o=[solve(z,x) for z in RAW if z is not d]; o=[q[0] for q in o if q]; b=study(d,o,x) if len(o)>=10 else None; out[x]=None if b is None else (b[0],max(b[1],b[2]))
    v=np.array([q[0] for q in out.values() if q]); tel=np.sqrt((len(v)-1)/len(v)*((v-v.mean())**2).sum()) if len(v)>1 else 0; 
    t,y,s=d; u=season(t); B=[] # nights redrawn within each telescope and season
    for _ in range(300):
        k=np.concatenate([rng.choice(g,len(g)) for g in (np.flatnonzero((s==x)&(u==q)) for x in np.unique(s) for q in np.unique(u)) if len(g)]); b=solve((t[k],y[k],s[k]))
        if b and set(a[4])<=set(b[0]): B.append(slope(a[4],[b[0][q] for q in a[4]]))
    bo=1.4826*np.median(abs(np.array(B)-np.median(B))); return a[0],max(a[1],a[2],tel,bo),(a[1],a[2],tel,bo),a[3],a[4],a[5],out
rng=np.random.default_rng(5); flt='c' if '--c' in sys.argv else 'o'; ids=[r['source_id'] for r in S[1:] if files(r['source_id'])]; RAW=[nights(i,flt) for i in ids]; SOL=[solve(d) for d in RAW]; keep=[i for i,s in enumerate(SOL) if s]; print('filter',flt,'comparison stars complete',len(ids),'usable',len(keep)); ids=[ids[i] for i in keep]; RAW=[RAW[i] for i in keep]; SOL=[SOL[i][0] for i in keep]
if __name__=='__main__':
    if len(ids)<11: sys.exit('too few comparison stars for any trial')
    for m in (0,.05,.10):
        Z=[]
        for i,d in enumerate(RAW):
            t,y,s=d; k=~ecl(t); RAW[i]=e=(t[k],(y+m*(t-58500)/365.25/6)[k],s[k]); z=full(e,[SOL[j] for j in range(len(ids)) if j!=i]); RAW[i]=d
            if z: Z.append(z)
        print(f'planted {m}: stars {len(Z)}, middle {np.median([z[0] for z in Z]):+.3f}, spread {1.4826*np.median(abs(np.array([z[0] for z in Z])-np.median([z[0] for z in Z]))):.3f}, middle error {np.median([z[1] for z in Z]):.3f}, above 5: {sum(z[0]>5*z[1] for z in Z)}, above 3: {sum(z[0]>3*z[1] for z in Z)}, largest {np.sort([abs(z[0]) for z in Z])[::-1][:3].round(3)}')
    if '--ours' in sys.argv:
        if files(ME_) is None: sys.exit('our star is not complete')
        d=nights(ME_,flt); u=season(d[0]); print('\nOURS nights for each telescope and season',{str(x):[int(((d[2]==x)&(u==q)).sum()) for q in YS] for x in np.unique(d[2])}); z=full(d,SOL)
        if z is None: print('RESULT: TOO ROUGH (seasons or telescopes missing)'); sys.exit()
        D_,E,p,L,Y,v,out=z; n=int((abs(L)>=abs(D_)).sum()); print('seasons',Y,'ours minus theirs',v.round(3)); print(f'D = {D_:+.3f} +- {E:.3f} ({D_/E:.1f} times); parts: line, comparison stars, telescope, nights redrawn {np.round(p,3)}; comparison stars as much {n} of {len(L)}; their largest {np.sort(abs(L))[::-1][:3].round(3)}'); print('without one telescope',{str(k):None if q is None else (round(float(q[0]),3),round(float(q[1]),3)) for k,q in out.items()})
        r=X[ME['r']]; o=~T_['ecl'](T_['phase'](r[:,0])); zm=mids(r[o,1],r[o,2]); zs=[mids(X[c['oid_r']][:,1],X[c['oid_r']][:,2]) for c in C if c['oid_r'] in X]; F,M=middle([q for q in zs if set(Y)<=set(q)],Y); w=np.array([zm[q] for q in Y])-F; Z_=slope(Y,w); Ze=max(lerr(Y,w),1.4826*np.median(abs(np.array([slope(Y,m-F) for m in M])))); q=abs(D_-Z_)/np.hypot(E,Ze); print(f'Z (ZTF red, same seasons) = {Z_:.3f} +- {Ze:.3f}; apart {q:.1f}')
        seen=D_>5*E and n<=1; one=any(g is None or g[0]<3*g[1] for g in out.values()); print('RESULT:','TOO ROUGH' if len(L)<25 else ('FADING SEEN, ONE TELESCOPE DECIDES' if one else 'CONFIRMED') if seen and q<=3 else 'FADING SEEN, SIZE DIFFERS' if seen else 'CONTRADICTED' if q>3 and E<.02 and D_<3*E else 'TOO ROUGH') if flt=='o' else print('secondary, no verdict')

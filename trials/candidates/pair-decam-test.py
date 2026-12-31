# The one main number k of pair-decam-plan.md. "--plant 0.5" adds a made-up fading (0.5 x ZTF) to each comparison star in turn and never touches ours. "--ours" is the test itself, run once.
import csv,sys,runpy,pathlib,json,collections,numpy as np
D=pathlib.Path(__file__).parent; R=D.parents[1]; O=R/'data/candidates/pair/decam'; SID='5683319842414951936'; FLOOR=.03; AUG18,AUG20=58331,59062
T_=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); tr=json.load(open(R/'data/candidates/pair/trend.json')); F_={b:(58331+(np.array(tr[b]['Y'])-2018+.5)*365.25,np.array(tr[b]['d'])-tr[b]['d'][0]) for b in 'gr'}
rel={}
for b in 'gr': s,e=T_['line'](dict(zip(tr[b]['Y'],tr[b]['d']))); rel[b]=e/s
def F(f,t): x,y=F_['g' if f=='g' else 'r']; return float(np.interp(t,x,y))
L=[r for r in csv.DictReader(open(O/'light.csv')) if not r['why']]
def season(t): return int(np.floor((t-58331)/365.25))
def offsets(f,skip=None): # one constant per star, one offset per picture, comparison stars only, robust
    q=[(r['star'],r['file'],float(r['mjd']),float(r['m15']),float(r['err'])) for r in L if r['filter']==f and r['star'] not in(SID,skip)]; t=collections.defaultdict(list); [t[s].append(m) for s,_,m,_,_ in q]
    late=max((m for *_,m,_,_ in q),default=0)>AUG20; ok={s for s,v in t.items() if (min(v)<AUG18 and max(v)>AUG20 if late else len({season(m) for m in v})>1)}; q=[x for x in q if x[0] in ok]
    if not q: return {},{},0
    S=sorted({x[0] for x in q}); P=sorted({x[1] for x in q}); a=np.zeros((len(q)+1,len(S)+len(P))); y=np.zeros(len(q)+1); w=np.ones(len(q)+1)
    for i,(s,p,_,v,e) in enumerate(q): a[i,S.index(s)]=1; a[i,len(S)+P.index(p)]=1; y[i]=v; w[i]=1/np.hypot(e,.01)
    a[-1,len(S):]=1; base=w.copy()
    for _ in range(30): c=np.linalg.lstsq(a*w[:,None],y*w,rcond=None)[0]; r=(y-a@c)*base; w=base*np.sqrt(np.minimum(1,1.5/np.maximum(abs(r),1e-9)))
    n=collections.Counter(x[1] for x in q); res=y-a@c; return {p:c[len(S)+i] for i,p in enumerate(P) if n[p]>=8},{p:1.4826*np.median(abs(np.array([res[j] for j in range(len(q)) if q[j][1]==p])))/np.sqrt(n[p]) for p in P},len(S)
def values(star,filt,use,plant=0,Q=None):
    N=collections.defaultdict(list); lost=[]
    for f in filt:
        o,eo,_=(Q or {}).get(f) or offsets(f,star if star!=SID else None)
        rows=[r for r in L if r['star']==star and r['filter']==f and r['file'] in o and use(float(r['mjd']),r['reduction'])]
        dif=np.array([float(r['m15'])-float(r['m25'])-np.median([float(x['m15'])-float(x['m25']) for x in L if x['file']==r['file'] and x['star']!=star]) for r in rows])
        for r,d in zip(rows,dif):
            if abs(d)>.02: lost.append((r['filter'],r['date'],round(float(d),3))); continue
            t=float(r['mjd']); N[(f,int(t-.5))].append((t,float(r['m15'])-o[r['file']]+plant*F(f,t),np.hypot(float(r['err']),eo[r['file']])))
    return [(f,n,np.mean([x[0] for x in v]),np.mean([x[1] for x in v]),np.sqrt(np.mean([x[2]**2 for x in v])/len(v))) for (f,n),v in sorted(N.items())],lost
def fit(V):
    fs=sorted({v[0] for v in V}); fs=[f for f in fs if sum(v[0]==f for v in V)>1]; V=[v for v in V if v[0] in fs]; k=len(V)
    if k<len(fs)+2: return None
    A=np.zeros((k,len(fs)+1)); y=np.array([v[3] for v in V]); C=np.zeros((k,k))
    for i,v in enumerate(V): A[i,fs.index(v[0])]=1; A[i,-1]=F(v[0],v[2])
    for i in range(k):
        for j in range(k): C[i,j]=(V[i][4]**2 if i==j else 0)+(FLOOR**2 if V[i][1]==V[j][1] else 0)
    if np.linalg.matrix_rank(A)<A.shape[1]: return None
    I=np.linalg.inv(C); M=np.linalg.inv(A.T@I@A); c=M@A.T@I@y; r=y-A@c; x=float(r@I@r)/(k-A.shape[1]); return c[-1],float(np.sqrt(M[-1,-1])*max(1,x**.5)),x,V,r
def jack(V,key):
    g=sorted({key(v) for v in V}); z=[fit([v for v in V if key(v)!=u]) for u in g]; z=np.array([a[0] for a in z if a]); n=len(z); return float(np.sqrt((n-1)/n*((z-z.mean())**2).sum())) if n>2 else np.nan
def study(star,filt=('g','r','i','z'),use=lambda t,r:True,plant=0,Q=None):
    V,lost=values(star,filt,use,plant,Q); a=fit(V)
    if not a: return None
    k,e,x,V,r=a; j1,j2=jack(V,lambda v:v[1]),jack(V,lambda v:season(v[2])); return dict(k=k,formal=e,night=j1,season=j2,chi=x,V=V,res=r,lost=lost,before=len({v[1] for v in V if v[2]<AUG18}),after=len({v[1] for v in V if v[2]>AUG20}))
def others(use,filt=('g','r','i','z'),plant=0,need=None):
    out=[]
    for s in sorted({r['star'] for r in L}-{SID}):
        a=study(s,filt,use,plant)
        if a and a['before']>=2 and a['after']>=2: out.append((s,a))
    return out
def verdict(a,ks,n):
    sp=1.4826*np.median(abs(ks-np.median(ks))) if len(ks) else np.nan; z=np.mean([rel['g'],rel['r']])*abs(a['k']); e=float(np.hypot(np.nanmax([a['formal'],a['night'],a['season'],sp]),z)); k=a['k']; big=float(np.mean(abs(ks)>=abs(k))) if len(ks) else 1
    if n<20 or a['before']<3 or a['after']<3: v='TOO ROUGH'
    elif k>3*e and big<=.05: v='CONFIRMED (supports ZTF)' if .6-2*e<=k<=1+2*e else 'FADING SEEN, SIZE DIFFERS'
    elif .6-k>3*e and k<2*e: v='CONTRADICTED'
    else: v='TOO ROUGH'
    return e,sp,big,v
if __name__=='__main__':
    allp=lambda t,r:True
    for f in 'griz': o,_,n=offsets(f); print('filter',f,'pictures with 8 or more stars',len(o),'comparison stars',n)
    ok=set().union(*[{r['star'] for r in L if r['filter']==f} for f in 'griz'])-{SID}
    B=others(allp); ks=np.array([a['k'] for _,a in B]); print('comparison stars usable as test',len(B),'their k: middle',round(float(np.median(ks)),2),'spread',round(float(1.4826*np.median(abs(ks-np.median(ks)))),2),'largest',np.sort(abs(ks))[::-1][:5].round(2))
    if '--plant' in sys.argv:
        p=float(sys.argv[sys.argv.index('--plant')+1]); c=collections.Counter()
        for s,_ in B:
            a=study(s,plant=p); w=np.array([x['k'] for t,x in B if t!=s]); c[verdict(a,w,len(B))[3]]+=1
        print('planted',p,dict(c))
    if '--ours' in sys.argv:
        for name,filt,use in (('MAIN','griz',allp),('from April 2018 on','griz',lambda t,r:t>58200),('without ls11','griz',lambda t,r:r!='ls11'),*[('only '+f,f,allp) for f in 'giz']):
            a=study(SID,tuple(filt),use)
            if not a: print('\n##',name,'not enough'); continue
            b=np.array([x['k'] for _,x in others(use,tuple(filt))]) if name!='MAIN' else ks; e,sp,big,v=verdict(a,b,len(B)); print(f"\n## {name}: k = {a['k']:.2f} +- {e:.2f}  (formal {a['formal']:.2f}, nights {a['night']:.2f}, seasons {a['season']:.2f}, like stars {sp:.2f}); nights before/after {a['before']}/{a['after']}; like stars as large {big:.2f}; {v}")
            if name=='MAIN': [print('  ',x[0],round(x[2]),'value',round(x[3],3),'+-',round(x[4],3),'F',round(F(x[0],x[2]),3),'rest',round(float(r),3)) for x,r in zip(a['V'],a['res'])]; print('left out, two circles differ:',a['lost'])

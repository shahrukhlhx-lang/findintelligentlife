# The one main test of pair-atlas-plan.md. Written before any ATLAS number was loaded. "--try 0.09" plants a fading in made-up light to test the program.
import runpy,pathlib,csv,sys,collections,numpy as np
D=pathlib.Path(__file__).parent; T_=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); X,C,ME,P,T0,PH1,PH2,season,mids,line=[T_[k] for k in('X','C','ME','P','T0','PH1','PH2','season','mids','line')]
O=D.parents[1]/'data/candidates/pair/atlas'; S=list(csv.DictReader(open(D/'pair-atlas-stars.csv'))); ME_=S[0]['source_id']; USE=range(2018,2025); TRY=float(sys.argv[2]) if '--try' in sys.argv else None
def ecl(m): ph=((m-T0)/P)%1; d=lambda c:abs((ph-c+.5)%1-.5); return (d(PH1-.016)<.075)|(d(PH2+.0045)<.050)
rng=np.random.default_rng(1)
def fake(i):
    m=np.sort(np.concatenate([rng.uniform(58331+365.25*k+60,58331+365.25*k+300,220) for k in range(-1,8)])); n=np.repeat(np.floor(m),4); y=17+rng.normal(0,.03,len(n))+(TRY*(n-58331)/365.25/6 if i==ME_ else rng.normal(0,.002)*(n-58331)/365.25)
    return [(a+.4,b,.03,1.,19.,'o','02a') for a,b in zip(n,y)]
def read(i):
    if TRY is not None: return fake(i)
    f=O/(i+'.txt'); L=f.read_text().splitlines(); h=L[0].lstrip('#').split(); R=[]
    for l in L[1:]:
        r=dict(zip(h,l.split()))
        if int(r['err'])==0: R.append((float(r['MJD']),float(r['m']),float(r['dm']),float(r['chi/N']),float(r['mag5sig']),r['F'],r['Obs']))
    return R
def nights(i,flt,sites):
    q=collections.defaultdict(list)
    for m,y,e,c,l,f,o in read(i):
        if f==flt and o[:2] in sites and y>0 and 0<e<.1 and c<10 and l>18: q[np.floor(m+(.5 if o[:2] in('03','04') else 0))].append((m,y))
    a=np.array([np.median(v,0) for v in q.values()]).reshape(-1,2)
    if i==ME_ and len(a): a=a[~ecl(a[:,0])]
    return a
def fit(me,th,Y): # ours and the others, both as season values; end to end change over 2018..2024
    M=np.array([[m[y] for y in Y] for m in th]); M-=M.mean(1)[:,None]; E=np.median(M,0); w=6; sl,es=line({y:me[y]-E[i] for i,y in enumerate(Y)}); L=np.array([line(dict(zip(Y,m-E)))[0] for m in M])*w
    c=1.4826*np.median(abs(L-np.median(L))); d=np.array([me[y]-E[i] for i,y in enumerate(Y)]); return sl*w,max(es*w,c),int((abs(L)>=abs(sl*w)).sum()),len(M),(d-d.mean()).round(3),E.round(4),np.sort(abs(L))[::-1][:3].round(3)
def run(flt,sites,name,main=False):
    A={r['source_id']:nights(r['source_id'],flt,sites) for r in S if TRY is not None or (O/(r['source_id']+'.txt')).exists()}
    if ME_ not in A: sys.exit('our star is missing')
    Z={k:mids(a[:,0],a[:,1],10) if len(a) else {} for k,a in A.items()}; me=Z[ME_]; Y=[y for y in USE if y in me]; th=[k for k in Z if k!=ME_ and set(Y)<=set(Z[k])]
    print('\n##',name,'nights per season',{int(u):int((season(A[ME_][:,0])==u).sum()) for u in np.unique(season(A[ME_][:,0]))},'ours, all seasons',{k:round(v,3) for k,v in me.items()})
    ok=len(Y)>=6 and 2018 in Y and 2024 in Y and len(th)>=25
    if len(Y)<4 or len(th)<5: print('TOO ROUGH: seasons',Y,'stars',len(th)); return
    d,e,n,N,v,E,b=fit(me,[Z[k] for k in th],Y); print('seasons',Y,'comparison stars',N,'\nours minus theirs',v,'\ntheirs',E,f'\nD = {d:.3f} +- {e:.3f} ({d/e:.1f} times); comparison stars changing as much: {n}; their largest',b)
    r=X[ME['r']]; o=~T_['ecl'](T_['phase'](r[:,0])); zm=mids(r[o,1],r[o,2]); zs=[mids(X[c['oid_r']][:,1],X[c['oid_r']][:,2]) for c in C if c['oid_r'] in X]; z,f,*_=fit(zm,[m for m in zs if set(Y)<=set(m)],Y); q=abs(d-z)/np.hypot(e,f)
    print(f'Z (ZTF red, same seasons) = {z:.3f} +- {f:.3f}; apart {q:.1f} combined uncertainties')
    if main:
        seen=d/e>5 and n<=1
        print('RESULT:', 'TOO ROUGH' if not ok else 'CONFIRMED' if seen and q<=3 else 'FADING SEEN, SIZE DIFFERS' if seen else 'CONTRADICTED' if q>3 and e<.02 and d<3*e else 'TOO ROUGH')
run('o',('01','02'),'MAIN: filter o, two telescopes in Hawaii',True)
if TRY is None: run('o',('01','02','03','04'),'check: filter o, all four'); run('c',('01','02'),'secondary: filter c, Hawaii')

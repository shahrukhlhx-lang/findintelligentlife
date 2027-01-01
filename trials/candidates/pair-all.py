# The count of pair-all-plan.md. "--cover": only dates and flags are read, no brightness. "--run": the trial, then the count, once. "--fake": the same with made-up brightness (noise only), to test the program.
import csv,pathlib,runpy,sys,collections,urllib.request,numpy as np,pyarrow.parquet as pq
D=pathlib.Path(__file__).parent; H=D.parents[1]/'data/candidates/pair/all'; H.mkdir(parents=True,exist_ok=True); ME='5683319842414951936'; Y=np.arange(2018,2025)
T=runpy.run_path(str(D/'pair-trend.py'),run_name='x'); season,mids,line,ecl,phase=[T[k] for k in('season','mids','line','ecl','phase')]
O=list(csv.DictReader(open(D/'pair-all-objects.csv'))); c=collections.Counter(r['oid_'+b] for r in O for b in 'gr'); F='ztf_000{}_z{}_c{}_q{}_dr24.parquet'
def name(oid): return F.format(oid[:3],'gr'[int(oid[3])-1],oid[4:6],oid[6])
def table(n,cols):
    p=H/n
    if not p.exists(): p.write_bytes(urllib.request.urlopen(f'https://irsa.ipac.caltech.edu/data/ZTF/lc/lc_dr24/0/field{n[4:10]}/{n}',timeout=300).read()); print('loaded',n,p.stat().st_size,flush=True)
    want={r['oid_'+b] for r in O for b in 'gr'}; t=pq.read_table(p,columns=['objectid']+cols).to_pydict()
    return {str(i):[np.array(t[k][j]) for k in cols] for j,i in enumerate(t['objectid']) if str(i) in want}
def read(cols):
    X={}
    for n in sorted({name(r['oid_'+b]) for r in O for b in 'gr' if r['oid_'+b]}): X.update(table(n,cols))
    return X
def why(X): # reason for leaving out, from dates and flags only
    W=[]
    for r in O:
        w=''
        for b in 'gr':
            o=r['oid_'+b]
            if not o: w=w or 'no match in '+b
            elif c[o]>1: w=w or 'shared match'
            elif o not in X: w=w or 'not in the files'
            else:
                s=season(X[o][0][X[o][1]==0]); k=[(s==y).sum() for y in Y]
                if min(k)<5: w=w or 'a season with fewer than 5 points in '+b
        W.append(w)
    return W
main=lambda r:15.5<=float(r['r'])<=18 and r['neighbours5']=='0'
FAKE='--fake' in sys.argv
if '--run' not in sys.argv and not FAKE:
    X=read(['hmjd','catflags']); W=why(X)
    for t,G in (('all',O),('main group',[r for r in O if main(r)])): k={r['source_id'] for r in G}; print(t,len(G),collections.Counter(w or 'measurable' for r,w in zip(O,W) if r['source_id'] in k))
    print('pair:',[w or 'measurable' for r,w in zip(O,W) if r['source_id']==ME]); sys.exit()
X=read(['hmjd','catflags']+([] if FAKE else ['mag']))
if FAKE:
    g_=np.random.default_rng(1); q_={r['oid_'+b]:float(r[b]) for r in O for b in 'gr' if r['oid_'+b]}; [v.append(q_[o]+g_.normal(0,.03,len(v[0]))+(.02*(season(v[0])-2018) if o in('314112200003297','314212200006514') else 0)) for o,v in X.items()]
W=why(X); K=[r for r,w in zip(O,W) if not w]; n=len(K); ids=np.array([r['source_id'] for r in K]); me=int(np.flatnonzero(ids==ME)[0]) if ME in ids else None
col=np.array([float(r['bp_rp']) for r in K]); ra=np.array([float(r['ra']) for r in K]); de=np.array([float(r['dec']) for r in K]); mg={b:np.array([float(r[b]) for r in K]) for b in 'gr'}; fi={b:np.array([name(r['oid_'+b]) for r in K]) for b in 'gr'}; M=np.array([main(r) for r in K]); num=np.array([int(i) for i in ids])
def medians(r,b,mask=False):
    v=X[r['oid_'+b]]; k=v[1]==0
    if mask: k&=~ecl(phase(v[0]+2400000.5))
    m=mids(v[0][k],v[2][k]); return np.array([m.get(int(y),np.nan) for y in Y])
S={b:np.array([medians(r,b) for r in K]) for b in 'gr'}; Z={b:S[b]-S[b].mean(1)[:,None] for b in 'gr'}
quad={}
for b in 'gr':
    q=np.zeros(n,int)
    for f in set(fi[b]): k=fi[b]==f; q[k]=2*(ra[k]>np.median(ra[k]))+(de[k]>np.median(de[k]))
    quad[b]=q
def refs(i,b,q=False):
    k=(fi[b]==fi[b][i])&(abs(mg[b]-mg[b][i])<=.4)&(abs(col-col[i])<=.25); k[i]=False
    if q: k&=quad[b]==quad[b][i]
    j=np.flatnonzero(k); e=np.hypot((ra[j]-ra[i])*np.cos(np.radians(de[i])),de[j]-de[i]); return j[np.lexsort((num[j],e))][:100]
def change(i,b,own=None,q=False):
    j=refs(i,b,q)
    if len(j)<20: return np.nan,np.nan
    y=(S[b][i] if own is None else own)-np.median(Z[b][j],0)
    if not np.isfinite(y).all(): return np.nan,np.nan
    s,e=line(dict(zip([int(a) for a in Y],y))); return 6*s,6*e
def score(d,b,g,i,val):
    k=g&np.isfinite(d[b])&(abs(mg[b]-mg[b][i])<=.25); k[i]=False
    if me is not None: k[me]=False
    if k.sum()<20: return np.nan
    m=np.median(d[b][k]); s=1.4826*np.median(abs(d[b][k]-m)); return (val-m)/s if s>0 else np.nan
def wilson(k,N,z=1.959964): p=k/N; h=z*np.sqrt(p*(1-p)/N+z*z/4/N/N); return (p+z*z/2/N-h)/(1+z*z/N),(p+z*z/2/N+h)/(1+z*z/N)
C={b:np.array([change(i,b) for i in range(n)]) for b in 'gr'}; d={b:C[b][:,0] for b in 'gr'}; ok=np.isfinite(d['g']+d['r']); 
# trial first
P=np.flatnonzero(M&ok&(np.arange(n)!=(-1 if me is None else me))); P=P[np.argsort(num[P])]; pick=np.random.default_rng(20270101).choice(P,min(300,len(P)),replace=False); ramp=.1*(Y-2018)/6
after=np.array([[change(i,b,S[b][i]+ramp)[0]>=.08 for b in 'gr'] for i in pick]).all(1); before=np.array([[d[b][i]>=.08 for b in 'gr'] for i in pick]).all(1)
print('TRIAL',len(pick),'found',after.mean().round(3),'before',before.mean().round(3))
for lo in np.arange(15.5,18,.5): k=(mg['r'][pick]>=lo)&(mg['r'][pick]<lo+.5); print('   r',lo,k.sum(),'found',after[k].mean().round(3) if k.any() else '-')
print('left out, by half magnitude in r:'); 
for w,k in sorted(collections.Counter((int(float(r['r'])*2)/2,w or 'measurable') for r,w in zip(O,W)).items()): print('  ',w,k)
print('too few references:',int((~ok).sum()),'of',n,'; main group',int((M&~ok).sum()))
if me is None: print('NUMBERS ONLY: the pair cannot be measured'); sys.exit()
own={b:medians(K[me],b,True) for b in 'gr'}; thr={'unmasked':{b:C[b][me] for b in 'gr'},'masked':{b:change(me,b,own[b]) for b in 'gr'}}
up=[]; few=False; bad=not all(np.isfinite(t[b][0]) and t[b][0]>0 for t in thr.values() for b in 'gr')
for gname,G in (('MAIN',M),('ALL',np.ones(n,bool))):
    G=G&ok; z={b:np.array([score(d,b,G,i,d[b][i]) for i in range(n)]) for b in 'gr'}; oth=G.copy(); oth[me]=False
    for t,v in thr.items():
        zt={b:score(d,b,G,me,v[b][0]) for b in 'gr'}; print(f"\n## {gname}, pair {t}: "+', '.join(f'{b} {v[b][0]:+.3f}+-{v[b][1]:.3f} score {zt[b]:.1f}' for b in 'gr'))
        for cn,a,h in (('size',d,{b:v[b][0] for b in 'gr'}),('score',z,zt)):
            u=oth&np.isfinite(a['g']+a['r']); same=np.sign(d['g'])==np.sign(d['r']); q=u&same&(abs(a['g'])>=h['g'])&(abs(a['r'])>=h['r']); N=int(u.sum()); k=int(q.sum()); w=wilson(k,N) if N else (np.nan,np.nan)
            print(f'{cn}: {k} of {N} = {100*k/max(N,1):.2f}% ({100*w[0]:.2f} to {100*w[1]:.2f}), fading {int((q&(d["r"]>0)).sum())}, brightening {int((q&(d["r"]<0)).sum())}')
            nv=u&np.array([r['class'] in('','null') for r in K]); print('    without those Gaia calls variable:',int((q&nv).sum()),'of',int(nv.sum()))
            if gname=='MAIN': up.append(w[1]); few|=N<1000; bad|=not(np.isfinite(h['g']+h['r']) and h['g']>0 and h['r']>0)
            for i in np.flatnonzero(q)[:60]: print('     ',ids[i],K[i]['class'],'r',round(mg['r'][i],2),{b:(C[b][i].round(3).tolist(),round(float(z[b][i]),1)) for b in 'gr'})
m=max(up); print('\nlargest upper end',round(100*m,3),'%'); print('SENTENCE:','numbers only' if few or bad or after.mean()<.8 else 'rare among the measurable objects of this field' if m<.001 else 'uncommon among the measurable objects of this field' if m<=.01 else 'not shown to be unusual in this field')
dq={b:np.array([change(i,b,None,True)[0] for i in range(n)]) for b in 'gr'}; u=M&np.isfinite(dq['g']+dq['r']); u[me]=False
if np.isfinite(dq['g'][me]+dq['r'][me]): print('references from the same quarter: pair',[round(dq[b][me],3) for b in 'gr'],int((u&(np.sign(dq['g'])==np.sign(dq['r']))&(abs(dq['g'])>=abs(dq['g'][me]))&(abs(dq['r'])>=abs(dq['r'][me]))).sum()),'of',int(u.sum()))
if FAKE: sys.exit()
w=csv.writer(open(D/'pair-all-changes.csv','w')); w.writerow('source_id ra dec g r main change_g error_g change_r error_r'.split()); [w.writerow([ids[i],ra[i],de[i],mg['g'][i],mg['r'][i],int(M[i]),*C['g'][i].round(4),*C['r'][i].round(4)]) for i in range(n)]
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f,a=plt.subplots(1,2,figsize=(13,6))
for x,b in zip(a,'gr'): s=x.scatter(ra[M],de[M],c=d[b][M],cmap='RdBu_r',vmin=-.1,vmax=.1,s=12); x.plot(ra[me],de[me],'k*',ms=12,mfc='none'); x.set_title(f'change 2018 to 2024 in {b}, mag; star: the pair'); x.invert_xaxis(); f.colorbar(s,ax=x)
plt.tight_layout(); plt.savefig(H/'map.png',dpi=70)

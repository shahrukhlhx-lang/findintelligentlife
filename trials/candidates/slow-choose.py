# object list of the same field, chip and quadrant (no curves), then comparison stars by the rule of the plan, saved before their curves are asked
import runpy,pathlib,csv,io,collections,pickle,numpy as np
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); tap,IRSA,H,S=[N[k] for k in('tap','IRSA','H','S')]; A={}; out=[]
for s,v in S.items():
    c=collections.Counter((r['oid'],r['filtercode']) for r in csv.DictReader(open(v['z'])) if int(r['catflags'])==0)
    for (o,f),n in c.items():
        if n<35: continue
        a=tap(IRSA,f'obj_{o[:-8]}.csv',f"SELECT oid,ra,dec,filtercode,ngoodobsrel,medianmag,medmagerr,magrms FROM ztf_objects_dr24 WHERE oid BETWEEN {o[:-8]}00000000 AND {o[:-8]}99999999 AND ngoodobsrel>20 AND medianmag<17.5",timeout=300)
        if a: A[o]=[{k:(x if k in('oid','filtercode') else float(x)) for k,x in r.items()} for r in csv.DictReader(io.StringIO(a))]; print(s,o,f,n,len(A[o]),[r for r in A[o] if r['oid']==o],flush=True)
pickle.dump(A,open(H/'objects.pkl','wb')); col=lambda L,k:np.array([r[k] for r in L])
for s,go,ro in (('A','653113100001100','653213100001822'),('A','654116200001114','654216200001780'),('B','345102100003767','345202100008236')):
    G,R=A[go],A[ro]; me=next(r for r in G if r['oid']==go); mr=next(r for r in R if r['oid']==ro); cd=np.cos(np.radians(me['dec'])); sep=lambda a,d,L:np.hypot((col(L,'ra')-a)*cd,col(L,'dec')-d)*3600
    for dm,dc in((.4,.25),(.7,.4),(1.0,.5)):
        L=[]
        for g in G:
            if g['oid']==go or abs(g['medianmag']-me['medianmag'])>dm+dc or g['ngoodobsrel']<.7*me['ngoodobsrel']: continue
            q=sep(g['ra'],g['dec'],R); i=q.argmin(); r=R[i]
            if q[i]>1.5 or r['ngoodobsrel']<.7*mr['ngoodobsrel'] or abs(r['medianmag']-mr['medianmag'])>dm or abs(g['medianmag']-r['medianmag']-me['medianmag']+mr['medianmag'])>dc or (q<5).sum()>1 or (sep(g['ra'],g['dec'],G)<5).sum()>1: continue
            L.append((round(float(np.hypot((g['ra']-me['ra'])*cd,g['dec']-me['dec'])),4),g['oid'],r['oid'],g['ra'],g['dec'],g['medianmag'],r['medianmag'],s,go,ro))
        L.sort(); print(s,go,'limits',dm,dc,'fit the rule',len(L))
        if len(L)>=50: break
    L=L[:100 if s=='B' else 60]; out+=L; print('   taken',len(L),'furthest',L[-1][0] if L else '')
with open(D/'slow-comparison.csv','w') as f: w=csv.writer(f); w.writerow('deg_away,oid_g,oid_r,ra,dec,g,r,star,of_g,of_r'.split(',')); w.writerows(out)

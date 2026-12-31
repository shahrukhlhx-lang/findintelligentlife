# star B: too few stars of like brightness and colour in the quadrant (8). Before any curve was loaded: colour free, brightness limit opened step by step until 50 fit; dependence on colour and brightness is measured in slow-trend.py
import runpy,pathlib,csv,pickle,numpy as np
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); A=pickle.load(open(N['H']/'objects.pkl','rb')); go,ro='345102100003767','345202100008236'; G,R=A[go],A[ro]; col=lambda L,k:np.array([r[k] for r in L])
me=next(r for r in G if r['oid']==go); mr=next(r for r in R if r['oid']==ro); cd=np.cos(np.radians(me['dec'])); sep=lambda a,d,L:np.hypot((col(L,'ra')-a)*cd,col(L,'dec')-d)*3600
for lo,hi in((1,1.2),(1,1.5),(1,2),(1,2.5)):
    L=[]
    for g in G:
        q=sep(g['ra'],g['dec'],R); i=q.argmin(); r=R[i]; dg,dr=g['medianmag']-me['medianmag'],r['medianmag']-mr['medianmag']
        if g['oid']==go or q[i]>1.5 or g['ngoodobsrel']<.7*me['ngoodobsrel'] or r['ngoodobsrel']<.7*mr['ngoodobsrel'] or not -lo<dr<hi or not -lo<dg<hi or (q<5).sum()>1 or (sep(g['ra'],g['dec'],G)<5).sum()>1: continue
        L.append((round(float(np.hypot((g['ra']-me['ra'])*cd,g['dec']-me['dec'])),4),g['oid'],r['oid'],g['ra'],g['dec'],g['medianmag'],r['medianmag'],'B',go,ro))
    print(lo,hi,len(L)); 
    if len(L)>=50: break
L.sort(); L=L[:100]; print('taken',len(L),'colour',np.percentile([l[5]-l[6] for l in L],[5,50,95]).round(2),'ours',me['medianmag']-mr['medianmag'])
P=D/'slow-comparison.csv'; O=[r for r in csv.reader(open(P)) if len(r)>7 and r[7]!='B']
with open(P,'w') as f: w=csv.writer(f); w.writerows(O+L)

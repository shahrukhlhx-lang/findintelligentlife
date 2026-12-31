# a2_rows.py : shot 12, added after a_rows.py found nothing: rows of four of any brightness, to have something to look at, against 200 shaken fields (seed 12)
import sys,csv; sys.path[:0]=['..','../s11']; from rows import *; from c import load
R,D=334.1274,64.8894; p=load('ps1.csv'); x=(p['RAJ2000']-R)*np.cos(np.radians(p['DEJ2000']))*3600; y=(p['DEJ2000']-D)*3600; i=p['imag']; w=(np.hypot(x,y)<720)&(i>14)&(i<19)&(p['Ni']>=3); I=np.flatnonzero(w); X=np.c_[x,y][w]; m=i[w]
# one star twice in the list within 1.5 arcsec: keep the brighter
T=cKDTree(X); bad={(a if m[a]>m[b] else b) for a,b in T.query_pairs(1.5)}; k=np.array([j not in bad for j in range(len(X))]); X,m,I=X[k],m[k],I[k]; print('stars in list',len(p['imag']),'used',len(X))
rng=np.random.default_rng(12); A={}
for nm,kw in dict(four=dict(L=4),four_half=dict(L=4,dm=.5)).items(): A[nm]=(kw,rows(X,m,**kw))
F={n:[] for n in A}; B={n:[] for n in A}
for t in range(200):
    S=shake(X,rng)
    for n,(kw,_) in A.items(): c,r=rows(S,m,**kw); F[n].append(len(c)); B[n].append(r.min() if len(r) else 9)
out=csv.writer(open('rows.csv','w')); out.writerow('kind,worst_miss_arcsec,step_arcsec,ra,dec,stars'.split(','))
for n,(kw,(c,r)) in A.items():
    f=np.array(F[n]); print(n,'found',len(c),'shaken fields: middle',np.median(f),'range',f.min(),f.max(),'share with as many or more %.3f'%(f>=len(c)).mean(),'best miss %.2f'%(r.min() if len(r) else 9),'share with better %.3f'%(np.array(B[n])<=(r.min() if len(r) else 9)).mean())
    for j in np.argsort(r)[:20]: q=I[c[j]]; out.writerow([n,'%.2f'%r[j],'%.1f'%(np.hypot(*(X[c[j][-1]]-X[c[j][0]]))/(len(q)-1)),'%.5f'%p['RAJ2000'][q].mean(),'%.5f'%p['DEJ2000'][q].mean(),' '.join('%.5f/%.5f/%.2f'%(p['RAJ2000'][a],p['DEJ2000'][a],i[a]) for a in q)])

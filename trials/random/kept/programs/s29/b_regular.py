# b_regular.py : rows with equal steps, equal-brightness rows, rings; the same in 100 artificial skies (seed 29). Writes rows.csv
import csv,numpy as np
from scipy.spatial import cKDTree
RA,DE=313.9784,-37.3468; cd=np.cos(np.radians(DE))
R=[r for r in csv.DictReader(open('raw/ls.csv')) if float(r['mag_r'])<22]
x=np.array([(float(r['ra'])-RA)*cd*3600 for r in R]); y=np.array([(float(r['dec'])-DE)*3600 for r in R]); m=np.array([float(r['mag_r']) for r in R]); k=np.hypot(x,y)<720; x,y,m=x[k],y[k],m[k]; T=[R[i] for i in np.where(k)[0]]
def rows(P,m,nmin,dm=None,tol=1.,lo=5,hi=60):
    t=cKDTree(P); out=[]; pr=t.query_pairs(hi,output_type='ndarray')
    for i,j in np.vstack([pr,pr[:,::-1]]):
        v=P[j]-P[i]; 
        if np.hypot(*v)<lo or (dm and abs(m[i]-m[j])>dm): continue
        d,b=t.query(P[i]-v)
        if d<tol and (not dm or np.ptp(m[[b,i,j]])<=dm): continue      # not the first of its row
        c=[i,j]
        while True:
            # step refined from the members so far
            s=(P[c[-1]]-P[c[0]])/(len(c)-1); q=t.query_ball_point(P[c[0]]+s*len(c),tol); q=[a for a in q if a not in c and (not dm or max(m[a],*m[c])-min(m[a],*m[c])<=dm)]
            if not q: break
            c.append(min(q,key=lambda a:np.hypot(*(P[a]-P[c[0]]-s*len(c)))))
        if len(c)>=nmin:
            n=np.arange(len(c)); f=[np.polyval(np.polyfit(n,P[c][:,a],1),n) for a in(0,1)]; r=np.hypot(P[c][:,0]-f[0],P[c][:,1]-f[1])
            if r.max()<=tol: out.append((len(c),float(np.sqrt((r**2).mean())),tuple(int(a) for a in c)))
    S={}
    for o in sorted(out,key=lambda o:(-o[0],o[1])):
        s=frozenset(o[2])
        if not any(len(s&frozenset(q))>=3 for q in S): S[o[2]]=o
    return list(S.values())
def rings(P,nmin=8,tol=1.):
    t=cKDTree(P); g=np.arange(-719,720,2.); C=np.array([(a,b) for a in g for b in g if a*a+b*b<700**2]); best=[]
    nb=t.query_ball_point(C,31); 
    for c,q in zip(C,nb):
        if len(q)<nmin: continue
        d=np.hypot(*(P[q]-c).T); an=np.degrees(np.arctan2(*(P[q]-c).T)); s=np.sort(d); lo=np.searchsorted(s,s-1e-9); hi=np.searchsorted(s,s+2*tol,'right'); u=(hi-lo).argmax()
        if (hi-lo)[u]>=nmin:
            r=s[u]+tol; 
            if not 5<=r<=30: continue
            w=np.abs(d-r)<=tol+1e-6; a=np.sort(an[w]); gap=np.max(np.diff(np.r_[a,a[0]+360]))
            if gap<90: best.append((int(w.sum()),float(gap),float(c[0]),float(c[1]),float(r)))
    best.sort(key=lambda b:(-b[0],b[1])); S=[]
    for b in best:
        if not any(np.hypot(b[2]-q[2],b[3]-q[3])<15 for q in S): S.append(b)
    return S
P=np.c_[x,y]; print('objects r<22 in circle',len(P))
A,B,C=rows(P,m,5),rows(P,m,4,.3),rings(P)
g=np.random.default_rng(29); N=[]
for _ in range(100):
    r=720*np.sqrt(g.random(len(P))); t=2*np.pi*g.random(len(P)); q=np.c_[r*np.cos(t),r*np.sin(t)]; mm=g.permutation(m); a,b,c=rows(q,mm,5),rows(q,mm,4,.3),rings(q); N.append((len(a),max([o[0] for o in a],default=0),len(b),max([o[0] for o in b],default=0),len(c),max([o[0] for o in c],default=0)))
N=np.array(N); real=(len(A),max([o[0] for o in A],default=0),len(B),max([o[0] for o in B],default=0),len(C),max([o[0] for o in C],default=0))
for i,l in enumerate(['rows>=5: number','rows>=5: longest','equal-brightness rows>=4: number','equal-brightness rows: longest','rings>=8: number','rings: most members']): print(f'{l}: real {real[i]}, artificial median {np.median(N[:,i]):.0f}, 95th {np.percentile(N[:,i],95):.0f}, skies with as many or more {(N[:,i]>=real[i]).sum()} of 100')
np.savetxt('artificial.csv',N,fmt='%d',delimiter=',',header='rows5_n,rows5_longest,eq4_n,eq4_longest,rings_n,rings_most')
W=csv.writer(open('rows.csv','w')); W.writerow('id kind members rms_or_gap ra dec x_arcsec y_arcsec step_or_radius angle_deg r_mags types'.split()); n=0
for kd,L in(('row',A),('equal row',B)):
    for o in sorted(L,key=lambda o:(-o[0],o[1]))[:10]:
        n+=1; c=list(o[2]); v=(P[c[-1]]-P[c[0]])/(len(c)-1); M=P[c].mean(0); W.writerow([n,kd,o[0],round(o[1],2),round(RA+M[0]/cd/3600,5),round(DE+M[1]/3600,5),round(M[0],1),round(M[1],1),round(np.hypot(*v),2),round(np.degrees(np.arctan2(v[1],v[0]))%180,1),' '.join('%.1f'%m[a] for a in c),' '.join(T[a]['type'].strip() for a in c)])
for b in C[:10]: n+=1; W.writerow([n,'ring',b[0],round(b[1]),round(RA+b[2]/cd/3600,5),round(DE+b[3]/3600,5),b[2],b[3],round(b[4],1),'','',''])

from data import *
G=passes(E)
def avg(v):
 a=list(v);return sum(a)/len(a)
def solve(A):
 for i,r in enumerate(A):
  A[i]=[x/r[i] for x in r]
  for j,s in enumerate(A):
   if i!=j:A[j]=[x-s[i]*y for x,y in zip(s,A[i])]
 return [r[-2:] for r in A[:3]]
def features(p):return p[8]-192,p[9]-192,p[3],p[0],p[1]
def fit(c):
 A=[]
 for g in G:
  h=[features(p) for p in g if p[5]==c]
  if len(h)<2:continue
  means=list(map(avg,zip(*h)))
  A.extend([[x-y for x,y in zip(r,means)] for r in h])
 B=solve([[sum(r[i]*r[j] for r in A) for j in range(5)] for i in range(3)])
 if __name__=='__main__':print(c,B,[sqrt(avg((r[3+j]-sum(r[i]*B[i][j] for i in range(3)))**2 for r in A)) for j in range(2)])
 return B
F={c:fit(c) for c in range(1,8)}
def axis(p):
 u,v,t,x,y=features(p);a,b,w=F[p[5]]
 return (x-u*a[0]-v*b[0],y-u*a[1]-v*b[1])
def track(g):
 V=[avg(f[2][i] for f in F.values()) for i in range(2)]
 s=hypot(*V);u,v=[x/s for x in V]
 D=[-v*x+u*y for x,y in map(axis,g)]
 return u,v,s,avg(D),sqrt(avg((x-avg(D))**2 for x in D))
L=list(map(track,G))
if __name__=='__main__':
 print([tuple(round(z,2) for z in r) for r in L[::3]])
 for c in F:
  h=[p for p in E if p[5]==c]
  print(c,len(h),min(p[8] for p in h),max(p[8] for p in h),min(p[9] for p in h),max(p[9] for p in h),max(hypot(p[8]-192,p[9]-192) for p in h))
# approximate circular FOV, fitted common scan direction, Lorentzian vignetting
u,v=L[0][:2]
def exposure(d,h=26,half=-1,cam=0):
 s=0
 for i,(_,_,speed,b,_) in enumerate(L):
  if half>=0 and int(i>=31)!=half:continue
  frac=(0 if cam==2 else 6/7 if not cam else 1) if 32<=i<38 else 1
  z=31**2-(d-b)**2
  if z>0:
   w=sqrt(h*h+(d-b)**2)
   s+=frac*2*h*h/w*atan(sqrt(z)/w)/speed
 return s
def depth(x,y,*args):return exposure(-v*x+u*y,*args)
if __name__=='__main__':
 print([(d,*[round(exposure(d,h)) for h in (18,26,35,1e5)]) for d in range(-25,26,5)])
 with open('depth.txt','w') as f:
  print(-v,u,file=f)
  for i in range(-2600,2601):print(exposure(i/100),file=f)
 for j,A in enumerate([E,S]):
  with open(str(j)+'.txt','w') as f:
   for p in A: print(*p[:3],p[4],file=f)

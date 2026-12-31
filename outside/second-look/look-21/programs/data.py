from math import *
from collections import Counter,defaultdict
import csv
C=[(131.0582,-70.4024),(130.884,-70.402)]
def xy(ra,dec,j=0):
 a,d=C[j]
 l=radians(ra-a); b=radians(dec); h=radians(d)
 return degrees(cos(b)*sin(l))*60,degrees(sin(b-h)+cos(b)*sin(h)*(1-cos(l)))*60
def sky(x,y,j=0):
 a,d=C[j];h=radians(d); x=radians(x/60);y=radians(y/60);z=sqrt(1-x*x-y*y)
 return a+degrees(atan2(x,z*cos(h)-y*sin(h))),degrees(asin(y*cos(h)+z*sin(h)))
def read(j):
 with open(['erosita','swift'][j]+'.csv') as f:
  next(f)
  for row in csv.reader(f):
   a,d,e,t=map(float,row[:4]); m=list(map(int,row[4:]))
   q=(m[0]<=12 and e>=.3) if j else (1<=m[2]<=15 and not m[1]&0xc000f000)
   yield (*xy(a,d,j),e,t,int(q),*m)
E=list(read(0));S=list(read(1))
bands=[(.2,.5),(.5,1),(1,2),(2,10),(.5,2),(.2,2.3),(.3,10),(.5,5)]
def band(e,i):
 a,b=bands[i];return a<=e and (e<b or e==b==10)
def passes(events):
 groups=[]
 for p in sorted(events,key=lambda r:r[3]):
  if not groups or p[3]-groups[-1][-1][3]>100:groups.append([])
  groups[-1].append(p)
 return groups
if __name__=='__main__':
 for j,A in enumerate([E,S]):
  print(len(A),Counter(p[4] for p in A),max(hypot(*p[:2]) for p in A),[sum(band(p[2],i) for p in A) for i in range(8)])
  for k in range(5,len(A[0])):print(k,Counter(hex(p[k]) if k==6 else p[k] for p in A).most_common(12))
  for g in passes(A): print(round(g[0][3]),round(g[-1][3]-g[0][3]),len(g),sum(p[4] for p in g),round(sum(p[0] for p in g)/len(g)),round(sum(p[1] for p in g)/len(g)))

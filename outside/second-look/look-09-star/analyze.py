"""Run python3 analyze.py beside star.csv and scan.c (Python >=3.12, clang).
Equal weights: CSV supplies no error bars. No external packages or network.
All searches and frequency refinements are made within one band at a time.
"""
from math import *
from statistics import mean,stdev
from collections import Counter
import csv, ctypes as ct, os, subprocess
from pathlib import Path
os.environ["TMPDIR"]=str(Path.cwd())
subprocess.run(["clang","-O3","-ffast-math","-march=native","-shared","-fPIC","scan.c","-o","scan.so"],check=True)
D=ct.c_double
def arr(x):return (D*len(x))(*x)
lib=ct.CDLL('./scan.so')
data={}
for k,t,y in list(csv.reader(open('star.csv')))[1:]:
 a,b=data.setdefault(k,([],[]));a.append(float(t)-59000);b.append(float(y))
def search(t,y,hi=30,os=5,lo=None,N=10):
 span=max(t)-min(t);df=1/(os*span);lo=lo or 1/span
 n=int((hi-lo)/df)+1;out=(D*n)()
 lib.scan(len(t),arr(t),arr(y),D(lo),D(df),n,out)
 peaks=[]
 for i in sorted((j for j in range(1,n-1) if out[j]>=out[j-1] and out[j]>out[j+1]),key=out.__getitem__,reverse=True):
  f=lo+i*df
  if all(abs(f-p[0])>1/span for p in peaks):
   peaks.append((f,out[i]))
   if len(peaks)==N:break
 return peaks
def solve(cols,y):
 n=len(cols);a=[[sumprod(x,z) for z in cols+[y]] for x in cols]
 for i,row in enumerate(a):
  p=row[i];row[:]=[x/p for x in row]
  for j,b in enumerate(a):
   if i!=j:
    p=b[i];b[:]=[x-p*z for x,z in zip(b,row)]
 return [row[-1] for row in a]
terms=[(1,0),(0,1),(-1,1),(1,1),(2,0),(2,1),(2,-1),(0,2),(1,2),(-1,2),(3,0)]
def freqs(ab,ts=terms):
 return [sumprod(pair,ab) for pair in ts]
def model(t,y,ab,ts=terms,extra=(),refine=True):
 # Variable projection: solve linear coefficients, update base frequencies
 # with the derivative columns projected off all linear columns.
 center=mean(t)
 u=[x-center for x in t]
 for it in range(8):
  cols=[[1.]*len(t)]
  for f in freqs(ab,ts)+list(extra):
   a=[2*pi*f*x for x in u];cols.extend([[cos(q) for q in a],[sin(q) for q in a]])
  b=solve(cols,y)
  r=[v-sumprod(row,b) for v,row in zip(y,zip(*cols))]
  amps=[hypot(x,z) for x,z in zip(b[1::2],b[2::2])]
  der=[[0.]*len(t) for _ in ab]
  for l,pair in enumerate(ts):
   j=1+2*l
   d=[2*pi*x*(b[j+1]*c-b[j]*s) for x,c,s in zip(u,cols[j],cols[j+1])]
   for h,v in enumerate(pair):
    if v:der[h]=[x+v*z for x,z in zip(der[h],d)]
  if not refine or it==7:break
  delta=solve(cols+der,r)[-len(ab):]
  if max(map(abs,delta))<1e-10:break
  ab=[f+d for f,d in zip(ab,delta)]
 return ab,amps,r,b,cols+der
def flux(y):
 a=[10**(-0.4*v) for v in y];m=mean(a);return [v/m-1 for v in a]
def errors(t,r,c):
 # night cluster sandwich covariance for all parameters
 n=len(c);N=len(t)
 a=[[sumprod(x,z) for z in c]+[float(i==j) for j in range(n)] for i,x in enumerate(c)]
 for i,row in enumerate(a):
  p=row[i];row[:]=[x/p for x in row]
  for j,b in enumerate(a):
   if i!=j:
    p=b[i];b[:]=[x-p*z for x,z in zip(b,row)]
 h={}
 for x,v,row in zip(t,r,zip(*c)):
  day=floor(x)
  if day not in h:h[day]=[0.]*n
  h[day]=[u+z*v for u,z in zip(h[day],row)]
 # small-sample correction
 factor=len(h)/(len(h)-1)*N/(N-n)
 s=[[sumprod(row[n:],v) for v in h.values()] for row in a]
 return [[factor*sumprod(x,z) for z in s] for x in s]
def order(n,ab):
 return [(i,j) for i in range(-n,n+1) for j in range(-n,n+1) if abs(i)+abs(j)==n and i*ab[0]+j*ab[1]>0]
all3=terms+[(0,3)]


def blind(t,y):
 # Allow up to 60 cycles/day. Refine the largest peak off-grid after each scan.
 r=y; bases=[]
 for i in range(2):
  p=search(t,r,hi=60,os=6,N=4)
  trials=ceil(6*60*(max(t)-min(t)))
  # Approximate Gaussian white-noise reference. Treat previous frequency
  # as fixed; no claim about correlated errors or adaptive search histories.
  print('peaks and variance fractions',p,'grid p reference',
        min(1,trials*(1-p[0][1])**((len(t)-3-2*i)/2)))
  bases.append(p[0][0])
  ts=[(1,)] if i==0 else terms[:2]
  bases,A,r,_,_=model(t,y,bases,ts)
  print('refined',bases,'amplitudes',A,'residual sd',stdev(r))
 print('residual after two',search(t,r,60,N=4))
 return bases

def stats(t,y,ab,ts,extra,gaia):
 ab,A,r,b,c=model(t,y,ab,ts,extra)
 E=errors(t,r,c)
 print('frequencies',ab,'SE',*[sqrt(E[i][i]) for i in (-2,-1)],
       'periods',*[1/x for x in ab],'ratio',ab[0]/ab[1],
       '3a/2 - b',1.5*ab[0]-ab[1],'residual sd',stdev(r))
 print('term    cycles/d   semi-amp and night SE in mmag, approximate raw p')
 for i,(label,amp,f) in enumerate(zip(ts+extra,A,freqs(ab,ts)+extra)):
  u=2*i+1;v=u+1
  x,z=b[u:v+1]
  a,d,e=E[u][u],E[v][v],E[u][v]
  err=sqrt(x*x*a+z*z*d+2*x*z*e)/amp
  W=(d*x*x+a*z*z-2*e*x*z)/(a*d-e*e)
  p=exp(-W/2) # asymptotic two-coefficient Wald test
  if gaia and i>=2:
   # For small Gaia sample use partial F(2,N-k), locally linearized;
   # reoptimize both frequencies in reduced model.
   rr=model(t,y,ab,ts[:i]+ts[i+1:])[2]
   p=(stdev(r)/stdev(rr))**(len(t)-len(c))
  if i<2:p=float('nan') # blind peaks evaluated separately
  print('%10s %11.6f %7.2f +- %.2f  %.3g %s'%(str(label),f,amp*1000,
         err*1000,p,'*' if p<.05/len(ts) and i<len(ts) else ''))
 return ab,r

def cv(t,y,ab):
 # Compare equal-size templates. Folds by day, re-fit frequencies locally
 # in training data, conditional on the peak neighborhoods found earlier.
 z=flux(y)
 for label,fs,ts in [
  ('single',ab[:1],[(i,) for i in range(1,9)]),
  ('double',[ab[0]/2],[(i,) for i in range(1,9)]),
  ('separate',ab,[(i,0) for i in range(1,5)]+[(0,i) for i in range(1,5)]),
  ('mixed',ab,terms[:8])]:
  sq=0
  for fold in range(5):
   train=[(u,v) for u,v in zip(t,z) if floor(u)%5!=fold]
   x,w=map(list,zip(*train))
   fitted,_,_,b,_=model(x,w,fs,ts)
   m=mean(x)
   for u,v in zip(t,z):
    if floor(u)%5!=fold:continue
    pred=b[0]
    for i,f in enumerate(freqs(fitted,ts)):
     angle=2*pi*f*(u-m)
     pred+=b[2*i+1]*cos(angle)+b[2*i+2]*sin(angle)
    sq+=(v-pred)**2
  print('held-night flux RMS %',label,100*sqrt(sq/len(t)))

def maxpower(t,y):
 span=max(t)-min(t)
 count=int(6*(60*span-1))+1
 out=(D*count)()
 lib.scan(len(t),arr(t),arr(y),D(1/span),D(1/(6*span)),count,out)
 return max(out)

def gaia_check(t,y,ab):
 # Wild bootstrap: keep times and within-day residual patterns together.
 # Test for one extra arbitrary frequency, including the look-elsewhere cost.
 from random import Random
 rng=Random(991)
 for j,ts in enumerate([[(1,)],terms[:2]],1):
  fs,_,r,_,_=model(t,y,ab[:j],ts)
  obs=maxpower(t,r)
  ge=0
  for _ in range(199):
   signs={d:rng.choice([-1,1]) for d in sorted(set(map(floor,t)))}
   z=[v-e+signs[floor(u)]*e for u,v,e in zip(t,y,r)]
   trial=model(t,z,fs,ts)[2]
   ge+=maxpower(t,trial)>=obs
  print('Gaia day sign test for blind peak',j+1,obs,ge,'of 199')

def free_check(t,y,ab,ts,extra):
 # Release both combination frequencies, leaving other terms constrained.
 loose=[(i,j,0,0) for i,j in ts]
 loose[2:4]=[(0,0,1,0),(0,0,0,1)]
 fs,_,r,_,_=model(t,y,ab+freqs(ab,ts[2:4]),loose,extra)
 print('free a,b,difference,sum',fs,'departures in resolution elements',
       [(f-g)*(max(t)-min(t)) for f,g in zip(fs[2:],freqs(fs[:2],ts[2:4]))])
 print('residual sd with free sum/difference',stdev(r))

for k,(t,y) in data.items():
 print('\n',k,len(t),flush=True)
 gaia=k=='Gaia G'
 ab=blind(t,y)
 ts=all3 if gaia else all3+order(4,ab)
 if gaia:gaia_ab=ab
 cv(t,y,ab)
 print('all data, no nuisance terms',model(t,y,ab,ts)[:2])
 if not gaia:
  # Sensitivity to the handful of very dense nights. Drop them in the
  # coefficient table. The blind search and validation above used them.
  count=Counter(map(floor,t))
  t,y=map(list,zip(*[(x,v) for x,v in zip(t,y) if count[floor(x)]<20]))
 print('table N',len(t))
 extra=[]
 if not gaia:
  print('after combinations',search(t,model(t,y,ab,ts)[2],60,N=5))
  # Near lunar-day and sidereal-day frequencies; descriptive controls.
  # Track three more residual peaks, without assuming stellar origin.
  extra=[1-1/29.53059,1.002738]
  for _ in range(3):
   peaks=search(t,model(t,y,ab,ts,extra)[2],60,N=3)
   print('residual peaks',peaks)
   extra.append(peaks[0][0])
 ab,r=stats(t,y,ab,ts,extra,gaia)
 free_check(t,y,ab,ts,extra)
 remaining=search(t,r,60,N=4)
 print('remaining',remaining)
 trials=ceil(5*60*(max(t)-min(t)))
 dof=len(t)-3-2*(len(ts)+len(extra))-2
 print('approx residual grid p reference',min(1,trials*(1-remaining[0][1])**(dof/2)))
 print('relative flux semi-amplitudes % (difference, sum)',
       [100*x for x in model(t,flux(y),ab,ts,extra)[1][2:4]])
 print('half frequency amplitude mmag',1000*model(t,y,ab,ts,extra+[ab[0]/2])[1][-1])

gaia_check(*data["Gaia G"],gaia_ab)

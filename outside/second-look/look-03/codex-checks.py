"""Numerical diagnostics. Run python3 checks.py from the supplied folder.
Intervals are exploratory percentile ranges conditional on model and scale.
"""
from profile_test import *
random.seed(233)
def ci(a):
 q=quantiles(a,n=40)
 return round(q[0],3),round(q[-1],3)
def boot(a):
 return ci([med(random.choices(a,k=len(a))) for _ in range(5000)])
ss=list(stars())
sw=[s[3] for s in ss]
ys=list(range(60,98))
p,rs,amps,ww=trail(ys,details=True)
print('field median, maximum, scale',bg,max(v),scale)
print('width, full bow, RMS, median fitted height, c,m,q')
for lo,hi in [(60,97),(57,98),(64,97),(64,94)]:
 print(lo,hi,trail(range(lo,hi+1)))
print('straight',trail(ys,linear=True))
for b in (3500,3900):print('background',b,trail(ys,b))
print('control' ,len(ss),summary(sw),boot(sw),sum(w<=K*p[2] for w in sw))
for lo,hi in [(60,69),(71,76),(88,96)]:
 print(lo,hi,med(amps[lo-60:hi-59]),'median net sum',med([sum(a[y][round(ref(y))-2:round(ref(y))+3])-5*bg for y in range(lo,hi+1)]))
for n in [2,4,6]:
 chunks=[ys[i:i+n] for i in range(0,len(ys),n)]
 est=[trail([j for j in ys if j not in g]) for g in chunks]
 print('omit blocks',n)
 for vals in list(zip(*est))[:2]:print(min(vals),max(vals),stdev(vals)*(len(vals)-1)/sqrt(len(vals)))
def model(w):
 def resid(c,m,q):
  rs=[]
  for y in ys:
   x=round(ref(y));t=(y-77.5)/20.5
   mu=c+m*t+q*t*t
   dd=hypot(1,(m+2*q*t)/20.5)
   rs.extend(row([(i,a[y][i]) for i in range(x-2,x+3)],mu,w/K*dd,bg)[0])
  return rs
 return rms(resid(*fit(resid,[p[0],p[1],p[3]])))
print('fixed',[(z,model(z)) for z in (2.03,2.6,2.8,med(sw))])
for g in [ss,[s for s in ss if 6500<s[2]<9000],[s for s in ss if 1500<s[-1][-1]<6000],[s for s in ss if hypot(s[0]-81,s[1]-77)<55]]:
 print('stars',summary([s[3] for s in g]))
print('peak',max(a[y][x] for y in ys for x in range(round(ref(y))-2,round(ref(y))+3)))
print('pairs',[(d,sum(a[y][x]==a[y][x+1] for y in range(190) for x in range(d,189,2)),len(range(d,189,2))*190) for d in range(2)])
# Fit 5 pixel rows independently with 3 free parameters, compared with horizontal stellar core cuts
def single(r):
 def fn(mu,s):
  if s<.2:return [1e4]*5
  return row(list(enumerate(r)),mu,s,bg)[0]
 mu,s=fit(fn,[2.,.7])
 return s,rms(fn(mu,s)),mu
sr=[single(a[y][x-2:x+3]) for x,y,*_ in ss]
tr=[single(a[y][round(ref(y))-2:round(ref(y))+3]) for y in ys]
print('row width',summary([r[0]*K for r in sr]),summary([r[0]*K for r in tr]))
for g in [tr,sr]:
 vals=[r[1] for r in g]
 print('row roughness',summary(vals),boot(vals))
print('sigma_bg',med(abs(z-bg) for z in v)*1.4826)
for i in [0,1]:
 print('differences',[(d,mean(a[y][x]==a[y+i][x+1-i] for y in range(189) for x in range(189) if (x if i==0 else y)%2==d and a[y][x]<4200 and a[y+i][x+1-i]<4200)) for d in (0,1)])
# moving block (noncircular) resampling of consecutive rows
def block_idx(n=4):
 return [i+j for i in random.choices(range(39-n),k=(37+n)//n) for j in range(n)][:38]
for n in [4]:
 boots=[]
 for k in range(1000):
  ids=block_idx(n)
  if len(set(ids))<14:continue
  w,bow=trail([ys[i] for i in ids])[:2]
  mstar=med(random.choices(sw,k=len(sw)))
  rt=med([tr[i][1] for i in ids])
  sg=med([s[1] for s in random.choices(sr,k=len(sr))])
  boots.append((w,bow,w/mstar,rt,sg,rt-sg))
 print('blocks',n,len(boots),[ci(vals) for vals in zip(*boots)])

def edge(r):
 i=r.index(max(r))
 assert i in (1,2,3)
 return ((r[i-1]+r[i+1])/2-bg)/(r[i]-bg)
vs=[edge(a[y][x-2:x+3]) for x,y,*_ in ss]
vt=[edge(a[y][round(ref(y))-2:round(ref(y))+3]) for y in ys]
print('neighbor statistic, controls then streak',summary(vs),summary(vt))
print('maximum including end blend',max(a[y][x] for y in range(56,100) for x in range(round(ref(y))-2,round(ref(y))+3)))
print('matched in B, C, both, either (N, min, quartiles, maximum and number as narrow as line)')
import match

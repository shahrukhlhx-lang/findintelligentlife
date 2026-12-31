from report import *
# Conditional randomization test without source finding. Fixed 1' tiles, cap at
# nine photons. Along-scan permutation at fixed cross-scan coordinate.
def permute(z):
 l,i,r,x,y,*_=z
 counts=Counter((floor(u*a+v*b),floor(-v*a+u*b)) for a,b,e,*_ in E0 if band(e,i))
 pmf={0:1};observed=0;mean=0;area=0
 for b in range(-25,25):
  row=[];n=0
  for a in range(-25,25):
   if hypot(a+.5,b+.5)>25-sqrt(.5):continue
   d=hypot(a+.5-u*x-v*y,b+.5+v*x-u*y)
   if r<d<=1.5*r or d>3*r:continue
   k=min(9,counts[a,b]);row.append(k)
   if d<=r:n+=1;observed+=k
  if n==0:continue
  area+=n
  mean+=sum(row)*n/len(row)
  # number of subsets of each size giving a particular sum
  t=[Counter() for _ in range(n+1)];t[0][0]=1
  for k in row:
   for j in range(n,0,-1):
    for h,c in t[j-1].items():t[j][h+k]+=c
  new=defaultdict(float);cnt=comb(len(row),n)
  for h,c in t[n].items():
   for w,p in pmf.items():new[w+h]+=p*c/cnt
  pmf=new
 p=sum(w for h,w in pmf.items() if h>=observed)
 return area,observed,mean,p,min(1,p*T)
if __name__=='__main__':
 print(permute(M[0]))
if __name__=='__main__':
 z=peaks(U,cut,2.4)[2];l,i,r,x,y,k,m,f,q=z
 print('S3 edge event counts')
 for name,filt in [('raw',lambda p:True),('drop burst',lambda p:p[3]!=692036543.8),('grade band',lambda p:p[2]>=.3),('drop crowded frames',lambda p:sm[p[3]]<5)]:
  h=[p for p in S if hypot(*p[:2])<=R and band(p[2],0) and filt(p)]
  print(name,stats(*[sum(group(D(p,(x,y)),r)==a for p in h) for a in range(2)],f))
 c=convert(x,y,1)
 print('S3 sky in E, full disk, 0.2-0.5, 0.5-2')
 for i in (0,4):
  print(stats(*[sum(group(D(p,c),r)==a and band(p[2],i) for p in E0) for a in range(2)],1/6.75))
 print('S3 visits',Counter(int(p[3]>692000000) for p in S if hypot(*p[:2])<=R and band(p[2],0) and D(p,(x,y))<=r))
 print('S3 maximum counts in 30 arcsec radius',maxdisk([p for p in S if hypot(*p[:2])<=R and band(p[2],0) and D(p,(x,y))<=r],(x,y),r))
 print('M1 sensitivity to response')
 row=next(a for a in csv.DictReader(open('comparison.csv')) if a['id']=='M1')
 excess=float(row['E_net'])
 for h,ratio,vg in [(18,7,.9),(26,10,.763),(35,15,.55)]:
  t=depth(4.5,-7.5,h)
  print(h,ratio,vg,t,excess*2258*vg/(ratio*t))
 # At least one of three comparable interior points contributing 160 net
 # counts would have to put >=54 expected counts into the disk.
 prob=1-1/sqrt(1+3*((.5-sqrt(2)*.05)/.25)**2)
 mu=160/3*prob
 print('M1 point scenario, minimum expected brightest core, Poisson lower tail through 15',mu,sum(exp(-mu)*mu**k/factorial(k) for k in range(16)))
 print('M1 total trial count, unmasked p',T,T*10**next(z[0] for z in W if z[1:5]==M[0][1:5]))
 print('eligible counts',len(E0),len(S0),'mask centers',len(mask))

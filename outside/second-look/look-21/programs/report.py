from peaks import *
from exposure import depth,G,u,v
from functools import lru_cache
W=scan(2);M=scan(3);U=scan(1)
cut=log10(.05/T)
P=peaks([z for z in W if z[2]<1],cut,2.4)
B=peaks([z for z in W if z[2]>=1],cut,1.8)
mask=[tuple(map(float,u.split())) for u in open('mask.txt')]
def tab(name,cols,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f);w.writerow(cols.split())
  for row in rows:w.writerow([float('%.7g'%a) if isinstance(a,float) else a for a in row])
def catalog():
 for name,A,j in [('E',P,0),('B',B,0),('M',peaks(M,-6,1.3),0),('core',[next(z for z in M if z[2]==2.5)],0),('inner',[next(z for z in M if z[2]==4)],0),('E23a',[next(a for a in W if a[2]<=.5 and D(a[3:5],P[22][3:5])<1)],0),('E23b',[next(a for a in W if a[2]<=.5 and D(a[3:5],(7.66666667,10.75))<.05)],0),('S',peaks(U,cut,2.4),1)]:
  for n,(l,i,r,x,y,k,m,f,q) in enumerate(A,1):
   yield (name if len(name)>1 else name+str(n)),*sky(x,y,j),r,*bands[i],k,m*f,m,f,10**l,min(1,T*10**l),x,y,q
def tail(k,m,f):
 p=f/(1+f)
 if k==0 or p==0:return 1.
 a=exp(lgamma(k+m+1)-lgamma(k+1)-lgamma(m+1)+k*log(p)+m*log1p(-p))
 b=a
 while m and a>b*1e-14:
  k+=1;a*=f*m/k;m-=1;b+=a
 return min(1.,b)
def stats(k,m,f):
 return k,f*m,k-f*m,sqrt(k+f*f*m),tail(k,m,f)
R=11.5
def convert(x,y,j):return xy(*sky(x,y,j),1-j)
def D(a,b):return hypot(a[0]-b[0],a[1]-b[1])
def nearest(p):return min(D(p,a) for a in mask)
@lru_cache(None)
def Texp(d):
 x=-v*d/25;y=u*d/25
 return tuple(depth(x,y,26,h,c) for h,c in [(-1,0),(0,0),(1,0),(-1,1),(-1,2)])
def grid():
 for a in range(-250,250):
  x=(a+.5)/10
  for b in range(-250,250):
   y=(b+.5)/10
   if hypot(x,y)>25:continue
   s=convert(x,y,0)
   yield x,y,nearest((x,y)),Texp(round((-v*x+u*y)*25)),hypot(*s)
E0=[p for p in E if hypot(*p[:2])<=25]
S0=[(*convert(*p[:2],1),*p[2:]) for p in S if hypot(*p[:2])<=R]
sm=Counter(p[3] for p in S)
tm=(min(p[3] for p in E)+max(p[3] for p in E))/2
from exposure import axis,avg,L
# along-track telescope location at exact mid-time
mid=avg(u*axis(p)[0]+v*axis(p)[1]+L[30][2]*(tm-p[3]) for p in G[30])
def midpass(x,y):
 h=26
 b=-v*x+u*y-L[30][3];w=hypot(h,b);q=sqrt(max(0,31**2-b*b))
 z=max(-q,min(q,mid-u*x-v*y))
 return h*h/w*(atan(q/w)-atan(z/w))/L[30][2]
# remove 5 most hard-rich passes (5-10 keV fraction among field events)
bad=sorted([i for i,g in enumerate(G) if len(g)>100],key=lambda i:sum(p[2]>=5 for p in G[i])/len(G[i]))[-5:]
hardtimes={p[3] for i in bad for p in G[i]}
def split(p):
 i=0 if p[2]<.5 else 1 if p[2]<1 else 2 if p[2]<2 else 3
 yield 'band'+str(i)
 if band(p[2],4):yield '0.5-2'
 if band(p[2],5):
  yield 'soft'
  if p[3] not in hardtimes:yield 'quiet'
  yield 'cam'+str(p[5])
  yield 'late' if p[3]>=tm else 'early'
  if p[5] not in (5,7):yield 'without57'
  if hypot(p[8]-192,p[9]-192)<150:yield 'innerCCD'
  if p[6]==0x7000002:yield 'commonflag'
  if p[7]==1:yield 'singles'
 if 5<=p[2]<=10:yield 'hard5'
def group(d,r):return 0 if d<=r else 1 if 1.5*r<d<=max(3*r,3.) else 2
def diag(name,z,g,rad=.75):
 l,i,r,x,y,*_=z
 count=[Counter(),Counter()];A=[[0.]*6 for _ in range(2)]
 for a,b,n,t,s in g:
  if n<rad:continue
  j=group(hypot(a-x,b-y),r)
  if j==2:continue
  for k,d in enumerate((*t,1)):A[j][k]+=d
  shift=midpass(a,b)
  A[j][1]-=shift;A[j][2]+=shift
 f=[a/b for a,b in zip(*A)]
 for p,n in ev:
  j=group(hypot(p[0]-x,p[1]-y),r)
  if j==2 or n<rad:continue
  count[j].update(split(p))
  if band(p[2],i):count[j]['peak']+=1
 for key in ['peak','soft','0.5-2',*['band%d'%i for i in range(4)],'hard5',*['cam%d'%i for i in range(1,8)],'early','late','quiet','without57','innerCCD','commonflag','singles']:
  k=1 if key=='early' else 2 if key=='late' else 4 if key=='cam2' else 3 if key.startswith('cam') else 0
  result=stats(count[0][key],count[1][key],f[k])
  yield name,rad,key,*result,(min(1,result[-1]*T) if key=='peak' else ''),f[k],f[5],A[0][5]*.01,A[0][0]/A[0][5]
def maxdisk(h,c,r,rr=.5):
 # Maximum core in search area with step .10 arcmin
 grid=Counter()
 for a,b,*_ in h:
  for i in range(ceil((a-rr)*10),floor((a+rr)*10)+1):
   for j in range(ceil((b-rr)*10),floor((b+rr)*10)+1):
    if hypot(a-i/10,b-j/10)<=rr and D(c,(i/10,j/10))<=r:grid[i,j]+=1
 return max(grid.values(),default=0)
def shape(name,z):
 l,i,r,x,y,k,m,f,q=z
 rr=.5;c=x,y
 h=[p for p,n in ev if band(p[2],i) and n>=.75 and D(p,c)<=r]
 cores=[a for a in mask if D(a,c)<=r+.75]
 b=[p for p,n in ev if band(p[2],i) and min([D(p,a) for a in cores]+[99])<=.75]
 # King beta 1.5, normalized 2D
 def enc(t):return 1-1/sqrt(1+3*(t/.25)**2)
 return name,len(cores),len(b),len(b)*(1/enc(.75)-1),len(h),maxdisk(h,c,r),enc(.5-sqrt(2)*.05)
def swift(name,z,g,wide=True):
 _,_,r,x,y,*_=z
 if not wide:r=.5
 c=x,y
 # azimuthal control weighting in 1 arcmin off-axis bins
 rho=hypot(*convert(x,y,0));dmin=max(0,rho-r);dmax=min(R,rho+r)
 if dmin>=dmax:
  yield name,'outside',rho,*['']*14;return
 def region(p,n,s):
  d=D(p,c)
  if s>R or n<(.75 if wide else 0):return -1
  if d<=r:return 0
  if d>1.25*r and n>=.75 and floor(dmin)<=s<ceil(dmax):return 1
  return -1
 t=defaultdict(float);a=[Counter(),Counter()]
 for xx,yy,n,ds,s in g:
  j=region((xx,yy),n,s)
  if j<0:continue
  a[j][int(s)]+=1
  if j==0:t[int(s)]+=ds[0]
 if not sum(a[0].values()):return
 f={b:k/a[1][b] for b,k in a[0].items() if a[1][b]}
 for i in [4,6] if not wide else [4]:
  for clean in ([False,True] if wide else [False]):
   result=[]
   for j,events in enumerate([ev,sv]):
    k=0;b=var=0
    for p,n in events:
     if not band(p[2],i) or (j and clean and sm[p[3]]>=5):continue
     s=hypot(*convert(*p[:2],0));h=region(p,n,s)
     if h==0:k+=1
     if h==1:
      zf=f.get(int(s),0);b+=zf;var+=zf*zf
    result.extend([k,b,k-b,sqrt(k+var)])
   et=sum(t.values())/sum(a[0].values())
   vig=sum(k/(1+((b+.5)/16)**2) for b,k in a[0].items())/sum(a[0].values())
   fac=2258*vig/(10*et)
   yield name,str(bands[i]),rho,clean,sum(a[0].values())/100,et,vig,*result[:4],result[2]*fac,result[3]*fac,*result[4:]
def profiles():
 for n,z in enumerate(P,1):
  l,i,r,x,y,k,m,f,q=z
  h=[p for p in E0 if band(p[2],i) and D(p,(x,y))<=.5]
  a=sum(p[0] for p in h)/len(h);b=sum(p[1] for p in h)/len(h)
  # restrict profile aperture to fully observed radius
  outer=min(.75,25-hypot(a,b))
  if outer<=.25:continue
  ds=[D(p,(a,b)) for p in E0 if band(p[2],i)]
  h0=sum(d<=.25 for d in ds);h1=sum(d<=outer for d in ds)
  bg=m*f*(outer/r)**2
  model=.5/(1-1/sqrt(1+3*(outer/.25)**2))
  p=model+(min(1,bg/h1))*(.25**2/outer**2-model)
  yield 'E%d'%n,*sky(a,b),outer,h0,h1,bg,h1*p,sum(comb(h1,j)*p**j*(1-p)**(h1-j) for j in range(h0+1))
if __name__=='__main__':
 tab('profiles','id centroid_ra centroid_dec outer_arcmin inner15_count outer_total expected_bg expected_inner15_point local_lower_tail',profiles())
 tab('trials','name number',[('geometric',N[0]),('weighted',N[0]),('swift_both',N[1]),('masked',nbroad),('total',T)])
 tab('detections','id ra dec radius_arcmin low_keV upper_keV on background off area_ratio local_p bonferroni_p x y quality',catalog())
 g=list(grid());ev=[(p,nearest(p)) for p in E0];sv=[(p,nearest(p)) for p in S0]
 broad=[('E23',P[22]),('M1',M[0]),('core',next(z for z in M if z[2]==2.5)),('inner',next(z for z in M if z[2]==4))]+[('B%d'%i,z) for i,z in enumerate(B,1)]+[('M%d'%i,z) for i,z in enumerate(peaks(M,-6,1.3),1) if i>1]
 tab('checks','id mask_arcmin selection count background excess sigma_count local_p peak_bonferroni_p exposure_ratio area_ratio area_arcmin2 mean_seconds',(row for name,z in broad for rad in ([.75,0,1.25] if name=='M1' else [.75,0]) for row in diag(name,z,g,rad)))
 tab('shape','id masked_peaks nearby_core_counts estimated_wings residual peak_30arcsec expected_min_fraction',(shape(name,z) for name,z in broad))
 tab('comparison','id band offaxis clean area seconds vignette E E_bg E_net E_error predicted_swift stat_error S S_bg S_net S_error',(row for name,z in broad[1:]+[('E%d'%i,z) for i,z in enumerate(P,1)] for row in swift(name,z,g,not name.startswith('E'))))

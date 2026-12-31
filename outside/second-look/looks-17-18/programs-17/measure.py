from frames import *
def world(h,x,y):
 # 1-based FITS, TPV to fourth order, inverse tangent projection
 x-=h['CRPIX1'];y-=h['CRPIX2']
 u,v=[h['CD%d_1'%i]*x+h['CD%d_2'%i]*y for i in (1,2)]
 def pv(i,a,b):
  r=hypot(a,b)
  return radians(sum(h.get('PV%d_%d'%(i,j),0)*t for j,t in enumerate([1,a,b,r,a*a,a*b,b*b,a**3,a*a*b,a*b*b,b**3,r**3,a**4,a**3*b,a*a*b*b,a*b**3,b**4])))
 a,b=pv(1,u,v),pv(2,v,u)
 d=radians(h['CRVAL2']);c=cos(d)-b*sin(d)
 return h['CRVAL1']+degrees(atan2(a,c)),degrees(atan2(sin(d)+b*cos(d),hypot(a,c)))
def position(h,x,y):
 ra,dec=world(h,x,y)
 return (x+1536.5-h['CRPIX1'],y+1540.5-h['CRPIX2'],ra,dec,(ra-129.667)*3600*cos(radians(34.586)),(dec-34.586)*3600)
def data(n):
 h,w,l,d,m,s=frames[n]
 def val(x,y):
  a=d[(y-1)*w+x-1]-m
  return a if isfinite(a) else 0
 # estimate local sky by clipped mean in sidebands
 bg=[val(x,y) for x in range(1,w+1) for y in [*range(32,40),*range(52,60)] if abs(val(x,y))<3*s]
 b=mean(bg)
 return h,w,s,m+b,lambda x,y:val(x,y)-b
def search(n):
 h,w,s,m,a=data(n)
 result=[]
 for x0 in range(22,69,3):
  weights=[exp(-.5*((x-x0)/13)**2) for x in range(1,w+1)]
  err=s*sqrt(sum(t*t for t in weights))
  r=[sum(a(x,y)*t for x,t in enumerate(weights,1))/err for y in range(40,52)]
  result.append(max((sum(r[i:j])/sqrt(j-i+(j-i)**2*sum(weights)**2/(16*w*sum(t*t for t in weights))),x0,i+40,j+39) for i in range(7) for j in range(max(i+1,5),13) if i+j in range(10,15)))
 return max(result)
if __name__=='__main__':
 for n in range(len(files)):
  h,w,s,m,a=data(n)
  sn,x0,y1,y2=search(n)
  if h['FIELDID']!=664 and sn<4:continue
  print('%2d %4.1f %2d %2d %2d'%(n,sn,x0,y1,y2),'%4d %4d'%position(h,45.5,45.5)[:2], ' '.join('%4.1f'%(sum(a(x,y) for x in range(20,71))/s/sqrt(51)) for y in range(41,51)), ' |',' '.join('%3d'%sum(a(x,y) for y in range(y1,y2+1) for x in range(i,i+5)) for i in range(1,85,5)))

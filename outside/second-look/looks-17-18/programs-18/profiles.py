"""Gaussian profile diagnostics. Coordinates in zero-based pixels, x west, y north."""
from survey import *
def beam(h):
    return h['BMAJ']*3600,h['BMIN']*3600,h['BPA']
def coeff(a,b,p):
    s,c=sin(radians(p)),cos(radians(p))
    u,v=4*log(2)/a**2,4*log(2)/b**2
    return u*s*s+v*c*c,u*c*c+v*s*s,2*s*c*(v-u)
def widths(g,h,j):
    d=hypot(g-h,j)
    return sqrt(8*log(2)/(g+h-d)),sqrt(8*log(2)/(g+h+d)),degrees(atan2(j,g-h))/2
def fit(a,x,y,b,psf=(2.7,1.85,25),free=True,partner=None):
    data=[(i,j,a[(y+j)*W+x+i]-b) for j in range(-4,5) for i in range(-4,5)
          if 0<=x+i<W and 0<=y+j<L and (not partner or hypot(x+i-partner[0],y+j-partner[1])>2)]
    start=[0.,0.,*coeff(*psf)]
    def score(u,v,g,h,t):
        if abs(u)>1.45 or abs(v)>1.45 or min(g,h)<0.07 or g*h-t*t/4<.043: return (1e8,0)
        m=n=0.
        for i,j,z in data:
            dx,dy=i-u,j-v
            r=exp(-(g*dx*dx+h*dy*dy+t*dx*dy))
            m+=r*z
            n+=r*r
        return -max(m,0)**2/n,m/n
    val,amp=score(*start)
    steps=[.2,.2,.09,.09,.1][:5 if free else 2]
    for _ in range(55):
        old=val
        for l,s in enumerate(steps):
            a0=start[l]
            for sign in [1,-1]:
                trial=start.copy()
                trial[l]=a0+sign*s
                w,pk=score(*trial)
                if w<val: val,amp,start=w,pk,trial
        if old==val:
            if steps[0]<.0005:break
            steps=[s*.5 for s in steps]
    u,v,g,h,t=start
    return (x+u,y+v,amp,*widths(g,h,t))
if __name__=='__main__':
    for x,y in [(978,987),(1203,1418),(21,27),(365,954),(540,1200)]:
        for k,a in enumerate(A):
            b,n=ann(a,x,y)
            p=beam(H[k]) if k<4 else (2.7,1.85,25)
            r=fit(a,x,y,b,p)
            print(k+1,' '.join('%7.3f'%i for i in r),'int',round(prod(r[2:5])/prod(p[:2]),3), 'beam',*[round(i,2) for i in p],'sky',sky(*r[:2]))

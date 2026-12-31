"""Run with python3 survey.py in the FITS directory. No dependencies."""
import sys, array, csv, datetime
from math import *
from statistics import median,mean,stdev
def read(i):
    with open('vlass_%d.1.fits'%i,'rb') as f:
        h={}
        while True:
            c=f.read(80).decode('ascii')
            if c.startswith('END '): break
            if c[8]=='=':
                s=c[10:].split(' / ')[0].strip()
                try: v=float(s)
                except ValueError: v=s.strip("' ").strip()
                h[c[:8].strip()]=v
        f.seek((f.tell()+2879)//2880*2880)
        assert (h['BITPIX'],h['BUNIT'],h['BSCALE'],h['BZERO'])==(-32,'Jy/beam',1,0)
        a=array.array('f')
        a.fromfile(f,int(h['NAXIS1']*h['NAXIS2']))
        if sys.byteorder=='little': a.byteswap()
        return h,array.array('f',(1000*x for x in a))
H,A=map(list,zip(*(read(i) for i in range(1,5))))
W,L=int(H[0]['NAXIS1']),int(H[0]['NAXIS2'])
assert all((h['NAXIS1'],h['NAXIS2'],h['CTYPE1'],h['CTYPE2'])==(W,L,'RA---SIN','DEC--SIN') for h in H)
def sky(x,y,h=H[3]):
    u,v=(radians((z+1-h['CRPIX'+i])*h['CDELT'+i]) for z,i in [(x,'1'),(y,'2')])
    w=sqrt(1-u*u-v*v)
    d=radians(h['CRVAL2'])
    return h['CRVAL1']+degrees(atan2(u,w*cos(d)-v*sin(d))),degrees(asin(w*sin(d)+v*cos(d)))
A.append(array.array('f',(sum(z)/4 for z in zip(*A))))
def noise(vals):
    b=median(vals)
    return b,1.4826022185*median([abs(x-b) for x in vals])
def ann(a,x,y,r=50):
    vals=[]
    for j in range(max(y-r,0),min(y+r+1,L)):
        dx=isqrt(r*r-(j-y)**2)
        for i in range(max(x-dx,0),min(x+dx+1,W)):
            if (i-x)**2+(j-y)**2>=8**2:
                t=a[j*W+i]
                if isfinite(t): vals.append(t)
    return noise(vals)
def detect(k):
    a=A[k]
    s=noise([z for z in a[::13] if isfinite(z)])[1]
    print(k+1,'sigma',s,'nonfinite',sum(not isfinite(x) for x in a),'max',max(a),'min',min(a))
    peaks=[]
    for i,z in enumerate(a):
        if abs(z)<3.7*s or not isfinite(z): continue
        x,y=i%W,i//W
        sign=1 if z>0 else -1
        if any(sign*(a[j*W+t]-z)>0 for j in range(max(0,y-1),min(L,y+2)) for t in range(max(0,x-1),min(W,x+2))): continue
        b,n=ann(a,x,y)
        q=(z-b)/n
        peaks.append((q,k,x,y,z,b,n))
    print('min noise',min(t[-1] for t in peaks),'count',sum(t[0]>5 for t in peaks),'negative',sum(t[0]<-5 for t in peaks))
    return peaks
if __name__=='__main__':
    peaks=sorted(t for k in range(5) for t in detect(k))
    for q,k,x,y,z,b,n in reversed(peaks):
        if abs(q)>4.9: print('%5.1f %d %4d %4d %7.3f %6.3f %6.3f'%(q,k+1,x,y,z,b,n))

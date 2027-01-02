# Plan: pair-catch-plan.md. Measures all stars in the cut-outs. Our star goes into its own closed file (light-ours.csv); nothing about it is printed.
import csv,pathlib,sys,warnings,numpy as np,multiprocessing as mp
from astropy.io import fits
from astropy.wcs import WCS
from astropy import log; log.setLevel('ERROR')
from scipy.optimize import least_squares
warnings.filterwarnings('ignore'); D=pathlib.Path(__file__).resolve().parents[2]/'data/candidates/pair/catch'; ME='5683319842414951936'; SEEN='5683296301698391040'
def stars():
    R=list(csv.DictReader(open(D/'gaia.csv'))); f=lambda k:np.array([float(r[k]) if r[k] not in('','null') else np.nan for r in R]); ra,de,g,c=f('ra'),f('dec'),f('g'),f('bp_rp'); pr,pd=np.nan_to_num(f('pmra')),np.nan_to_num(f('pmdec')); ids=np.array([r['source_id'] for r in R]); cd=np.cos(np.radians(15.72)); x=(ra-139.95098)*cd*60; y=(de+15.71917)*60; i0=int(np.flatnonzero(ids==ME)[0]); ok=[]
    for i in range(len(g)):
        d=np.hypot(x-x[i],y-y[i])*60; o=np.arange(len(g))!=i; ok.append(not((o&(d<12)&(g<g[i]+2.5)).any() or (o&(d<16)&(g<g[i]+2)).any()))
    ok=np.array(ok); box=(abs(x)<4.5)&(abs(y)<4.5)&np.isfinite(c)&ok; st=box&(g>13.5)&(g<17.77)&(np.arange(len(g))!=i0); cmpr=st&(abs(g-g[i0])<1)&(abs(c-c[i0])<.4)&(ids!=SEEN)
    k=np.r_[i0,np.flatnonzero(st)]; return dict(id=ids[k],ra=ra[k],de=de[k],pr=pr[k],pd=pd[k],g=g[k],c=c[k],cmp=cmpr[k],ours_ok=ok[i0])
S=stars()
def ap(im,x,y,r,a,b):
    X,Y=int(round(x)),int(round(y)); h=int(b)+2; H,W=im.shape
    if X-h<0 or Y-h<0 or X+h>=W or Y+h>=H: return np.nan,np.nan,np.nan
    s=im[Y-h:Y+h+1,X-h:X+h+1]; yy,xx=np.mgrid[-h:h+1,-h:h+1]; dx,dy=x-X,y-Y; d=np.hypot(xx-dx,yy-dy); q=s[(d>=a)&(d<=b)]; q=q[np.isfinite(q)]
    if len(q)<60: return np.nan,np.nan,np.nan
    for _ in range(4): m,e=np.median(q),1.4826*np.median(abs(q-np.median(q))); q=q[abs(q-m)<3*e+1e-9]
    sky,sd=np.median(q),q.std(); o=(np.arange(5)-2)/5; w=np.zeros(s.shape)
    for u in o:
        for v in o: w+=np.hypot(xx+u-dx,yy+v-dy)<=r
    w/=25; n=w.sum(); k=w>0
    if not np.isfinite(s[k]).all(): return np.nan,np.nan,np.nan
    return float((w*(np.nan_to_num(s)-sky)).sum()),float(sd*np.sqrt(n)*np.sqrt(1+n/len(q))),float(s[k].max())
def fwhm(im,x,y):
    X,Y=int(round(x)),int(round(y)); h=6; s=im[max(Y-h,0):Y+h+1,max(X-h,0):X+h+1]
    if s.shape!=(13,13) or not np.isfinite(s).all(): return None
    yy,xx=np.mgrid[-h:h+1,-h:h+1]; b=np.median(s); p0=[s.max()-b,x-X,y-Y,1.0,b]
    try: r=least_squares(lambda p:(p[4]+p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/(2*p[3]**2))-s).ravel(),p0,max_nfev=60)
    except Exception: return None
    p=r.x; return (2.3548*abs(p[3]),X+p[1]-x,Y+p[2]-y) if p[0]>0 and abs(p[1])<4 and abs(p[2])<4 and .4<abs(p[3])<4 else None
def one(r):
    try:
        h=fits.open(D/'fits'/r['file'])[0]; H=h.header; im=np.pad(h.data.astype(float),60,constant_values=np.nan); # the ring may lie partly over the edge, the circle not
        t=float(r['mjd']); dt=(t-57388.5)/365.25; w=WCS(H); x,y=w.all_world2pix(S['ra']+S['pr']*dt/3.6e6/np.cos(np.radians(S['de'])),S['de']+S['pd']*dt/3.6e6,0); x=x+60; y=y+60
        sat=.8*min(float(H.get('SATURATE',60000)),60000); o=np.argsort(S['g']); o=[i for i in o if i and S['g'][i]<16.8]; F=[fwhm(im,x[i],y[i]) for i in o]; F=np.array([f for f in F if f])
        if len(F)<6: return r['file'],'few stars for sharpness',None
        m=np.median(F,0); x=x+m[1]; y=y+m[2]; fw=m[0]; gain=float(H.get('GAIN',2)); out=[]
        for i in range(len(x)):
            v=[]
            for k,mn in(((1.0,1.7),(.8,1.4),(1.25,2.1)) if r['source'].startswith('catalina') else ((1.5,2.5),(1.0,1.7),(2.0,3.3))): # main circle, smaller, larger (columns m15, m10, m20; Catalina after its one repair)
                f,e,p=ap(im,x[i],y[i],max(k*fw,mn),max(5*fw,8),max(9*fw,14)); v+= [round(-2.5*np.log10(f),5),round(1.0857*np.hypot(e,np.sqrt(max(f,0)/gain))/f,5)] if f>0 and p<sat else ['','']
            out.append([r['file'],r['source'],r['filter'],r['mjd'],r['maglimit'],round(fw,3),S['id'][i]]+v)
        return r['file'],'ok',out
    except Exception as e: return r['file'],'error '+str(e)[:60],None
if __name__=='__main__':
    print('ours passes the neighbour test',S['ours_ok'],'setting stars',len(S['g'])-1,'comparison stars',int(S['cmp'].sum())); R=[r for r in csv.DictReader(open(D/(sys.argv[1] if len(sys.argv)>1 else 'pictures.csv'))) if r['state']=='ok']; import collections; C=collections.Counter()
    hd='file source filter mjd maglimit fwhm star m15 e15 m10 e10 m20 e20'.split()
    with mp.Pool(4) as p, open(D/'light.csv','w') as a, open(D/'light-ours.csv','w') as b:
        A,B=csv.writer(a),csv.writer(b); A.writerow(hd); B.writerow(hd)
        for f,s,o in p.imap(one,R,8):
            C[f.split('__')[0],s]+=1
            for q in o or []: (B if q[6]==ME else A).writerow(q)
    print(*sorted(C.items()),sep='\n')

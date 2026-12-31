# d_detect.py : own detection of X-ray sources (0.5-4.5 keV) in the XMM picture and in 3 Chandra pictures; shapes from second moments; writes xsrc.csv
import csv,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter,convolve,maximum_filter
from scipy.stats import poisson,norm
warnings.filterwarnings('ignore')
RA,DE,R=123.8805,48.6871,.2; cd=np.cos(np.radians(DE))
def xmm(bands=(2,3,4)):
    C=E=None
    for c in('M1S001','M2S002','PNS003'):
        for b in bands:
            h=fits.open(f'raw/xmm_{c}_IMAGE_{b}000.fits.gz')[0]; d=h.data.astype(float); C=d if C is None else C+d; w=WCS(h.header).celestial
        e=fits.open(f'raw/xmm_{c}_EXPMAP3000.fits.gz')[0].data.astype(float)*(3 if c[0]=='P' else 1); E=e if E is None else E+e
    return C,E,w,abs(h.header['CDELT1'])*3600,(h.header.get('RA_PNT'),h.header.get('DEC_PNT'))
def chandra(o,bin=4):
    h=fits.open(f'raw/ch_{o}_evt2.fits.gz')[1]; H=h.header; d=h.data; k=(d['energy']>500)&(d['energy']<7000); x,y=d['x'][k],d['y'][k]
    i=[n for n in range(1,H['TFIELDS']+1) if H[f'TTYPE{n}'].lower() in('x','y')]; w=WCS(naxis=2); cx,cy=i
    s=H[f'TCDLT{cx}']; x0,y0=np.floor(x.min()),np.floor(y.min()); nx,ny=int((x.max()-x0)/bin)+1,int((y.max()-y0)/bin)+1
    C=np.histogram2d(y,x,bins=[ny,nx],range=[[y0-.5,y0-.5+ny*bin],[x0-.5,x0-.5+nx*bin]])[0]
    w.wcs.ctype=['RA---TAN','DEC--TAN']; w.wcs.crval=[H[f'TCRVL{cx}'],H[f'TCRVL{cy}']]; w.wcs.cdelt=[s*bin,H[f'TCDLT{cy}']*bin]; w.wcs.crpix=[(H[f'TCRPX{cx}']-x0+.5)/bin+.5,(H[f'TCRPX{cy}']-y0+.5)/bin+.5]
    E=(gaussian_filter(C,40/bin)>0.02*bin**2/16*0.5).astype(float); return C,E,w,abs(s)*3600*bin,(H['RA_PNT'],H['DEC_PNT'])
def disk(r): y,x=np.mgrid[-int(r)-1:int(r)+2,-int(r)-1:int(r)+2]; return (x*x+y*y<=r*r).astype(float)
def back(C,E,px,s=45):
    M=(E>0.02*E.max()).astype(float)
    for _ in range(4):
        B=gaussian_filter(C*M,s/px)/np.maximum(gaussian_filter(M,s/px),1e-3); K=disk(12/px); S=convolve(C,K); BB=convolve(B,K); M=((E>0.02*E.max())&(maximum_filter(poisson.isf(1e-3,np.maximum(BB,1e-3))<S,int(24/px)|1)==0)).astype(float)
    return B
def shape(C,B,x,y,px,rad=30):
    r=rad/px; y0,x0=int(y),int(x); n=int(r)+2; yy,xx=np.mgrid[max(0,y0-n):y0+n+1,max(0,x0-n):x0+n+1]; ok=(yy<C.shape[0])&(xx<C.shape[1]); yy,xx=yy[ok],xx[ok]; c,b=C[yy,xx],B[yy,xx]
    def mom(c):
        a,bb=x,y
        for _ in range(8):
            k=np.hypot(xx-a,yy-bb)<r; g=np.exp(-.5*((xx-a)**2+(yy-bb)**2)/(10/px)**2)*k; v=(c-b)*g; s=v.sum(); 
            if s<=0: break
            a=a+2*0.6*((v*(xx-a)).sum()/s); bb=bb+2*0.6*((v*(yy-bb)).sum()/s)
            if np.hypot(a-x,bb-y)>r/2: a,bb=x,y; break
        k=np.hypot(xx-a,yy-bb)<r; v=(c-b)*np.exp(-.5*((xx-a)**2+(yy-bb)**2)/(12/px)**2)*k; s=v.sum(); X,Y=xx-a,yy-bb
        q=np.array([(v*X*X).sum(),(v*Y*Y).sum(),(v*X*Y).sum()])/s; t=np.hypot(q[0]-q[1],2*q[2]); return a,bb,(c-b)[k].sum(),np.sqrt(max(q[0]+q[1],0)/2)*px,t/(q[0]+q[1]),.5*np.degrees(np.arctan2(2*q[2],q[0]-q[1]))%180,c[k].sum()
    m=mom(c); g=np.random.default_rng(27); e=np.array([mom(g.poisson(np.maximum(c,0)))[3:5] for _ in range(60)]); return m,np.nanstd(e,0)
def run(tag,get):
    C,E,w,px,pt=get; B=back(C,E,px); out=[]; best={}
    for r in(12,24):
        K=disk(r/px); S=convolve(C,K); BB=np.maximum(convolve(B,K),1e-3); sig=norm.isf(np.clip(poisson.sf(S-1,BB),1e-300,1)); sig[E<=0.02*E.max()]=0; q=gaussian_filter(C,8/px); m=(maximum_filter(sig+1e-3*q,int(24/px)|1)==sig+1e-3*q)&(sig>5)
        for y,x in zip(*np.where(m)):
            if all(np.hypot(x-a,y-b)*px>18 for a,b,*_ in best): best[(x,y,r)]=sig[y,x]
    for (x,y,r),s in best.items():
        (a,b,net,size,el,pa,tot),(es,ee)=shape(C,B,x,y,px); ra,de=w.all_pix2world(a,b,0); d=np.hypot((ra-RA)*cd,de-DE); off=np.hypot((ra-pt[0])*cd,de-pt[1])*60; ta=np.degrees(np.arctan2(de-pt[1],-(ra-pt[0])*cd))%180
        out.append([tag,float(ra),float(de),round(float(s),1),round(float(net),1),round(float(tot),1),round(float(size),2),round(float(es),2),round(float(el),3),round(float(ee),3),round(float(pa),0),round(float((pa-ta)%180),0),round(float(off),2),d<R])
    return out,(C,E,B,w,px)
if __name__=='__main__':
    A=[]
    for t,g in[('XMM',xmm())]+[(f'Ch{o}',chandra(o)) for o in(10383,19354,1635)]:
        o,(C,E,B,w,px)=run(t,g); yy,xx=np.mgrid[0:C.shape[0],0:C.shape[1]]; r,d=w.all_pix2world(xx,yy,0); k=(np.hypot((r-RA)*cd,d-DE)<R)&(E>0.02*E.max()); print(t,'pixel %.2f arcsec'%px,'pointing',g[4],'counts',C.sum(),'part of the circle covered %.0f %%'%(k.sum()*px**2/(np.pi*720**2)*100),'sources',len(o),'in circle',sum(q[-1] for q in o)); A+=o
    A.sort(key=lambda q:(not q[-1],q[0],-q[3])); W=csv.writer(open('xsrc.csv','w')); W.writerow('id obs ra dec sigma net_counts all_counts size_arcsec e_size elong e_elong pa_deg pa_minus_radial offaxis_arcmin in_circle'.split())
    for i,q in enumerate(A,1): q[1:3]=round(q[1],5),round(q[2],5); W.writerow([i]+q); print(i,*q) if q[-1] else 0

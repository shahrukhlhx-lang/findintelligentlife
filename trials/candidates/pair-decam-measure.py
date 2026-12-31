# Measures light in the DECam chips by the rule of pair-decam-plan.md. Writes one line per star and picture. Prints nothing about our star's brightness.
import csv,json,math,pathlib,warnings,numpy as np
from astropy.io import fits; from astropy.wcs import WCS
warnings.filterwarnings('ignore'); D=pathlib.Path(__file__).parent; R=D.parents[1]; O=R/'data/candidates/pair/decam'; SID='5683319842414951936'
G=[]
for r in csv.DictReader(open(O/'gaia.csv')):
    try: G.append((r['source_id'],float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag']),float(r['bp_rp'] or 'nan'),float(r['pmra'] or 0),float(r['pmdec'] or 0)))
    except ValueError: pass
A=np.array([g[1:] for g in G]); ID=[g[0] for g in G]; me=ID.index(SID); cd=math.cos(math.radians(-15.72)); C=list(csv.DictReader(open(D/'pair-comparison.csv'))); pick=set()
for c in C:
    s=np.hypot((A[:,0]-float(c['ra']))*cd,A[:,1]-float(c['dec']))*3600; k=int(np.argmin(s)); pick|={k} if s[k]<1.5 else set()
pick|=set(np.flatnonzero((abs(A[:,2]-A[me,2])<.7)&(abs(A[:,3]-A[me,3])<.2)).tolist())
def alone(k): s=np.hypot((A[:,0]-A[k,0])*cd,A[:,1]-A[k,1])*3600; return not ((s>0)&(s<5)&(A[:,2]<A[k,2]+4)).any()
pick=[k for k in pick if k!=me and alone(k)]; print('candidates',len(pick),'ours alone',alone(me)); S=[me]+pick
def circle(d,x,y,r):
    n=5; x0,y0=int(x-r-2),int(y-r-2); m=int(2*r+5); q=(np.arange(m*n)+.5)/n-.5; w=((q[None]+x0-x)**2+(q[:,None]+y0-y)**2<r*r).reshape(m,n,m,n).mean((1,3)); return float((d[y0:y0+m,x0:x0+m]*w).sum()),float(w.sum())
out=csv.writer(open(O/'light.csv','w')); out.writerow(['file','filter','date','mjd','reduction','star','m15','m25','err','why']); P=list(csv.DictReader(open(D/'pair-decam-pictures.csv')))
for p in P:
    f=O/(p['md5']+'.fits')
    if not f.exists() or not (O/(p['md5']+'.mask.fits')).exists(): continue
    h=fits.open(f); hd=h[1].header; d=h[1].data.astype(float); m=fits.open(O/(p['md5']+'.mask.fits'))[1].data; W=WCS(hd); fw=float(hd['FWHM']); sat=float(hd['SATURATE']); gain=float(hd.get('GAINA',h[0].header.get('GAIN',4)) or 4); ny,nx=d.shape; yr=2000+(float(p['mjd'])-51544.5)/365.25-2016
    X,Y=W.all_world2pix(A[S,0]+A[S,4]*yr/3.6e6/cd,A[S,1]+A[S,5]*yr/3.6e6,0); n=0; why={}
    for k,x,y in zip(S,X,Y):
        def no(w): why[w]=why.get(w,0)+1; out.writerow([p['md5'],p['filter'],p['date'],p['mjd'],p['file'].split('_')[-1][:-8],ID[k],'','','',w])
        if not (30<x<nx-30 and 30<y<ny-30):
            if k==me: no('edge')
            continue
        r=max(4,1.2*fw)
        for _ in range(6):
            b=d[int(y-r+.5):int(y+r+1.5),int(x-r+.5):int(x+r+1.5)]; yy,xx=np.mgrid[int(y-r+.5):int(y-r+.5)+b.shape[0],int(x-r+.5):int(x-r+.5)+b.shape[1]]; v=np.clip(b-np.median(d[int(y)-29:int(y)+30,int(x)-29:int(x)+30]),0,None); x,y=(v*xx).sum()/v.sum(),(v*yy).sum()/v.sum()
        ix,iy=round(x),round(y)
        if not (30<x<nx-30 and 30<y<ny-30): no('edge'); continue
        if (m[iy-6:iy+7,ix-6:ix+7]!=0).any(): no('marked pixel'); continue
        if d[iy-3:iy+4,ix-3:ix+4].max()>.6*sat: no('too bright'); continue
        R2=int(8*fw)+2; y1,x1=max(0,iy-R2),max(0,ix-R2); c=d[y1:iy+R2+1,x1:ix+R2+1]; cm=m[y1:iy+R2+1,x1:ix+R2+1]; yy,xx=np.mgrid[y1:y1+c.shape[0],x1:x1+c.shape[1]]; q=np.hypot(xx-x,yy-y); s=c[(q>5*fw)&(q<8*fw)&(cm==0)]
        if len(s)<100: no('no sky'); continue
        for _ in range(5): z=np.median(s); e=1.4826*np.median(abs(s-z)); s=s[abs(s-z)<3*e]
        z=float(np.median(s)-0 if len(s)<9 else 3*np.median(s)-2*np.mean(s)) if abs(np.mean(s)-np.median(s))<.3*np.std(s) else float(np.median(s)); a,na=circle(d,x,y,1.5*fw); b,nb=circle(d,x,y,2.5*fw); a-=z*na; b-=z*nb
        if a<=0 or b<=0: no('no light'); continue
        err=1.0857*math.sqrt(a/gain+na*np.var(s)*(1+na/len(s)))/a; out.writerow([p['md5'],p['filter'],p['date'],p['mjd'],p['file'].split('_')[-1][:-8],ID[k],round(-2.5*math.log10(a),4),round(-2.5*math.log10(b),4),round(err,4),'']); n+=1
    print(p['filter'],p['date'],'width',round(fw,1),'px','stars measured',n,'left out',why,flush=True)

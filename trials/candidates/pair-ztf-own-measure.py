# Our own light measuring in the ZTF cut-outs, by pair-ztf-own-plan.md. One line per star and picture. Prints nothing about our star's brightness.
import csv,math,pathlib,warnings,numpy as np
from astropy.io import fits; from astropy.wcs import WCS
warnings.filterwarnings('ignore'); D=pathlib.Path(__file__).parent; R=D.parents[1]; O=R/'data/candidates/pair/ztfown'; SID='5683319842414951936'; cd=.9626
G=[]
for r in csv.DictReader(open(R/'data/candidates/pair/decam/gaia.csv')):
    try: G.append((r['source_id'],float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag']),float(r['bp_rp'] or 'nan'),float(r['pmra'] or 0),float(r['pmdec'] or 0)))
    except ValueError: pass
A=np.array([g[1:] for g in G]); ID=[g[0] for g in G]; me=ID.index(SID)
def near(k): s=np.hypot((A[:,0]-A[k,0])*cd,A[:,1]-A[k,1])*3600; return s
box=(abs(A[:,0]-A[me,0])*cd<.047)&(abs(A[:,1]-A[me,1])<.047); S=[me]+[k for k in np.flatnonzero(box&(A[:,2]>15)&(A[:,2]<18)&np.isfinite(A[:,3])) if k!=me and not ((near(k)>0)&(near(k)<6)&(A[:,2]<A[k,2]+3)).any()]
print('stars to set the pictures right',len(S)-1,'their colours',np.nanmin(A[S[1:],3]).round(2),np.nanmax(A[S[1:],3]).round(2),'ours',A[me,3],'neighbours of ours within 10 arcsec (arcsec, G):',[(round(float(a),1),round(float(b),1)) for a,b in zip(near(me),A[:,2]) if 0<a<10])
def circle(d,x,y,r):
    n=7; x0,y0=int(x-r-2),int(y-r-2); m=int(2*r+5); q=(np.arange(m*n)+.5)/n-.5; w=((q[None]+x0-x)**2+(q[:,None]+y0-y)**2<r*r).reshape(m,n,m,n).mean((1,3)); return float((d[y0:y0+m,x0:x0+m]*w).sum()),float(w.sum())
out=csv.writer(open(O/'light.csv','w')); out.writerow(['file','filter','mjd','star','g','colour','m15','m25','err']); lost={}; n=0; BAD=6141
for p in csv.DictReader(open(D/'pair-ztf-own-pictures.csv')):
    b=O/f"ztf_{p['filefracday']}_000314_{p['filtercode']}_c12_o_q2_sciimg.fits"; mk=O/b.name.replace('sciimg','mskimg')
    if not b.exists() or not mk.exists(): lost['no file']=lost.get('no file',0)+1; continue
    h=fits.open(b)[0]; d=h.data.astype(float); m=fits.open(mk)[0].data.astype(int)&BAD; W=WCS(h.header); fw=float(p['seeing'])/1.012; gain=float(h.header.get('GAIN',6.2)); mjd=float(p['obsjd'])-2400000.5; yr=2000+(mjd-51544.5)/365.25-2016; X,Y=W.all_world2pix(A[S,0]+A[S,4]*yr/3.6e6/cd,A[S,1]+A[S,5]*yr/3.6e6,0); ny,nx=d.shape; n+=1
    for k,x,y in zip(S,X,Y):
        r2=2.5*fw
        if not(r2+3<x<nx-r2-4 and r2+3<y<ny-r2-4): continue
        ix,iy=round(float(x)),round(float(y)); q=int(1.5*fw)+1
        if m[iy-q:iy+q+1,ix-q:ix+q+1].any(): lost['marked']=lost.get('marked',0)+1; continue
        R2=int(9*fw)+2; y1,x1=max(0,iy-R2),max(0,ix-R2); c=d[y1:iy+R2+1,x1:ix+R2+1]; yy,xx=np.mgrid[y1:y1+c.shape[0],x1:x1+c.shape[1]]; q=np.hypot(xx-x,yy-y); s=c[(q>5*fw)&(q<9*fw)&(m[y1:iy+R2+1,x1:ix+R2+1]==0)&np.isfinite(c)]
        if len(s)<80: continue
        for _ in range(5): z=np.median(s); e=1.4826*np.median(abs(s-z)); s=s[abs(s-z)<2.5*e]
        z=float(np.mean(s)); a,na=circle(d,x,y,1.5*fw); u,nu=circle(d,x,y,r2); a-=z*na; u-=z*nu
        if a<=0 or u<=0 or not np.isfinite(a+u): continue
        out.writerow([p['filefracday'],p['filtercode'],round(mjd,5),ID[k],round(A[k,2],3),round(A[k,3],3),round(-2.5*math.log10(a),4),round(-2.5*math.log10(u),4),round(1.0857*math.sqrt(a/gain+na*np.var(s)*(1+na/len(s)))/a,4)])
print('pictures measured',n,'left out',lost)

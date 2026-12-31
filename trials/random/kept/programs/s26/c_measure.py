# c_measure.py : finds radio peaks >=5 sigma in every epoch, fits a 2-D Gaussian to each in every epoch, takes the common shift out, writes sources.csv
import glob,csv,re,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import astropy.units as u
from scipy.ndimage import maximum_filter,median_filter,zoom
from scipy.optimize import least_squares
warnings.filterwarnings('ignore')
RA,DE,R=313.9901,10.1302,0.2; C=SkyCoord(RA,DE,unit='deg')
T=[]
for f in sorted(glob.glob('raw/ql_*.fits')):
    h=fits.open(f); hd=h[0].header; d=np.squeeze(h[0].data).astype(float); w=WCS(hd).celestial
    B=100; ny,nx=d.shape; G=np.array([[1.4826*np.nanmedian(abs(x-np.nanmedian(x))) if np.isfinite(x:=d[j:j+B,i:i+B]).sum()>500 else np.nan for i in range(0,nx,B)] for j in range(0,ny,B)])
    G[~np.isfinite(G)]=np.nanmedian(G); N=np.repeat(np.repeat(G,B,0),B,1)[:ny,:nx]
    T.append(dict(f=f,ep=int(re.search(r'VLASS(\d)',f)[1]),d=d,w=w,N=N,date=hd['DATE-OBS'],bmaj=hd['BMAJ']*3600,bmin=hd['BMIN']*3600,bpa=hd['BPA']))
    print(f[7:45],d.shape,hd['DATE-OBS'],'beam %.2f x %.2f'%(hd['BMAJ']*3600,hd['BMIN']*3600),'noise uJy/beam %.0f'%(np.median(G)*1e6))
P=[]
for t in T:
    d=np.nan_to_num(t['d'],nan=-9); m=(maximum_filter(d,7)==d)&(d>5*t['N']); n=(maximum_filter(-np.nan_to_num(t['d'],nan=9),7)==-d)&(d<-5*t['N'])&(d>-8)
    y,x=np.where(m); s=t['w'].pixel_to_world(x,y); k=s.separation(C).deg<R
    for a,b,c in zip(s[k],y[k],x[k]): P.append((a.ra.deg,a.dec.deg,d[b,c]/t['N'][b,c],t['ep']))
    t['neg']=int((n&True).sum()); print(t['f'][7:45],'peaks>=5s in circle',int(k.sum()),'negative peaks<=-5s in tile',t['neg'])
P.sort(key=lambda p:-p[2]); S=[]
for p in P:
    if not any(np.hypot((p[0]-q[0])*np.cos(np.radians(DE)),p[1]-q[1])*3600<4 for q in S): S.append(p)
S.sort(key=lambda p:p[0]); print('separate peaks',len(S))
def edge(t,x,y): return min(x,y,t['d'].shape[1]-1-x,t['d'].shape[0]-1-y)
def meas(ra,de,ep):
    best=None
    for t in T:
        if t['ep']!=ep: continue
        x,y=t['w'].all_world2pix(ra,de,0); e=edge(t,x,y)
        if e>8 and np.isfinite(t['d'][int(y),int(x)]) and (best is None or e>best[0]): best=(e,t,x,y)
    if not best: return None
    e,t,x,y=best; x0,y0=int(round(float(x))),int(round(float(y))); d=t['d']; n=t['N'][y0,x0]
    c=d[y0-3:y0+4,x0-3:x0+4]; j,i=np.unravel_index(np.nanargmax(c),c.shape); pk=c[j,i]; o=dict(peak=pk*1e3,noise=n*1e3,snr=pk/n,forced=d[y0,x0]/n,date=t['date'],f=t['f'])
    if pk/n<4: return o
    cy,cx=y0-3+j,x0-3+i; r=4; yy,xx=np.mgrid[max(cy-r,0):cy+r+1,max(cx-r,0):cx+r+1]; z=d[yy,xx]
    def g(p): 
        co,si=np.cos(p[5]),np.sin(p[5]); a=((xx-p[1])*co+(yy-p[2])*si)/p[3]; b=(-(xx-p[1])*si+(yy-p[2])*co)/p[4]
        return p[0]*np.exp(-.5*(a*a+b*b))
    q=least_squares(lambda p:((g(p)-z)/n).ravel(),[pk,cx,cy,1.3,1.1,0.5],bounds=([0,cx-3,cy-3,.5,.5,-4],[np.inf,cx+3,cy+3,6,6,4])).x
    s=t['w'].pixel_to_world(q[1],q[2]); fw=np.sort(q[3:5])[::-1]*2.3548
    o.update(ra=s.ra.deg,dec=s.dec.deg,maj=fw[0],min=fw[1],flux=q[0]*2*np.pi*q[3]*q[4]/(1.1331*t['bmaj']*t['bmin'])*1e3,epos=np.sqrt(t['bmaj']*t['bmin'])/(2*pk/n)); return o
EP=sorted({t['ep'] for t in T}); M=[{e:meas(s[0],s[1],e) for e in EP} for s in S]
# common shift: compact bright sources, relative to epoch 2
cd=np.cos(np.radians(DE)); ref=2; sh={}
good=[m for m in M if all(m[e] and 'ra' in m[e] and m[e]['snr']>12 and m[e]['maj']<4.5 for e in EP)]
print('bright compact sources for the common shift:',len(good))
for e in EP:
    a=np.array([((m[e]['ra']-m[ref]['ra'])*cd*3600,(m[e]['dec']-m[ref]['dec'])*3600) for m in good]); sh[e]=np.median(a,0); sc=1.4826*np.median(abs(a-sh[e]),0)
    print('epoch',e,'median shift vs epoch 2 (arcsec)',sh[e].round(3),'scatter',sc.round(3))
floor=max(0.1,max(float(1.4826*np.median(abs(np.array([((m[e]['ra']-m[ref]['ra'])*cd*3600,(m[e]['dec']-m[ref]['dec'])*3600) for m in good])-sh[e]))) for e in EP if e!=ref)/2**.5) if len(good)>=5 else 0.1
print('floor per axis used %.3f arcsec'%floor)
W=csv.writer(open('sources.csv','w')); W.writerow('id ra dec epoch date peak_mJy noise_mJy snr forced_snr flux_mJy maj_arcsec min_arcsec dE_arcsec dN_arcsec err_arcsec sigma_shift file'.split())
for i,(s,m) in enumerate(zip(S,M),1):
    b=[];
    for e in EP:
        o=m[e]
        if not o: b.append(f'e{e}: not covered'); W.writerow([i,round(s[0],6),round(s[1],6),e]+['']*13); continue
        r=['']*4
        if 'ra' in o and m[ref] and 'ra' in m[ref] and e!=ref:
            dx=(o['ra']-m[ref]['ra'])*cd*3600-sh[e][0]; dy=(o['dec']-m[ref]['dec'])*3600-sh[e][1]; er=np.sqrt(o['epos']**2+m[ref]['epos']**2+2*floor**2); r=[round(dx,3),round(dy,3),round(er,3),round(np.hypot(dx,dy)/er,2)]
        W.writerow([i,round(s[0],6),round(s[1],6),e,o['date'],round(o['peak'],3),round(o['noise'],3),round(o['snr'],1),round(o['forced'],1),round(o.get('flux',np.nan),3),round(o.get('maj',np.nan),2),round(o.get('min',np.nan),2)]+r+[o['f'][4:]])
        b.append(f"e{e}: {o['snr']:.1f}s"+(f" {o['flux']:.2f}mJy {o['maj']:.1f}x{o['min']:.1f}" if 'ra' in o else '')+(f" d=({r[0]},{r[1]})+-{r[2]} {r[3]}s" if r[0]!='' else ''))
    print(i,'%.5f %.5f'%s[:2],' | '.join(b))

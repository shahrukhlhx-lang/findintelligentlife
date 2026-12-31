# a4_points.py : radio points in four VLASS passes and four RACS lists; shift and brightness against the common change; seed 18 random places. Makes points.json, a4.txt
import csv,json,numpy as np; from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import maximum_filter
RA,DE=253.3258,-31.7403; EP=['1.1','2.1','3.1','4.1']; IM={}
def off(r,d): return (r-RA)*np.cos(np.radians(d))*3600,(d-DE)*3600
for e in EP:
    h=fits.open(f'raw/vlass_{e}.fits')[0]; im=np.squeeze(h.data).astype(float)*1000; w=WCS(h.header).celestial; n=120; ny,nx=im.shape; N=np.full(im.shape,np.nan)
    for y in range(0,ny,n):
        for x in range(0,nx,n):
            b=im[max(0,y-n//2):y+n+n//2,max(0,x-n//2):x+n+n//2]; b=b[np.isfinite(b)]; N[y:y+n,x:x+n]=1.4826*np.median(abs(b-np.median(b))) if len(b)>500 else np.nan
    IM[e]=(im,N,w,h.header); print('pass',e,h.header['DATE-OBS'][:10],'noise %.3f mJy/beam'%np.nanmedian(N),'measured share of square %.2f'%np.isfinite(im).mean(),'lowest %.1f highest %.1f noise'%(np.nanmin(im/N),np.nanmax(im/N)))
def meas(e,r,d,rad=2.5):
    im,N,w,h=IM[e]; x,y=map(float,w.all_world2pix(r,d,0)); X,Y=int(round(x)),int(round(y)); k=int(np.ceil(rad))+1
    if not(k+2<X<im.shape[1]-k-3 and k+2<Y<im.shape[0]-k-3): return None
    s=im[Y-k:Y+k+1,X-k:X+k+1]; 
    if not np.isfinite(s).all(): return None
    j,i=np.unravel_index(s.argmax(),s.shape); j+=Y-k; i+=X-k; dx,dy=0,0; c=im[j,i]
    q=lambda a,b,c:(a-c)/(2*(a-2*b+c)) if a-2*b+c else 0
    dx=float(np.clip(q(im[j,i-1],c,im[j,i+1]),-.6,.6)); dy=float(np.clip(q(im[j-1,i],c,im[j+1,i]),-.6,.6)); pk=c-.25*((im[j,i-1]-im[j,i+1])*dx+(im[j-1,i]-im[j+1,i])*dy); rr,dd=map(float,w.all_pix2world(i+dx,j+dy,0)); bm=np.sqrt(h['BMAJ']*h['BMIN'])*3600; n=N[j,i]
    B=im[max(0,j-4):j+5,max(0,i-4):i+5]; return dict(ra=rr,dec=dd,peak=float(pk),noise=float(n),snr=float(pk/n),epos=float(np.hypot(bm/(2*max(pk/n,.5)),.2)),integ=float(np.nansum(B)/(1.1331*h['BMAJ']*h['BMIN']*3600**2)))
C=[]
for e in EP:
    im,N,w,h=IM[e]; f=np.where(np.isfinite(im),im,-9); pk=(f==maximum_filter(f,7))&(f>6*N)
    for y,x in np.argwhere(pk):
        r,d=map(float,w.all_pix2world(x,y,0)); 
        if np.hypot(*off(r,d))<720 and not any(np.hypot((r-q[0])*np.cos(np.radians(d)),d-q[1])*3600<2.5 for q in C): C.append((r,d))
print('points above 6 x noise in any pass:',len(C)); S=[]
for r,d in C: S.append(dict(ra=r,dec=d,m={e:meas(e,r,d) for e in EP}))
ref={}
for e in EP: # common shift against pass 2.1
    q=[(s['m'][e],s['m']['2.1']) for s in S if s['m'][e] and s['m']['2.1'] and s['m'][e]['snr']>8 and s['m']['2.1']['snr']>8]; a=np.array([((u['ra']-v['ra'])*np.cos(np.radians(DE))*3600,(u['dec']-v['dec'])*3600,u['peak']/v['peak']) for u,v in q]); ref[e]=np.median(a,axis=0); print('pass',e,'against 2.1:',len(q),'points, common shift %.2f %.2f arcsec, scatter %.2f %.2f, brightness ratio %.2f scatter %.2f'%(*ref[e][:2],*(1.4826*np.median(abs(a[:,:2]-ref[e][:2]),axis=0)),ref[e][2],1.4826*np.median(abs(a[:,2]-ref[e][2]))))
RL=[]
for t,lab in (('racs_dr1_sources_galacticcut_v2021_08_v02','RACS low1 0.89 GHz'),('racs_low2_v02','RACS low2 0.94 GHz'),('racs_mid_sources_v01','RACS mid 1.37 GHz'),('racs_high_sources_v01','RACS high 1.66 GHz')):
    for q in csv.DictReader(open(f'raw/{t}.csv')): RL.append(dict(lab=lab,ra=float(q['ra']),dec=float(q['dec']),era=q['e_ra'],edec=q['e_dec'],peak=float(q['peak_flux']),tot=float(q.get('total_flux') or q.get('total_flux_source')),maj=q['maj_axis'],min=q['min_axis'],noise=q['noise'],code=q['s_code']))
for i,s in enumerate(S):
    print('\nPOINT %d %.5f %.5f distance %.0f"'%(i,s['ra'],s['dec'],np.hypot(*off(s['ra'],s['dec']))))
    for e in EP:
        m=s['m'][e]; 
        if not m: print('  ',e,'no picture'); continue
        z=s['m']['2.1']; t=''
        if z and m['snr']>5 and z['snr']>5: dx,dy=(m['ra']-z['ra'])*np.cos(np.radians(DE))*3600-ref[e][0],(m['dec']-z['dec'])*3600-ref[e][1]; er=np.hypot(m['epos'],z['epos']); t='shift %+.2f %+.2f +- %.2f (%.1f errors) '%(dx,dy,er,np.hypot(dx,dy)/er)
        if z and max(m['snr'],z['snr'])>6: ratio=m['peak']/ref[e][2]-z['peak']; t+='change %+.2f mJy, %.1f errors'%(ratio,abs(ratio)/np.sqrt(m['noise']**2+z['noise']**2+(.15*m['peak'])**2+(.15*z['peak'])**2))
        print('   %s peak %.2f +- %.2f mJy (%.1f noise) sum %.2f'%(e,m['peak'],m['noise'],m['snr'],m['integ']),t)
    for q in RL:
        D=np.hypot((q['ra']-s['ra'])*np.cos(np.radians(DE)),q['dec']-s['dec'])*3600
        if D<20: print('   %s at %+.1f %+.1f arcsec, peak %.2f total %.2f mJy, size %s'%(q['lab'],(q['ra']-s['ra'])*np.cos(np.radians(DE))*3600,(q['dec']-s['dec'])*3600,q['peak'],q['tot'],q['maj'][:5]))
print('\nRACS sources:'); 
for q in RL: D=min([np.hypot((q['ra']-s['ra'])*np.cos(np.radians(DE)),q['dec']-s['dec'])*3600 for s in S] or [999]); q['near']=D; print('  %s %.5f %.5f peak %.2f total %.2f noise %s size %s x %s %s; next VLASS point %.1f"'%(q['lab'],q['ra'],q['dec'],q['peak'],q['tot'],q['noise'][:5],q['maj'][:5],q['min'][:5],q['code'],D))
g=np.random.default_rng(18); rn=[]
while len(rn)<30:
    a,b=g.uniform(-720,720,2)
    if np.hypot(a,b)<720: rn.append((RA+a/3600/np.cos(np.radians(DE+b/3600)),DE+b/3600))
json.dump(dict(points=S,racs=RL,random=rn),open('points.json','w'))

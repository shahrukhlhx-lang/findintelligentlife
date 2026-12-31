# B: light of each place in each SPHEREx picture, by the archive's star shape (kept whole files of look 8) and a flat sky; places: ours, the quasar, stars, 30 empty places
import runpy,pathlib,csv,io,numpy as np,warnings,glob; warnings.filterwarnings('ignore'); from astropy.io import fits; from astropy.wcs import WCS; from scipy.interpolate import RegularGridInterpolator as RG; from scipy.ndimage import map_coordinates
N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-net.py'))); H=N['H']; ROOT=N['N']['ROOT']; R,D=41.26321,1.74944
b=N['get'](N['N']['DL'],'ls_field.csv',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT ra,dec,type,mag_r,mag_z,flux_w1,flux_w2 FROM ls_dr11.tractor WHERE 't'=Q3C_RADIAL_QUERY(ra,dec,{R},{D},0.062) AND flux_w1>2"),bad=N['err'],timeout=170)
f=lambda x:float(x) if x not in('','NaN') else np.nan; LS=[(f(r['ra']),f(r['dec']),f(r['flux_w1'])*3.631*10**(-.4*2.699+.4*2.699),f(r['flux_w2'])*3.631,r['type'],f(r['mag_r'])) for r in csv.DictReader(io.StringIO(b.decode()))]; X=np.array([l[:4] for l in LS]) # Legacy fluxes are in nanomaggies on the AB system: 1 = 3.631 microjansky
off=lambda r,d,r0,d0:np.hypot((r-r0)*np.cos(np.radians(D)),d-d0)*3600
rng=np.random.default_rng(15); E=[]
while len(E)<30: # 30 empty places
    q=rng.uniform(-150,150,2); r=R+q[0]/3600/np.cos(np.radians(D)); d=D+q[1]/3600; s=np.hypot(*q)
    if 15<=s<=150 and not (off(X[:,0],X[:,1],r,d)[X[:,2]>20]<12).any() and all(off(r,d,a,c)>10 for _,a,c in E): E.append(('empty%d'%len(E),r,d))
S=sorted([l for l in LS if l[4]=='PSF' and 300<l[2]<40000 and l[5]<19 and off(l[0],l[1],R,D)<165 and off(l[0],l[1],41.28674,1.76654)>15],key=lambda l:-l[2])[:6]
PL=[('ours',R,D),('quasar',41.28674,1.76654)]+[('star%d'%i,l[0],l[1]) for i,l in enumerate(S)]+E
if __name__=='__main__':
    print('sources above 2 nanomaggies',len(LS),'stars',[(round(l[2]),round(l[3]),round(l[0],5),round(l[1],5)) for l in S]); W={}; EP={}
    for k in range(1,7):
        h=fits.open(ROOT/f'data/random/s8/full_D{k}.fits'); w=h['WCS-WAVE'].data[0]; W[k]=[RG((w[1],w[0]),w[2][:,:,j],bounds_error=False,fill_value=None) for j in(0,1)]; t=h['EPSF'].data; EP[k]=(t['XCENTER'],t['YCENTER'],t['EPSF']); print('D',k,'star shape sums',np.round(np.median(t['EPSF'].sum((1,2)))/25,3))
    BAD=~((1<<12)|(1<<21)|(1<<4)); out=[]; bad=0
    for fn in sorted(glob.glob(str(H/'spherex/*.part'))):
        k=int(fn.split('/')[-1][1]); raw=open(fn,'rb').read(); 
        try: h=fits.open(io.BytesIO(raw+b'\0'*400000),ignore_missing_end=True); im,fl,va=[h[j].data for j in(1,2,3)]; hd=h[1].header; assert h[3].name=='VARIANCE'; nm=h[3].fileinfo()['datLoc']+4*va.size
        except Exception as e: bad+=1; continue
        im=im.astype(float); va=va.astype(float); va.ravel()[max(0,(len(raw)-h[3].fileinfo()['datLoc'])//4):]=np.nan; om=hd['OMEGA_MEDIAN']*(np.pi/648000)**2*1e12; w=WCS(hd); ny,nx=im.shape; good=((fl&BAD)==0)&np.isfinite(im+va)&(va>0); px,py=w.all_world2pix(X[:,0],X[:,1],0)
        for n,r,d in PL:
            x,y=[float(v) for v in w.all_world2pix(r,d,0)]; 
            if not(4<x<nx-5 and 4<y<ny-5): continue
            X_=x-hd['CRPIX1A']+1; Y_=y-hd['CRPIX2A']+1; ex,ey,ep=EP[k]; P=ep[np.argmin((ex-X_)**2+(ey-Y_)**2)]*25
            a0,b0=max(0,int(round(x))-6),max(0,int(round(y))-6); yy,xx=np.mgrid[b0:min(ny,int(round(y))+7),a0:min(nx,int(round(x))+7)]
            sh=lambda u,v:map_coordinates(P,[(yy-v)*5+16,(xx-u)*5+16],order=1,cval=0)
            A=[np.ones(xx.shape),sh(x,y)]; ds=off(X[:,0],X[:,1],r,d); 
            nb=[i for i in np.flatnonzero((X[:,2]>34)&(ds<36)&(ds>(5 if n!='ours' else 5)))]
            for i in nb: A.append(sh(px[i],py[i]))
            g=good[yy,xx]; core=A[1]; cov=(core*g).sum()/core.sum()
            if cov<.8 or g.sum()<40: continue
            B=np.array([q[g] for q in A]).T; B=B[:,(abs(B)>1e-6).sum(0)>2]; sg=np.sqrt(va[yy,xx][g]+0); c,*_=np.linalg.lstsq(B/sg[:,None],im[yy,xx][g]/sg,rcond=None); C=np.linalg.pinv((B/sg[:,None]).T@(B/sg[:,None])); r2=(((im[yy,xx][g]-B@c)/sg)**2).sum()/max(1,g.sum()-B.shape[1])
            lam,dl=[float(W[k][j]([[Y_,X_]])[0]) for j in(0,1)]; out.append((n,k,lam,dl,c[1]*om,np.sqrt(C[1,1])*om,r2,hd['MJD-AVG'],cov,len(nb)))
    print('pictures',len(glob.glob(str(H/'spherex/*.part'))),'unreadable',bad,'measurements',len(out)); np.save(H/'spherex_light.npy',np.array(out,dtype=[('n','U8'),('k',int),('lam',float),('dl',float),('f',float),('e',float),('r2',float),('t',float),('cov',float),('nb',int)]))

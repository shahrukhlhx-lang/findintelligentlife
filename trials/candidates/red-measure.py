# single DECam exposures: light of every star in the same way. Opening of radius 1.0 FWHM, sky from a ring 4.2 to 6.3 arcsec, correction from the archive's star shape, zero from the archive, then a shift per exposure from the comparison stars.
# Error: openings on empty sky in the cut-outs of the same exposure. Second way (star-shape fit) added while writing. Writes red-single.csv.
import runpy,pathlib,tarfile,io,gzip,csv,zlib,warnings,numpy as np; warnings.simplefilter('ignore')
from astropy.io import fits; from astropy.table import Table; from astropy.wcs import WCS
D=pathlib.Path(__file__).resolve().parent; X=runpy.run_path(str(D/'red-net.py')); R,P,ROOT=X['R'],X['P'],X['ROOT']; rng=np.random.default_rng(10)
T=list(csv.DictReader(open(ROOT/'data/random/s10/tr.csv'))); f_=lambda k:np.array([float(x[k] or 'nan') for x in T]); ra,de=f_('ra'),f_('dec'); M={b:f_('mag_'+b) for b in 'griz'}; psf=np.array([x['type']=='PSF' and x['maskbits']=='0' for x in T])
C=[(r['name'],float(r['ra']),float(r['dec']),r['for']) for r in csv.DictReader(open(D/'red-comparison.csv'))]; P['R4']=(296.63567,-56.41587); S=[(w,*P[w],w) for w in P]+C
def ap(img,x,y,rad,n=5): # exact enough opening: each pixel cut in n x n
    x0,y0=int(x-rad-2),int(y-rad-2); x1,y1=int(x+rad+3),int(y+rad+3)
    if x0<0 or y0<0 or x1>=img.shape[1] or y1>=img.shape[0]: return np.nan,0
    o=(np.arange(n)+.5)/n-.5; gx=(np.arange(x0,x1+1)[:,None]+o).ravel(); gy=(np.arange(y0,y1+1)[:,None]+o).ravel(); m=((gx-x)**2+(gy[:,None]-y)**2<rad**2).reshape(y1-y0+1,n,x1-x0+1,n).mean((1,3)); return (img[y0:y1+1,x0:x1+1]*m).sum(),m.sum()
def one(img,bad,x,y,fw,ps):
    x,y=float(x),float(y)
    yy,xx=np.indices(img.shape); d=np.hypot(xx-x,yy-y); k=(d>16)&(d<24)&~bad&np.isfinite(img)
    if k.sum()<150: return None
    v=img[k]; 
    for _ in range(4): m,s=np.median(v),1.4826*np.median(abs(v-np.median(v))); v=v[abs(v-m)<3*s]
    sky=v.mean(); rad=fw; q=(d<rad+.7); nb=int((bad&q).sum()); a,n=ap(np.where(bad&~q,sky,img),x,y,rad)
    c=ps.shape[0]//2; part=ap(ps/ps.sum(),c,c,rad)[0]
    # star-shape fit at the fixed place: shift the shape by linear interpolation
    from scipy.ndimage import shift
    ix,iy=int(round(x)),int(round(y)); h=8
    if ix-h<0 or iy-h<0 or ix+h+1>img.shape[1] or iy+h+1>img.shape[0]: return None
    p=shift(ps/ps.sum(),(y-iy,x-ix),order=3)[c-h:c+h+1,c-h:c+h+1]; z=img[iy-h:iy+h+1,ix-h:ix+h+1]-sky; g=~bad[iy-h:iy+h+1,ix-h:ix+h+1]&(np.hypot(*np.indices(p.shape)-h)<h); fit=(z*p)[g].sum()/(p*p)[g].sum()
    # centre in light weighted with the shape
    u=np.arange(-h,h+1); w=np.where(g,z*p,0); cen=(np.nan,np.nan)
    G=np.array([p,*np.gradient(p)])[:,g]; A=np.linalg.lstsq(G.T,z[g],rcond=None)[0]; 
    if A[0]>0: cen=(-A[2]/A[0],-A[1]/A[0])
    return (a-n*sky)/part,fit,nb,s,cen
rows=[]; sky={}
near=lambda a,d:np.hypot((ra-a)*np.cos(np.radians(d)),de-d)*3600
def empty(img,bad,W,fw,ps,key,z,n=25):
    if min(img.shape)<40: return
    for _ in range(n):
        x,y=rng.uniform(17,img.shape[1]-17),rng.uniform(17,img.shape[0]-17)
        a,d=W.wcs_pix2world(x,y,0)
        if near(a,d).min()<max(2.2*fw*.263,3): continue
        o=one(img,bad,x,y,fw,ps)
        if o and o[2]==0: sky.setdefault(key,[]).append((o[0]/z,o[1]/z))
PS={}; Z={}
for n,a,d,w in S:
    fn=R/f'tgz/{n}.tgz'
    if not fn.exists(): continue
    t=tarfile.open(fn); rd=lambda q:t.extractfile(q).read(); N=t.getnames(); c=Table.read(io.BytesIO(gzip.decompress(rd([q for q in N if 'survey-ccds' in q][0]))),format='fits')
    for r in c:
        b,e,cc=r['filter'].strip(),int(r['expnum']),r['ccdname'].strip(); k=f'{e:08d}-{cc}-'; g=lambda s:[u for u in fits.open(io.BytesIO(rd([q for q in N if k in q and s in q and '/calib/' not in q][0])),memmap=False) if u.data is not None][0]
        h=g('_ooi_'); img=h.data.astype(float); bad=(g('_ood_').data!=0)|(g('_oow_').data<=0); ps=g('psfimg').data.astype(float); W=WCS(h.header); x,y=W.wcs_world2pix(a,d,0); x-=0; fw=float(r['fwhm'])
        z=10**((float(r['ccdzpt'])-22.5)/2.5)*float(r['exptime']); o=one(img,bad,x,y,fw,ps); PS[(e,cc)]=(ps,fw,z,b,float(r['mjd_obs']),float(r['ccd_cuts'])); 
        if o: rows.append([n,w,b,e,cc,float(r['mjd_obs']),fw*.263,o[0]/z,o[1]/z,o[2],int(r['ccd_cuts']),o[4][0]*.263,o[4][1]*.263])
        empty(img,bad,W,fw,ps,(b,e),z)
# whole chips: R1 and all red point sources of its brightness on the chip
j=near(*P['R1']).argmin(); rz=M['r']-M['z']; Cz=psf&(abs(M['z']-M['z'][j])<.75)&(abs(rz-rz[j])<.5)
for n in ('755442-N6','664478-N6','754808-N6','338300-N1'):
    fn=R/f'chips/image-{n}.gz'; e,cc=int(n[:6]),n[7:]
    if not fn.exists() or not (R/f'chips/dq-{n}.gz').exists(): continue
    if (e,cc) not in PS: print('no star shape for',n); continue
    raw=zlib.decompressobj(31).decompress(fn.read_bytes()); p=0; H={}
    while 'NAXIS1' not in H: # the first header is empty, the picture is the second part
        q=p
        while raw[q:q+80].strip()!=b'END': q+=80
        q=(q//2880+1)*2880; H=fits.Header.fromstring(raw[p:q].decode('latin1')); p=q
    nx=H['NAXIS1']; ny=(len(raw)-p)//(4*nx); assert H['BITPIX']==-32; img=np.frombuffer(raw[p:p+4*nx*ny],'>f4').reshape(ny,nx).astype(float); dq=[u for u in fits.open(io.BytesIO(gzip.decompress((R/f'chips/dq-{n}.gz').read_bytes()))) if u.data is not None][0].data[:ny]!=0; W=WCS(H); ps,fw,z,b,mjd,cut=PS[(e,cc)]
    print(n,'rows read',ny,'fwhm %.2f'%(fw*.263))
    L=[('R1',*P['R1'],'R1')]+[(f'chip{i}',ra[i],de[i],'R1') for i in np.flatnonzero(Cz) if i!=j]
    def cut_(x,y,h=26):
        x0,y0=int(x)-h,int(y)-h
        return None if x0+2*h>nx or y0+2*h>ny or x0<-h+9 or y0<-h+9 else (img[max(y0,0):y0+2*h+1,max(x0,0):x0+2*h+1],dq[max(y0,0):y0+2*h+1,max(x0,0):x0+2*h+1],x-max(x0,0),y-max(y0,0))
    for m,a,d,w in L:
        x,y=W.wcs_world2pix(a,d,0); q=cut_(x,y)
        if q is None: continue
        o=one(*q,fw,ps)
        if o: rows.append([m,w,b,e,cc,mjd,fw*.263,o[0]/z,o[1]/z,o[2],int(cut),o[4][0]*.263,o[4][1]*.263])
    for _ in range(4000 if n=='754808-N6' else 400):
        x,y=rng.uniform(30,nx-30),rng.uniform(30,ny-30); a,d=W.wcs_pix2world(x,y,0)
        if near(a,d).min()<3: continue
        q=cut_(x,y); o=q and one(*q,fw,ps)
        if o and o[2]==0: sky.setdefault((b,e),[]).append((o[0]/z,o[1]/z))
import pickle; pickle.dump(sky,open(X['H']/'empty.pkl','wb'))
E_={k:[1.4826*np.median(abs(np.array(v)[:,i]-np.median(np.array(v)[:,i]))) for i in(0,1)]+[len(v)] for k,v in sky.items()}
pos={n:(a,d) for n,a,d,_ in S}
out=open(D/'red-single.csv','w'); wr=csv.writer(out); wr.writerow('star,for,band,exposure,chip,mjd,fwhm_arcsec,light_nmgy,err_nmgy,fit_nmgy,fit_err_nmgy,bad_pixels,archive_cut,dx_arcsec,dy_arcsec,dr10_nmgy,ra,dec'.split(','))
for q in rows:
    n,w,b,e=q[:4]; i=int(n[4:]) if n.startswith('chip') else near(*pos[n]).argmin(); s=E_.get((b,e),[np.nan]*3); wr.writerow([*q[:5],'%.5f'%q[5],'%.2f'%q[6],'%.4f'%q[7],'%.4f'%s[0],'%.4f'%q[8],'%.4f'%s[1],q[9],q[10],'%.2f'%q[11],'%.2f'%q[12],'%.4f'%10**(.4*(22.5-M[b][i])),'%.6f'%ra[i],'%.6f'%de[i]])
print(len(rows),'measurements'); [print(k,'empty openings',v[2],'error %.4f fit %.4f nMgy'%(v[0],v[1])) for k,v in sorted(E_.items())]

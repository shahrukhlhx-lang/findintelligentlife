# d_checks.py : shot 12: is the fine grid in the original MAST picture too? Is the needle in other archives?
import sys; sys.path[:0]=['../s11']; import ps1tiles; from hips import *; import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy import ndimage as nd
R,D=334.1274,64.8894; ps1tiles.tiles('12',R,D)
def peaks(a,S0):
    n=a.shape[0]; g=np.minimum(a,np.percentile(a,97)).astype(float); g-=g.mean(); w=np.hanning(n); F=np.fft.fftshift(abs(np.fft.fft2(g*w[:,None]*w[None]))**2); f=np.arange(-n//2,n//2)/(n*S0); U,V=np.meshgrid(f,f); q=np.hypot(U,V); S=nd.uniform_filter(F,3)/nd.uniform_filter(F,41); S[(q<.15)|(U<0)|(q>.95)]=0; out=[]
    for i in np.argsort(-S.ravel())[:400]:
        c=(U.ravel()[i],V.ravel()[i]); 
        if all(np.hypot(c[0]-k[0],c[1]-k[1])>.02 for k in out): out.append((*c,1/np.hypot(*c),S.ravel()[i]))
        if len(out)>=5: break
    return [tuple(round(float(v),3) for v in o) for o in out]
h=np.asarray(Image.open('field_ps1.jpg').convert('RGB')); print('CDS, one quarter:',peaks(h[:1440,1440:,0],.5))
for q in ('00','01','10','11'): m=np.asarray(Image.open(f'ps1_yig_{q}.jpg').convert('RGB')); print('MAST',q,'i channel (green):',peaks(m[...,1],.5))
ra,de=334.01163,64.84191; H=[('CDS/P/DSS2/red','DSS2 red'),('CDS/P/2MASS/color','2MASS'),('CDS/P/allWISE/color','AllWISE'),('CDS/P/PanSTARRS/DR1/color-i-r-g','Pan-STARRS')]
fig,ax=plt.subplots(1,4,figsize=(20,5.5))
for (k,t),a in zip(H,ax):
    im=field(12,ra,de,k,'needle_'+t.split()[0],300,1/60); a.set_title(f'{t} {ra} +{de}'); a.set(xlabel='arcsec east',ylabel='arcsec north')
    if im: a.imshow(np.asarray(im),extent=(30,-30,-30,30))
plt.tight_layout(); plt.savefig('needle_check.png',dpi=60)
f=tap(12,GAIA,f"SELECT source_id,ra,dec,phot_g_mean_mag,parallax,parallax_error,pmra,pmdec FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({ra},{de},0.003))",'gaia_needle.csv',release='Gaia DR3',timeout=150); print(f and f.read_text())
f=tap(12,IRSA,f"SELECT designation,ra,dec,j_m,h_m,k_m,ext_key FROM fp_psc WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},0.003))=1",'2mass_needle.csv',release='2MASS PSC',timeout=120); print(f and f.read_text())
f=tap(12,IRSA,f"SELECT designation,ra,dec,j_m_ext,k_m_ext,r_ext,sup_ba,sup_phi FROM fp_xsc WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},0.005))=1",'2massx_needle.csv',release='2MASS extended',timeout=120); print(f and f.read_text())

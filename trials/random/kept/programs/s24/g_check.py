# g_check.py : the boring reasons: neighbours in AllWISE, 2MASS (point and extended lists, IRSA) and Gaia DR3; Legacy Survey pictures; and the expected light when all 2MASS stars within 15 arcsec are added up
import csv,io,pathlib,numpy as np; from fetch import get,H; from PIL import Image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P=[(141.82442,-27.96995),(141.86772,-28.00104),(142.1649,-28.01153),(142.01743,-27.8565),(141.892,-28.1006),(141.96169,-27.88925),(141.8311,-27.9569)]; T='https://irsa.ipac.caltech.edu/TAP/sync'
S={(r['ra'],r['dec']):r for r in csv.DictReader(open(H/'stars.csv'))}; A=list(csv.DictReader(open(H/'raw/allwise.csv'))); fig,ax=plt.subplots(2,4,figsize=(24,12.5)); f=lambda x:float(x) if x not in('','null') else np.nan
for a,(ra,de) in zip(ax.ravel(),P):
    t=f'{ra}_{de}'; print('=====',ra,de); d=lambda r,e:np.hypot((float(r)-ra)*np.cos(np.radians(de)),float(e)-de)*3600
    print(' AllWISE within 25":',sorted((round(d(r['ra'],r['dec']),1),r['w1mpro'],r['j_m_2mass'],r['ext_flg']) for r in A if d(r['ra'],r['dec'])<25))
    for n,q in (('2mass_psc',f"SELECT ra,dec,j_m,h_m,k_m,ph_qual,cc_flg,gal_contam FROM fp_psc WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},0.007))=1"),('2mass_xsc',f"SELECT designation,ra,dec,j_m_ext,h_m_ext,k_m_ext,r_ext FROM fp_xsc WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},0.01))=1"),('gaia3',f"SELECT ra,dec,phot_g_mean_mag,bp_rp,parallax,pmra,pmdec,ruwe FROM gaia_dr3_source WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},0.007))=1")):
        b=get(T,f'raw/{n}_{t}.csv',n+' at IRSA',dict(FORMAT='csv',QUERY=q),timeout=120); r=list(csv.DictReader(io.StringIO((b or b'').decode()))); r=sorted(r,key=lambda x:d(x['ra'],x['dec'])); print(' ',n,'NOT CHECKED' if b is None else len(r)); [print('    ',round(d(x['ra'],x['dec']),1),*[x[k][:9] for k in x if k not in('ra','dec')]) for x in r[:7]]
        if n=='2mass_psc' and (str(ra),str(de)) in S:
            j=np.nansum([10**(-.4*f(x['j_m'])) for x in r if d(x['ra'],x['dec'])<15]); s0=10**(-.4*f(S[(str(ra),str(de))]['J'])); j6=np.nansum([10**(-.4*f(x['j_m'])) for x in r if d(x['ra'],x['dec'])<8]); print(f'   all 2MASS stars in J within 8" / within 15" / the one matched: {j6/s0:.2f} {j/s0:.2f} 1')
    b=get('https://www.legacysurvey.org/viewer/jpeg-cutout',f'raw/ls_{t}.jpg','Legacy Survey DR10',dict(ra=ra,dec=de,layer='ls-dr10',pixscale=.3,size=200))
    if b: a.imshow(Image.open(io.BytesIO(b)),extent=[30,-30,-30,30]); a.add_patch(plt.Circle((0,0),15,fill=False,color='w'))
    a.set_title(f'shot 24 Legacy Survey {ra} {de}'); a.set_xlabel('arcsec, east left; ring = 15 arcsec measured')
plt.tight_layout(); plt.savefig(H/'pic_legacy.png',dpi=45)

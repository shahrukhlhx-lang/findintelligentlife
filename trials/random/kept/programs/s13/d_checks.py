# d_checks.py : shot 13: Gaia DR3 at IRSA, 2MASS places and colours, ZTF light, Pan-STARRS single measurements
import sys,io; sys.path.insert(0,'../s11'); from lib import *; import numpy as np
O={'1':(271.281939,-7.990088,-3.059,-13.290,.089),'2':(271.249451,-7.685530,-3.973,-10.645,.117),'3':(271.145349,-7.914985,7.715,-60.924,4.381)}
for k,(r,d,pa,pd,pl) in O.items():
    f=tap(13,IRSA,f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,ruwe,phot_g_mean_mag,bp_rp,radial_velocity,phot_variable_flag,ipd_frac_multi_peak,astrometric_matched_transits,duplicated_source,teff_gspphot,distance_gspphot FROM gaia_dr3_source WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},0.002))=1",f'dr3_{k}.csv',release='Gaia DR3 (IRSA)',timeout=150); print(k,f and f.read_text())
    f=tap(13,IRSA,f"SELECT designation,ra,dec,err_maj,j_m,h_m,k_m,ph_qual,jdate FROM fp_psc WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},0.0015))=1",f'2mass_{k}.csv',release='2MASS',timeout=120)
    if f:
        for x in csv.DictReader(io.StringIO(f.read_text())):
            y=(float(x['jdate'])-2451545)/365.25+2000-2017.5; er=(float(x['ra'])-r)*np.cos(np.radians(d))*3600; ed=(float(x['dec'])-d)*3600; K=float(x['k_m']); print(k,'2MASS',x['designation'],'J-K %.2f K %.2f'%(float(x['j_m'])-K,K),'place minus Gaia: %.2f %.2f arcsec, expected from the motion %.2f %.2f, error %s'%(er,ed,pa*y/1000,pd*y/1000,x['err_maj']),'M_K without dust %.1f'%(K+5*np.log10(pl/100)))
    f=get(13,'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',f'ztf_{k}.csv',dict(POS=f'CIRCLE {r} {d} 0.0006',FORMAT='CSV',BAD_CATFLAGS_MASK='32768'),release='ZTF latest public release',timeout=170)
    if f:
        G={}
        for x in csv.DictReader(io.StringIO(f.read_text())): G.setdefault((x['oid'],x['filtercode']),[]).append((float(x['mag']),float(x['magerr']),float(x['ra']),float(x['dec']),float(x['mjd'])))
        for q,v in G.items(): v=np.array(v); print(k,'ZTF',q,'n',len(v),'median %.3f 5-95%% %.3f..%.3f err %.3f off %.1f"'%(np.median(v[:,0]),*np.percentile(v[:,0],[5,95]),np.median(v[:,1]),np.hypot((np.median(v[:,2])-r)*np.cos(np.radians(d)),np.median(v[:,3])-d)*3600))
    f=get(13,'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv',f'ps1det_{k}.csv',dict(ra=r,dec=d,radius='0.0006',pagesize=1000,columns='[objID,obsTime,filterID,psfFlux,psfFluxErr,psfQfPerfect,ra,dec]'),release='Pan-STARRS DR2 single detections',timeout=170)
    if f:
        G={}
        for x in csv.DictReader(io.StringIO(f.read_text())):
            if float(x['psfFlux'])>0 and float(x['psfQfPerfect'])>.9: G.setdefault((x['objID'],int(x['filterID'])),[]).append((8.9-2.5*np.log10(float(x['psfFlux'])),float(x['ra']),float(x['dec']),float(x['obsTime'])))
        for q,v in sorted(G.items()): v=np.array(v); print(k,'PS1','grizy'[q[1]-1],q[0],'n',len(v),'median %.3f min %.3f max %.3f, place %.2f %.2f arcsec'%(np.median(v[:,0]),v[:,0].min(),v[:,0].max(),(np.median(v[:,1])-r)*np.cos(np.radians(d))*3600,(np.median(v[:,2])-d)*3600),'MJD %.0f'%np.median(v[:,3]))

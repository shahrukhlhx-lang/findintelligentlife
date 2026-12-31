# f_checks.py : second archives for the three odd things of shot 11
import io; from lib import *; import numpy as np
O={'1':(296.299297,35.433637),'2':(296.478564,35.460256),'3':(296.207383,35.428830)}
for k,(r,d) in O.items():
    f=get(11,'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',f'ztf_{k}.csv',dict(POS=f'CIRCLE {r} {d} 0.0008',FORMAT='CSV',BAD_CATFLAGS_MASK='32768'),release='ZTF latest public release',timeout=170)
    if f:
        G={}
        for x in csv.DictReader(io.StringIO(f.read_text())): G.setdefault((x['oid'],x['filtercode']),[]).append((float(x['mag']),float(x['magerr']),float(x['ra']),float(x['dec']),float(x['mjd'])))
        for q,v in G.items(): v=np.array(v); print(k,'ZTF',q,'n',len(v),'median %.3f 5-95%% %.3f..%.3f err %.3f off %.1f" mjd %d-%d'%(np.median(v[:,0]),*np.percentile(v[:,0],[5,95]),np.median(v[:,1]),np.hypot((np.median(v[:,2])-r)*np.cos(np.radians(d)),np.median(v[:,3])-d)*3600,v[:,4].min(),v[:,4].max()))
    f=get(11,'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv',f'ps1det_{k}.csv',dict(ra=r,dec=d,radius='0.0009',pagesize=1000,columns='[objID,obsTime,filterID,psfFlux,psfFluxErr,psfQfPerfect,ra,dec]'),release='Pan-STARRS DR2 single detections',timeout=170)
    if f:
        G={}
        for x in csv.DictReader(io.StringIO(f.read_text())):
            if float(x['psfFlux'])>0 and float(x['psfQfPerfect'])>.9: G.setdefault((x['objID'],int(x['filterID'])),[]).append((8.9-2.5*np.log10(float(x['psfFlux'])),float(x['ra']),float(x['dec'])))
        for q,v in sorted(G.items()): v=np.array(v); print(k,'PS1','grizy'[q[1]-1],q[0],'n',len(v),'median %.2f min %.2f max %.2f off %.1f"'%(np.median(v[:,0]),v[:,0].min(),v[:,0].max(),np.hypot((np.median(v[:,1])-r)*np.cos(np.radians(d)),np.median(v[:,2])-d)*3600))
    f=tap(11,GAIA,f"SELECT s.source_id,s.ra,s.dec,s.phot_g_mean_mag,s.phot_bp_mean_mag,s.phot_rp_mean_mag,s.ruwe,s.phot_g_n_obs,s.astrometric_matched_transits,s.ipd_frac_multi_peak,s.ipd_gof_harmonic_amplitude,s.parallax,s.pmra,s.pmdec,s.duplicated_source FROM gaiadr3.gaia_source AS s WHERE 1=CONTAINS(POINT(s.ra,s.dec),CIRCLE({r},{d},0.0015))",f'gaiadr3_{k}.csv',release='Gaia DR3',timeout=170); print(k,f and f.read_text())
g=np.genfromtxt('gaia.csv',delimiter=',',names=True,dtype=None,encoding=None)
for k,(r,d) in O.items():
    s=np.hypot((g['ra']-r)*np.cos(np.radians(d)),g['dec']-d)*3600
    for i in np.argsort(s)[:4]: print(k,'DR4 list %.2f"'%s[i],[g[c][i] for c in('source_id','phot_g_mean_mag','ruwe','phot_g_n_obs','ipd_frac_multi_peak','parallax','pmra','pmdec')])

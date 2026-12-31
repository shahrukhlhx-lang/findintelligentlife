# blue stars: single DECam measurements in NSC DR2 (Astro Data Lab), against neighbours within 90 arcsec of the same exposures
import runpy,pathlib,csv,io,numpy as np; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); tap=N['tap']; DL=N['DL']
P={'blue1':(265.41682,-48.04886),'blue2':(265.22358,-48.19010),'blue0':(265.12949,-48.05766)}
for w,(r,d) in P.items():
    a=tap(DL,f'nsc_obj_{w}.csv',f"SELECT id,ra,dec,ndet,nphot,mjd,deltamjd,umag,gmag,rmag,imag,zmag,ymag,vrmag,urms,grms,rrms,irms,zrms,yrms,vrrms,rmsvar,madvar,chivar,nsigvar,variable10sig,class_star FROM nsc_dr2.object WHERE 't'=Q3C_RADIAL_QUERY(ra,dec,{r},{d},0.02)",timeout=150)
    if not a: continue
    L=list(csv.DictReader(io.StringIO(a))); L.sort(key=lambda x:np.hypot((float(x['ra'])-r)*.667,float(x['dec'])-d)); m=L[0]; print('\n',w,len(L),'objects within 72";',{k:v[:9] for k,v in m.items() if v not in('99.99','')})
    b=tap(DL,f'nsc_meas_{w}.csv',f"SELECT m.objectid,m.exposure,m.mjd,m.filter,m.mag_auto,m.magerr_auto,m.mag_aper2,m.magerr_aper2,m.fwhm,m.flags FROM nsc_dr2.meas AS m WHERE m.objectid='{m['id']}'",timeout=150)
    if b: 
        for x in sorted(csv.DictReader(io.StringIO(b)),key=lambda x:(x['filter'],float(x['mjd']))): print('  ',x['filter'],x['mjd'][:12],x['mag_auto'][:7],x['magerr_auto'][:6],'aper2',x['mag_aper2'][:7],x['magerr_aper2'][:6],'fwhm',x['fwhm'][:4],'flags',x['flags'])
    v=[float(x['chivar']) for x in L if x['chivar'] and int(x['nphot'])>=.6*int(m['nphot'])]; print('   own chivar',m['chivar'],'neighbours median',np.median(v),'share lower',np.mean(np.array(v)<float(m['chivar'] or 'nan')))

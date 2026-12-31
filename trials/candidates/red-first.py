# which exposures exist: NSC DR2 objects and single measurements, DR10 row in full, SIA list of single DECam pictures
import runpy,pathlib; X=runpy.run_path(str(pathlib.Path(__file__).with_name('red-net.py'))); tap,get,DL,P=X['tap'],X['get'],X['DL'],X['P']
for w,(r,d) in P.items():
    a=tap(DL,f'nsc_obj_{w}.csv',f"SELECT * FROM nsc_dr2.object WHERE 't'=Q3C_RADIAL_QUERY(ra,dec,{r},{d},0.0015)"); print('\n##',w,'NSC objects within 5.4 arcsec:',None if a is None else len(a))
    for m in a or []:
        print({k:v[:10] for k,v in m.items() if v not in('99.99','','9.99') and k not in('pix','hpx')})
        b=tap(DL,f"nsc_meas_{w}_{m['id']}.csv",f"SELECT exposure,mjd,filter,ra,dec,mag_auto,magerr_auto,mag_aper2,magerr_aper2,mag_aper4,fwhm,flags,class_star FROM nsc_dr2.meas WHERE objectid='{m['id']}'")
        for x in sorted(b or [],key=lambda x:(x['filter'],float(x['mjd']))): print('  ',x['filter'],x['exposure'],x['mjd'][:11],'auto',x['mag_auto'][:6],x['magerr_auto'][:5],'ap2',x['mag_aper2'][:6],x['magerr_aper2'][:5],'fwhm',x['fwhm'][:4],'fl',x['flags'])
    t=tap(DL,f'dr10_{w}.csv',f"SELECT * FROM ls_dr10.tractor WHERE 't'=Q3C_RADIAL_QUERY(ra,dec,{r},{d},0.0015)")
    for m in t or []: print(w,'DR10',{k:v[:11] for k,v in m.items() if v not in('','0','0.0','NaN') and not k.startswith(('ebv','htm','ring','nest','random','glon','glat','elon','elat','bx','by'))})

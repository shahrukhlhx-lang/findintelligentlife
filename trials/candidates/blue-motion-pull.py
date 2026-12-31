# step 2: Gaia DR3 stars within 3 arcmin (Data Lab copy), and all single DECam measurements (NSC DR2) of the star and of stars within 90 arcsec, with position
import runpy,pathlib; N=runpy.run_path(str(pathlib.Path(__file__).with_name('blue-net.py'))); tap,DL=N['tap'],N['DL']; r,d=265.41683,-48.04885
a=tap(DL,'gaia3_field.csv',f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,ruwe,phot_g_mean_mag,bp_rp,ipd_frac_multi_peak FROM gaia_dr3.gaia_source WHERE 't'=Q3C_RADIAL_QUERY(ra,dec,{r},{d},0.05)",timeout=170); print('gaia',a and len(a))
a=tap(DL,'gaia2_star.csv',f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,bp_rp FROM gaia_dr2.gaia_source WHERE 't'=Q3C_RADIAL_QUERY(ra,dec,{r},{d},0.003)",timeout=170); print(a)
o=tap(DL,'nsc_near.csv',f"SELECT id,ra,dec,pmra,pmraerr,pmdec,pmdecerr,ndet,gmag,rmag,deltamjd FROM nsc_dr2.object WHERE 't'=Q3C_RADIAL_QUERY(ra,dec,{r},{d},0.025) AND ndet>15 AND gmag<20.6",timeout=170); print('nsc',o and len(o)); print([x for x in o or [] if x['id']=='171626_12151'])
o=o or []; L=[x['id'] for x in o]
for i in range(0,len(L),40):
    m=tap(DL,f'nsc_pos_{i//40}.csv',"SELECT objectid,exposure,mjd,filter,ra,raerr,dec,decerr,mag_auto,fwhm,flags,x,y,ccdnum FROM nsc_dr2.meas WHERE objectid IN ("+','.join(f"'{q}'" for q in L[i:i+40])+")",timeout=170); print(i,m and len(m),flush=True)
    if m is None: break

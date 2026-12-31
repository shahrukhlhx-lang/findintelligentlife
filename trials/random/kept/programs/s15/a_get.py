# a_get.py : shot 15 downloads: NEOWISE-R single exposures in the circle, and the picture of the field
import sys; sys.path.insert(0,'../s11'); from lib import *; import hips
R,D=41.2172,1.7447
f=tap(15,IRSA,f"SELECT ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w1rchi2,w2rchi2,cc_flags,qual_frame,qi_fact,saa_sep,moon_masked,nb,allwise_cntr,sso_flg FROM neowiser_p1bs_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{R},{D},0.2))=1",'neo.csv',release='NEOWISE-R single exposures (IRSA)',timeout=580); print(f and f.stat().st_size)
for h,n in (('CDS/P/DESI-Legacy-Surveys/DR10/color','field_ls'),('CDS/P/PanSTARRS/DR1/color-i-r-g','field_ps1'),('CDS/P/allWISE/color','field_wise')): im=hips.field(15,R,D,h,n,2880 if n!='field_wise' else 1000); print(n,im and im.size)

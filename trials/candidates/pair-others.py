# other archives over years: NEOWISE single exposures (ours and neighbours), Pan-STARRS single epochs, CRTS
import runpy,pathlib,csv,io,sys,numpy as np
D=pathlib.Path(__file__).parent; N=runpy.run_path(str(D/'pair-net.py')); get,tap,IRSA,H,RA,DE=[N[k] for k in('get','tap','IRSA','H','RA','DE')]
w=sys.argv[1]
if w=='neo':
    a=tap(IRSA,'neowise.csv',f"SELECT ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,qual_frame,qi_fact,saa_sep,moon_masked,cc_flags,nb,w1rchi2 FROM neowiser_p1bs_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{RA},{DE},0.12))=1 AND w1mpro<15.6",timeout=600); print(a and (len(a),a[:300]))
    a=tap(IRSA,'allwise.csv',f"SELECT designation,ra,dec,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w3mpro,w3sigmpro,w4mpro,w4sigmpro,j_m_2mass,h_m_2mass,k_m_2mass,var_flg,ext_flg,cc_flags,nb FROM allwise_p3as_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{RA},{DE},0.0055))=1"); print(a)
if w=='crts':
    b=get('http://nunuku.caltech.edu/cgi-bin/getcssconedb_release_img.cgi','crts.html',{'RA':RA,'Dec':DE,'Rad':'0.1','DB':'photcat','OUT':'csv','SHORT':'short'},timeout=200,tries=2); print(b and b[:1500])
if w=='ps1':
    b=get('https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv','ps1_detection.csv',{'ra':RA,'dec':DE,'radius':'0.06','columns':'[objID,detectID,filterID,obsTime,ra,dec,psfFlux,psfFluxErr,psfQfPerfect,infoFlag,infoFlag2,airMass,zp]','pagesize':'100000'},timeout=300); print(b and (len(b),b[:600]))

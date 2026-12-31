# IRSA: CatWISE2020, AllWISE, unWISE, 2MASS around the three stars; limit = light of the faintest sources within 5 arcmin
import runpy,pathlib,numpy as np; X=runpy.run_path(str(pathlib.Path(__file__).with_name('red-net.py'))); P,tap=X['P'],X['tap']
for w,(r,d) in P.items():
    a=tap(X['IRSA'],f'catwise_{w}.csv',f"SELECT ra,dec,w1mpro_pm,w1sigmpro_pm,w1snr_pm,w2mpro_pm,w2sigmpro_pm,w2snr_pm,pmra,sigpmra,pmdec,sigpmdec,cc_flags,ab_flags FROM catwise_2020 WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},0.04))=1",timeout=110)
    if not a: print(w,'CatWISE',a); continue
    h=np.array([np.hypot((float(m['ra'])-r)*.555,float(m['dec'])-d)*3600 for m in a]); o=np.argsort(h)[:3]; W=np.array([float(m['w1mpro_pm'] or 'nan') for m in a]); print(w,'CatWISE',len(a),'W1 90%% faint end %.2f'%np.nanquantile(W,.9)); [print('   %.1f arcsec'%h[i],{k:v[:7] for k,v in a[i].items()}) for i in o]

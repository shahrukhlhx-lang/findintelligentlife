# radio point of look 18: light that 1.2 mJy of hot gas must give (free-free against H-alpha, textbook emissivities at 10,000 K), against the star lists of DECaPS at the place; other radio data
import runpy,pathlib,csv,io,numpy as np; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); tap,get=N['tap'],N['get']; r,d=253.20447,-31.66721
def p(t,x,n=1500): print('\n##',t,'\n',(x if x is not None else 'NO ANSWER')[:n],flush=True)
S=1.2e-26; g=3**.5/np.pi*(17.7+np.log(1e4**1.5/3e9)); ff=6.8e-38*1e4**-.5*g; Fa=S*2.86*1.24e-25/ff; print('H-alpha expected, no dust: %.2e erg/cm2/s (free-free factor %.2f)'%(Fa,g)); 
for E in (.39,1,2): A=2.53*E; f=Fa*10**(-.4*A); fl=f/1480; print(f'E(B-V) {E}: brightness in the r filter from H-alpha alone {-2.5*np.log10(fl/(3631e-23*2.998e18/6420**2)):.1f}')
b=tap(N['DL'],'decaps18.csv',f"SELECT ra,dec,mean_mag_g,mean_mag_r,mean_mag_i,mean_mag_z,maglimit_g,maglimit_r,maglimit_i,maglimit_z,nmag_ok_r FROM decaps_dr2.object WHERE ra BETWEEN {r-.006} AND {r+.006} AND dec BETWEEN {d-.005} AND {d+.005}",timeout=150)
if b:
    L=sorted(((np.hypot((float(x['ra'])-r)*np.cos(np.radians(d)),float(x['dec'])-d)*3600,x) for x in csv.DictReader(io.StringIO(b))),key=lambda q:q[0]); print('\nDECaPS',len(L),'stars; nearest:'); [print('  ',round(a,2),'arcsec',{k:v[:6] for k,v in x.items() if k[:2]=='me' or k[:4]=='magl'}) for a,x in L[:5]]
    m=sorted(float(x['mean_mag_r']) for a,x in L if x['mean_mag_r'] not in('','NaN','nan') and float(x['mean_mag_r'])>0); print('   faintest r here',[round(v,1) for v in m[-8:]])
for n,m0,z in (('W3',11.53,31.67),('W4',8.45,8.36)): print('AllWISE upper limit beside the place',n,round(z*10**(-.4*m0)*1000,2),'mJy')
p('VLA archive',tap('https://data-query.nrao.edu/tap/sync','nrao18.csv',f"SELECT TOP 40 obs_id,target_name,s_ra,s_dec,t_min,t_exptime,em_min,em_max,instrument_name FROM tap_schema.obscore WHERE CONTAINS(POINT('ICRS',s_ra,s_dec),CIRCLE('ICRS',{r},{d},0.2))=1",timeout=60))
p('CASDA pictures',(lambda b:b and b.decode('utf8','replace'))(get('https://casda.csiro.au/casda_vo_tools/tap/sync','casda18.csv',dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT DISTINCT obs_collection,obs_id,em_min,em_max,t_min,t_exptime FROM ivoa.obscore WHERE 1=CONTAINS(POINT('ICRS',{r},{d}),s_region) AND dataproduct_subtype='cont.restored.t0'"),timeout=90)),2500)

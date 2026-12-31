# last part, part 1: Gaia DR4 of R4 and of known pairs / known single red dwarfs; R4 exposures; lists; GALEX observations (one question to MAST)
import runpy,pathlib,csv,numpy as np; D=pathlib.Path(__file__).resolve().parent; X=runpy.run_path(str(D/'red-net.py')); get,tap,viz,ESA=X['get'],X['tap'],X['viz'],X['ESA']
r,d=296.63567,-56.41587
b=get('https://www.legacysurvey.org/viewer/exposures-tgz/','tgz/R4.tgz',dict(ra=f'{r}',dec=f'{d}',size=48,layer='ls-dr10-south'),timeout=200); print('R4 exposures',b and len(b),flush=True)
a=tap(ESA,'gaia4_R4.csv',f"SELECT * FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({r},{d},0.002))")
for m in a or []: print({k:m.get(k,'')[:22] for k in 'source_id parallax parallax_error pmra pmdec ruwe phot_g_mean_mag bp_rp phot_bp_mean_flux_over_error ipd_frac_multi_peak phot_variable_flag phot_variable_best_class classprob_dsc_combmod_quasar blended'.split()},flush=True)
print('SIMBAD',tap(X['SIM'],'simbad_R4.csv',f"SELECT main_id,ra,dec,otype FROM basic WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},0.0028))"),flush=True)
K=[{k:v for k,v in m.items()} for _,m in viz('wdms_known.tsv',[])]; o=[]
for m in K:
    try: g,rr,i,z=[float(m[c+'mag']) for c in 'griz']
    except: continue
    if .45<i-z<.8 and 17.2<i<18.5 and .4<np.polyval([-.59,3.487,1.067],i-z)-(g-i)<1.4: o.append(m)
print('known pairs like R3:',len(o)); o=o[:12]
S=viz('west2011.tsv',[('-source','J/AJ/141/97/catalog'),*[('-out',c) for c in('_RAJ2000','_DEJ2000','SpType','SpT','gmag','rmag','imag','zmag')],('imag','17.4..18.3'),('-out.max','40')],timeout=110); print('single dwarfs',None if S is None else (len(S),S[:2]),flush=True)
q=' OR '.join(f"1=CONTAINS(POINT(ra,dec),CIRCLE({float(m['RAJ2000'])},{float(m['DEJ2000'])},0.0006))" for m in o)
c='source_id,ra,dec,parallax,parallax_error,phot_g_mean_mag,bp_rp,phot_bp_mean_flux_over_error'
for m in tap(ESA,'gaia4_pairs.csv',f'SELECT {c} FROM gaiadr4.gaia_source WHERE {q}') or []: print(m)
import json
b=get('https://mast.stsci.edu/api/v0/invoke','galex_obs.json',{'request':json.dumps({'service':'Mast.Caom.Filtered.Position','format':'json','params':{'columns':'obs_id,obs_collection,filters,t_exptime,target_name,s_ra,s_dec,distance','filters':[{'paramName':'obs_collection','values':['GALEX','SWIFT']}],'position':'296.85, -56.44, 0.6'}})},timeout=100); print('MAST',b and b[:1500])

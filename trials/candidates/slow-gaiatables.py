# Gaia DR4 and DR3 tables about A and B and their neighbours of like brightness: peaks, misfit, parallax, activity, variability. Stops itself after two refusals in a row
import runpy,pathlib,csv,io,time,sys
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); tap,ESA,IRSA,S=[N[k] for k in('tap','ESA','IRSA','S')]; ids=','.join(v['sid'] for v in S.values())
def q(n,s,u=ESA):
    a=tap(u,n,s,timeout=200); time.sleep(4)
    if a is None: print(n,'did not answer',flush=True); return []
    L=list(csv.DictReader(io.StringIO(a))); print(n,len(L),flush=True); return L
C='source_id,ra,dec,phot_g_mean_mag,bp_rp,parallax,parallax_error,pmra,pmdec,ruwe,ipd_frac_multi_peak,ipd_frac_odd_win,ipd_frac_high_gof,ipd_gof_harmonic_amplitude,ipd_gof_harmonic_phase'
for s,r,lo,hi in(('A',.8,12.4,13.4),('B',1.6,12.9,14.6)):
    v=S[s]; w=f"CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{v['ra']},{v['de']},{r}))=1 AND phot_g_mean_mag BETWEEN {lo} AND {hi}"
    q(f'dr4_field_{s}.csv',f"SELECT {C} FROM gaiadr4.gaia_source WHERE {w}"); q(f'dr3_field_{s}.csv',f"SELECT {C} FROM gaia_dr3_source WHERE {w}",IRSA)
q('dr4_env.csv',f"SELECT * FROM gaiadr4.gaia_source_environment WHERE parent_source_id IN ({ids})")
for t in('ap_emission','ap_xp','ap_rvs','all_source_rvs','vari_summary','vari_rotation_modulation','vari_long_period_variable','vari_eclipsing_binary','nss_two_body_orbit','nss_acceleration_astro','all_source_flags','nss_resolved_pair','nss_multiplicity','nss_vim_fl','vari_yso','vari_flaring_star','vari_classifier_result','vari_short_timescale','rv_combined_orbital_solutions','rvs_two_body_orbit'):
    for r in q(f'dr4_{t}.csv',f"SELECT * FROM gaiadr4.{t} WHERE source_id IN ({ids})"): print('  ',{k:x[:60] for k,x in r.items() if x not in('','null','NaN') and any(z in k for z in('source_id','activityindex','halpha','period','amplitude','class','in_vari','teff_gsp','logg_gsp','mh_gsp','vbroad','trend','single','type'))and 'upper' not in k and 'lower' not in k})
q('dr3_metal.csv',"SELECT g.source_id,g.parallax,g.phot_g_mean_mag,g.bp_rp,g.ruwe,g.ipd_frac_multi_peak,a.mh_gspspec,a.mh_gspspec_lower,a.mh_gspspec_upper,a.logg_gspspec,a.flags_gspspec FROM gaiadr3.gaia_source AS g JOIN gaiadr3.astrophysical_parameters AS a USING(source_id) WHERE g.parallax>12 AND g.bp_rp BETWEEN 1.2 AND 1.95 AND g.phot_g_mean_mag<11.5 AND a.mh_gspspec IS NOT NULL")
q('dr4_active.csv',"SELECT TOP 4000 e.source_id,e.activityindex,e.activityindex_uncertainty,e.activityindex_input,x.teff_gspphot,x.logg_gspphot,s.phot_g_mean_mag,s.bp_rp,s.parallax FROM gaiadr4.gaia_source AS s JOIN gaiadr4.ap_emission AS e ON s.source_id=e.source_id JOIN gaiadr4.ap_xp AS x ON s.source_id=x.source_id WHERE s.random_index<30000000 AND s.phot_g_mean_mag<13.5 AND s.parallax>3 AND s.bp_rp BETWEEN 1.2 AND 1.7 AND e.activityindex IS NOT NULL")

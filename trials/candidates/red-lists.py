# other surveys and lists: all of VizieR within 3 arcsec of each star (copy in South Africa), Gaia DR4 at ESA, SIMBAD
import runpy,pathlib; X=runpy.run_path(str(pathlib.Path(__file__).with_name('red-net.py'))); tap,viz,get,P=X['tap'],X['viz'],X['get'],X['P']
for w,(r,d) in P.items():
    a=tap(X['ESA'],f'gaia4_{w}.csv',f"SELECT * FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({r},{d},0.002))"); print('\n##',w,'Gaia DR4 within 7.2 arcsec',None if a is None else len(a))
    for m in a or []: print({k:m.get(k,'')[:12] for k in 'source_id ra dec parallax parallax_error pmra pmra_error pmdec pmdec_error ruwe phot_g_mean_mag phot_bp_mean_mag phot_rp_mean_mag bp_rp phot_bp_rp_excess_factor ipd_frac_multi_peak ipd_frac_odd_win phot_variable_flag has_xp_continuous radial_velocity classprob_dsc_combmod_quasar classprob_dsc_combmod_whitedwarf phot_bp_n_obs phot_bp_mean_flux_over_error non_single_star'.split()})
    a=viz(f'all_{w}.tsv',[('-source','*'),('-c',f'{r}{d:+}'),('-c.rs','3'),('-out.max','5')],timeout=200); print('VizieR all tables',None if a is None else len(a))
    for t,m in a or []: print('  ',t,' '.join(f'{k}={v}' for k,v in m.items() if v)[:420])
    a=tap(X['SIM'],f'simbad_{w}.csv',f"SELECT main_id,ra,dec,otype FROM basic WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},0.0028))"); print('SIMBAD',a)

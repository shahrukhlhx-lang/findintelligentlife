# Gaia DR4 file store: light curves (blue1, blue2 with all stars of the same row group, look2), small spectra (coefficients), single velocities of look2
import runpy,pathlib,numpy as np,pyarrow.compute as pc,pickle
G=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-gaia-store.py'))); find,S,N=G['find'],G['S'],G['N']; H=N['H']
def pull(prod,w,cols,all_=False):
    o=H/f"{w}_{prod.split('/')[1]}.pkl"
    if o.exists(): return pickle.load(open(o,'rb'))
    r=find(prod,S[w])
    if not r: print(w,prod,'none'); return None
    t=r[1].read_row_group(r[2],columns=cols,use_threads=False)
    if not all_: t=t.filter(pc.equal(t['source_id'],S[w]))
    d={c:(t[c].to_numpy() if not str(t.schema.field(c).type).startswith(('list','large_list')) else t[c].to_pylist()) for c in t.column_names}
    pickle.dump(d,open(o,'wb')); print(prod,w,t.num_rows,'rows, MB so far',round(N['total']()/1e6,1),flush=True); return d
if __name__=='__main__':
    x=['source_id','bp_coefficients','bp_coefficient_errors','rp_coefficients','rp_coefficient_errors','bp_n_relevant_bases','rp_n_relevant_bases']
    r=find('Spectroscopy/XpContinuousMeanSpectrum',S['blue1']); print([c for c in r[3]]); x=[c for c in x if c in r[3] or c.endswith(('coefficients','errors'))]
    r=find('Spectroscopy/RvsTwoBodyOrbit',S['look2']); print(r and r[3])
    pull('Spectroscopy/RvsEpochParametersSingle','look2',['source_id','obs_time_rv','obs_time_bary_corr','radial_velocity','radial_velocity_error','radial_velocity_status','rv_outlier_probability'])
    for w in ('blue1','blue2','blue0','look9'): pull('Spectroscopy/XpContinuousMeanSpectrum',w,x)
    p=['source_id','g_obs_time','g_flux','g_flux_error']
    for w in ('blue1','blue2'): pull('Photometry/EpochPhotometry',w,p,True)
    pull('Photometry/EpochPhotometry','look2',p)

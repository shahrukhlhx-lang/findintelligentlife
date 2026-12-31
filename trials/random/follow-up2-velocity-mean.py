# A3: Gaia's mean velocity spectrum of star 3 of look 2, with the other stars of the same page
import runpy,pathlib,numpy as np,pickle; Q=pathlib.Path(__file__).parent; N=runpy.run_path(str(Q/'follow-up2-net.py')); H=N['H']; G=N['store'](); S=G['S']['look2']; P=runpy.run_path(str(Q/'follow-up2-page.py'))['page']; P.F=G['F']
r=G['find']('Spectroscopy/RvsMeanSpectrum',S); s=r[1].read_row_group(r[2],columns=['source_id'])['source_id'].to_numpy(); i=np.flatnonzero(s==S); print('in the file',i,'of',len(s),N['total']()/1e6)
if len(i):
    o=P(r,[int(i[0])],['index.list.element','flux.list.element','flux_error.list.element']); print({c:(len(v),min(v),max(v)) for c,v in o.items()},N['total']()/1e6)
    fl=r[1].read_row_group(r[2],columns=['source_id','combined_transits','combined_ccds','deblended_ccds','is_contaminated','has_spikes','invalid_radial_velocity','combination_method','normalisation_method']).to_pydict(); print({c:v[i[0]] for c,v in fl.items()}); pickle.dump((s,o,fl),open(H/'mean_spectra.pkl','wb')); [print(c,len(v[int(i[0])]),v[int(i[0])][:8]) for c,v in o.items()]

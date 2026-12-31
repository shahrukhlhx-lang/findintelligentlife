# small spectra (BP/RP) of Gaia DR4 from the kept coefficients, with GaiaXPy 3.0.0 (own environment outside the project). The table of correlations was not loaded (size), so errors of neighbouring points are treated as independent.
import pickle,pathlib,numpy as np,pandas as pd,sys
from gaiaxpy import calibrate
H=pathlib.Path(__file__).resolve().parents[2]/'data/random/follow-up'; rows=[]
for w in ('blue1','blue2','blue0','look9'):
    d=pickle.load(open(H/f'{w}_XpContinuousMeanSpectrum.pkl','rb')); r={'source_id':int(d['source_id'][0]),'solution_id':4545785689505005577}
    for b in('bp','rp'):
        n=len(d[f'{b}_coefficients'][0]); r|={f'{b}_basis_function_id':int(pickle.load(open(H/'xp_ids.pkl','rb'))[b]),f'{b}_n_parameters':n,f'{b}_coefficients':np.array(d[f'{b}_coefficients'][0],float),f'{b}_coefficient_errors':np.array(d[f'{b}_coefficient_errors'][0],float),f'{b}_coefficient_correlations':np.zeros(n*(n-1)//2),f'{b}_n_relevant_bases':int(d[f'{b}_n_relevant_bases'][0]),f'{b}_standard_deviation':1.0,f'{b}_relative_shrinking':0.}
    rows.append(r)
I=pickle.load(open(H/'xp_ids.pkl','rb')); own={r['source_id'] for r in rows}; names=['blue1','blue2','blue0','look9']
if (H/'xp_refs.pkl').exists():
    for i,(a,g) in pickle.load(open(H/'xp_refs.pkl','rb')).items():
        if i in own: continue
        r={'source_id':i,'solution_id':4545785689505005577}; names.append('ref '+str(i)[-6:]+' G'+g['phot_g_mean_mag'][:5]+' plx '+g['parallax'][:5])
        for b,co,er,n in (('bp',a[1],a[2],a[5]),('rp',a[3],a[4],a[6])): r|={f'{b}_basis_function_id':I[b],f'{b}_n_parameters':len(co),f'{b}_coefficients':np.array(co,float),f'{b}_coefficient_errors':np.array(er,float),f'{b}_coefficient_correlations':np.zeros(len(co)*(len(co)-1)//2),f'{b}_n_relevant_bases':n,f'{b}_standard_deviation':1.0,f'{b}_relative_shrinking':0.}
        rows.append(r)
D=pd.DataFrame(rows); s=np.arange(340,1000,2.)
c,sam=calibrate(D,sampling=s,save_file=False,release='dr4'); print(c.columns.tolist(),len(sam)); c.to_pickle(H/'xp_calibrated.pkl'); np.save(H/'xp_wave.npy',sam)
c.insert(0,'name',names); c.to_pickle(H/'xp_calibrated.pkl'); pickle.dump(rows,open(H/'xp_rows.pkl','wb'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(len(names),1,figsize=(13,3*len(names)))
for a,(_,r) in zip(ax,c.iterrows()):
    f,e=np.array(r['flux']),np.array(r['flux_error']); k=(sam>370)&(sam<900); p=np.polyval(np.polyfit(np.log(sam[k]),np.log(np.maximum(f[k],1e-30)),4),np.log(sam)); p=np.exp(p); a.fill_between(sam[k],(f-e)[k]/p[k],(f+e)[k]/p[k],alpha=.3); a.plot(sam[k],f[k]/p[k]); a.set_title(r['name']); a.set_ylim(.6,1.4)
    for l in (656.3,486.1,434.0,410.2,397): a.axvline(l,color='r',lw=.5)
    for l in (447.1,587.6,667.8,468.6): a.axvline(l,color='g',lw=.5,ls=':')
    k=(sam>640)&(sam<672); print(r['name'],'share at 656',round(float(np.interp(656,sam,f/p)),3),'+-',round(float(np.interp(656,sam,e/p)),3),'486',round(float(np.interp(486,sam,f/p)),3),'+-',round(float(np.interp(486,sam,e/p)),3),'434',round(float(np.interp(434,sam,f/p)),3),'+-',round(float(np.interp(434,sam,e/p)),3))
plt.tight_layout(); plt.savefig(H/'xp.png',dpi=50)

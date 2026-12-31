# A1: how wild is star 3 of look 2 among equally bright stars of equal temperature? needs velocity_block.npz; asks the archive once for temperatures
import runpy,pathlib,numpy as np,csv,io; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-net.py'))); H=N['H']; S=140728898420995584; z=np.load(H/'velocity_block.npz'); s=z['source_id']
ids=np.unique(s); a=''
for k in range(0,len(ids),700):
    if k and not (H/'raw'/f'rvs_{k}.csv').exists(): break # the archive refused twice at the second question, so it was not asked again
    x=N['tap'](N['ESA'],f'rvs_{k}.csv',f"SELECT source_id,rv_template_teff,rv_template_logg,rv_template_fe_h,rv_uwe,rv_std_dev,rv_mean_ccf_max,rv_nb_stat_transits,rv_nb_deblended_transits,rv_expected_sig_to_noise,scan_angle_signal_significance,scan_angle_signal_amplitude,vbroad,vbroad_error,radial_velocity_single_is_valid,rv_atm_param_star_teff,rv_atm_param_star_logg FROM gaiadr4.all_source_rvs WHERE source_id IN ({','.join(map(str,ids[k:k+700]))})",post=True,tries=2,timeout=200)
    if x is None: raise SystemExit('archive refused')
    a+=x if not a else x.split('\n',1)[1]
Q={int(r['source_id']):r for r in csv.DictReader(io.StringIO(a))}; F=lambda i,c:float(Q[i][c] or 'nan') if i in Q else np.nan
for k in (0,700): # stars without DR4 temperature: that of DR3 (IRSA)
    for r in csv.DictReader(io.StringIO((H/f'raw/dr3_{k}.csv').read_text())):
        i=int(r['source_id']); D3=globals().setdefault('D3',{}); D3[i]=r
DR4=set(Q); print('stars with DR4 temperature',len(DR4),'with DR3',len(D3))
def one(i,fl=2.):
    k=(s==i)&z['rv_validity_flag'].astype(bool)&np.isfinite(z['radial_velocity']+z['radial_velocity_error']+z['obs_time_rv']); t,v,e=z['obs_time_rv'][k],z['radial_velocity'][k].astype(float),z['radial_velocity_error'][k].astype(float); o=np.argsort(t); t,v,e=t[o],v[o],e[o]
    if len(v)<10: return None
    r=[]
    for f in (fl,0): q=np.hypot(e,f); r.append((((v-np.average(v,weights=q**-2))/q)**2).sum()/(len(v)-1))
    q=np.hypot(e,fl); d=abs(v[:,None]-v); w=(abs(t[:,None]-t)<=1); return len(v),np.median(z['grvs_mag'][s==i]),r[0],r[1],(d*w).max(),(d/np.hypot(q[:,None],q)*w).max(),np.median(e),v.std(ddof=1)
R={i:r for i in ids if (r:=one(i))}; m0=R[S][1]; me=R[S]; print('ours: n, brightness, chi2/dof with 2 km/s, without, largest change in a day km/s, in errors, middle error, scatter',np.round(me,2))
def show(name,L):
    A=np.array([R[i] for i in L if i!=S]); n=len(A); w=(A[:,2]>=me[2])&(A[:,5]>=me[5]); print(f'\n{name}: {n} stars | as large in chi2 {int((A[:,2]>=me[2]).sum())}, change in a day in errors {int((A[:,5]>=me[5]).sum())}, in km/s {int((A[:,4]>=me[4]).sum())}, scatter {int((A[:,7]>=me[7]).sum())} | WILD {int(w.sum())} = {w.mean():.4f} | chi2 middle {np.median(A[:,2]):.2f}, 95% {np.quantile(A[:,2],.95):.1f}, 99% {np.quantile(A[:,2],.99):.1f}; day km/s middle {np.median(A[:,4]):.1f}, 95% {np.quantile(A[:,4],.95):.0f}, 99% {np.quantile(A[:,4],.99):.0f}; errors 95% {np.quantile(A[:,5],.95):.1f}, 99% {np.quantile(A[:,5],.99):.1f}'); return [i for i in L if i!=S and R[i][2]>=me[2] and R[i][5]>=me[5]]
dm=.15; T=lambda i:abs(F(i,'rv_template_teff')-4500)<=250
L=[i for i in R if abs(R[i][1]-m0)<=dm and T(i)]
if len(L)<201: dm=.3; L=[i for i in R if abs(R[i][1]-m0)<=dm and T(i)]
print('brightness range',dm); W=show('4250-4750 K',L); W2=show('... and small stars (log g 4 or more)',[i for i in L if F(i,'rv_template_logg')>=4])
W3=show('ADDED LATER: small stars, 4250 to 5500 K, 0.3 mag',[i for i in R if 4250<=F(i,'rv_template_teff')<=5500 and F(i,'rv_template_logg')>=4]); W4=show('ADDED LATER: all in the block, 0.3 mag',list(R))
g=lambda i,c:float(D3[i][c] or 'nan') if i in D3 else np.nan
W5=show('ADDED LATER, DR3 temperatures for all: 4250-4750 K, 0.15 mag',[i for i in R if abs(R[i][1]-m0)<=.15 and abs(g(i,'rv_template_teff')-4500)<=250])
W6=show('ADDED LATER, DR3 temperatures for all: small stars, 4250 to 5500 K, 0.3 mag',[i for i in R if 4250<=g(i,'rv_template_teff')<=5500 and g(i,'rv_template_logg')>=4])
X=[i for i in R if np.isfinite(g(i,'ipd_frac_multi_peak'))]; hi=[i for i in X if g(i,'ipd_frac_multi_peak')>=10]; w=set(W+W2+W3+W4+W5+W6); print('ADDED LATER: second peak in Gaia pictures (10% or more):',len(hi),'of',len(X),'; among the wild',sum(i in hi for i in w),'of',sum(i in X for i in w)); show('   those with second peak',hi); show('   those without',[i for i in X if i not in hi])
print('\nthe wild ones and ours: match with pattern, teff, logg, width, scan significance, deblended, valid mean')
for i in [S]+sorted(w): print(i,np.round(R[i],1),[Q.get(i,{}).get(c,'')[:7] for c in('rv_mean_ccf_max','rv_template_teff','rv_template_logg','vbroad','scan_angle_signal_significance','rv_nb_deblended_transits','radial_velocity_single_is_valid')],'DR3: second peak %, ruwe, colour, parallax',[D3.get(i,{}).get(c,'')[:6] for c in('ipd_frac_multi_peak','ruwe','bp_rp','parallax')])
c=np.array([F(i,'rv_mean_ccf_max') for i in L if i!=S]); print('match with the pattern: middle',np.nanmedian(c),'ours lower than',np.nanmean(c>F(S,'rv_mean_ccf_max')))

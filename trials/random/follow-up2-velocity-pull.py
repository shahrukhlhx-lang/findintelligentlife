# A1: from the block of Gaia's velocity file that holds star 3 of look 2: all passes of stars about as bright in the velocity instrument; then their temperatures from the archive. Also: which other products lie in the Spectroscopy folder
import runpy,pathlib,numpy as np,pickle,re; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-net.py'))); H=N['H']; G=N['store'](); S=G['S']['look2']
b=N['get']('https://gaia-dr4.eu-1.cdn77-storage.com/','list_spectroscopy.xml',{'list-type':'2','max-keys':'1000','delimiter':'/','prefix':'Gaia/gdr4/Spectroscopy/'}); print(re.findall(r'<Prefix>Gaia/gdr4/Spectroscopy/([^<]*)</Prefix>',b.decode()))
(k,n),f,g,C=G['find']('Spectroscopy/RvsEpochParametersSingle',S); print(k,g)
o=H/'velocity_block.npz'
if not o.exists():
    col=lambda c:f.read_row_group(g,columns=[c],use_threads=False).column(0).to_numpy(zero_copy_only=False)
    s=col('source_id'); m=col('grvs_mag'); st=np.r_[0,np.flatnonzero(np.diff(s))+1]; ln=np.diff(np.r_[st,len(s)]); print('rows',len(s),'stars',len(st),'sorted by star',bool((np.diff(s)>=0).all()),'MB',N['total']()/1e6)
    med=np.array([np.nanmedian(m[a:a+l]) if np.isfinite(m[a:a+l]).any() else np.nan for a,l in zip(st,ln)]); j=np.flatnonzero(s[st]==S)[0]; print('ours: middle brightness',med[j],'passes',ln[j]); keep=np.repeat((abs(med-med[j])<=.3)&(ln>=10),ln); print('stars within 0.3 mag with 10 passes',int(((abs(med-med[j])<=.3)&(ln>=10)).sum()))
    d={'source_id':s[keep],'grvs_mag':m[keep]}
    for c in C:
        if c.startswith(('solution','source_id','els_prob','grvs_mag')) and c!='grvs_mag_error' or c in('raw_radial_velocity_error','grvs_flux','grvs_flux_error','rv_systematic_corr','obs_time_bary_corr'): continue
        d[c]=col(c)[keep]; print(c,round(N['total']()/1e6,1),flush=True)
    np.savez(o,**d)

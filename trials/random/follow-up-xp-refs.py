# added later: other blue stars in the same pieces of the Gaia file (already loaded): their colours and distances, as measured examples of white dwarfs and hot subdwarfs
import runpy,pathlib,numpy as np,pickle,csv,io
G=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-gaia-store.py'))); N=G['N']; H=N['H']; S=G['S']; x=['source_id','bp_coefficients','bp_coefficient_errors','rp_coefficients','rp_coefficient_errors','bp_n_relevant_bases','rp_n_relevant_bases']; A=[]
for w in ('blue1','blue2','blue0','look9'):
    r=G['find']('Spectroscopy/XpContinuousMeanSpectrum',S[w]); t=r[1].read_row_group(r[2],columns=x,use_threads=False)
    ok=np.array([a is not None and c is not None and len(a)==51 and len(c)==55 for a,c in zip(t['bp_coefficients'].to_numpy(zero_copy_only=False),t['rp_coefficients'].to_numpy(zero_copy_only=False))]); print(len(ok),'of these with both spectra',ok.sum()); t=t.filter(ok)
    b=np.stack(t['bp_coefficients'].to_numpy(zero_copy_only=False)); e=np.stack(t['bp_coefficient_errors'].to_numpy(zero_copy_only=False)); c=np.stack(t['rp_coefficients'].to_numpy(zero_copy_only=False)); f=np.stack(t['rp_coefficient_errors'].to_numpy(zero_copy_only=False)); s=t['source_id'].to_numpy(); q=b[:,0]/np.maximum(c[:,0],1e-9)
    n1,n2=t['bp_n_relevant_bases'].to_numpy(),t['rp_n_relevant_bases'].to_numpy(); own=np.flatnonzero(s==S[w])[0]; print(w,len(s),'own ratio BP/RP',round(float(q[own]),2),'middle',round(float(np.median(q)),2))
    k=np.flatnonzero((q>1.6)&(c[:,0]>0)&(b[:,0]/e[:,0]>30)); print('   blue ones',len(k)); A+=[(int(s[i]),b[i],e[i],c[i],f[i],int(n1[i]),int(n2[i]),float(q[i])) for i in k]
U={a[0]:a for a in A}; print(len(U)); ids=list(U)[:400]
a=N['tap'](N['ESA'],'xp_refs.csv',f"SELECT source_id,ra,dec,parallax,parallax_error,pm,phot_g_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE source_id IN ({','.join(map(str,ids))})",post=True,tries=4)
if a:
    L={int(r['source_id']):r for r in csv.DictReader(io.StringIO(a))}; pickle.dump({i:(U[i],L.get(i)) for i in U},open(H/'xp_refs.pkl','wb'))
    for i,r in L.items():
        p,e=float(r['parallax'] or 'nan'),float(r['parallax_error'] or 'nan'); g=float(r['phot_g_mean_mag'])
        if float(r['bp_rp'] or 9)<.35: print(i,'G',round(g,2),'BP-RP',r['bp_rp'][:6],'plx',round(p,2),'+-',round(e,2),'M_G',round(g+5*np.log10(p/100),1) if p>3*e else '?','BP S/N',round(float(U[i][1][0]/U[i][2][0])))

# figure: season values of A and B against comparison stars, W1 visits below
import runpy,pathlib,json,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=pathlib.Path(__file__).resolve().parent; T=runpy.run_path(str(D/'slow-trend.py'),run_name='x'); H,C,corr=T['H'],T['C'],T['corr']; neo=json.load(open(H/'neo.json')); fig,ax=plt.subplots(2,2,figsize=(11,7),sharex=True)
for j,(s,g,r) in enumerate((('A','654116200001114','654216200001780'),('B','345102100003767','345202100008236'))):
    for b,o,c in(('g',g,'tab:green'),('r',r,'tab:red')):
        Y,d,E,L,B,n,ks=corr(o,[x['oid_'+b] for x in C if x['of_g']==g])
        if b=='g': ax[0,j].plot(Y+.9,L.T,color='.8',lw=.6)
        ax[0,j].errorbar(Y+.9,d-d.mean(),B.std(0),fmt='o-',color=c,label={'g':'green','r':'red'}[b])
    n=neo[s+'W1']; ax[1,j].errorbar(2018+(np.array(n['t'])-58119)/365.25,n['d']-np.nanmean(n['d']),n['e'],fmt='s',ms=4,color='k',label='W1 (NEOWISE)'); [a.invert_yaxis() for a in ax[:,j]]; [a.legend() for a in ax[:,j]]; ax[0,j].set_title(f'{s}: ZTF, minus comparison stars (grey: those, green light)'); ax[1,j].set_xlabel('year'); ax[0,j].set_ylabel('magnitudes from the mean')
fig.tight_layout(); fig.savefig(H/'slow.png',dpi=90)

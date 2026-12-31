# Figure of the paper: every ZTF point used, against time, and folded with the orbital period.
import runpy,pathlib,io,contextlib,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=pathlib.Path(__file__).parent; R=D.parents[1]
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-depth.py'),run_name='x')
B,phase,ecl,season=[Q[k] for k in('B','phase','ecl','season')]
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'font.family':'STIXGeneral','mathtext.fontset':'stix','pdf.fonttype':42})
f,A=plt.subplots(2,2,figsize=(6.9,4.3),sharey='row',gridspec_kw={'width_ratios':[1.25,1]})
for i,(b,c) in enumerate((('r','#b03a2e'),('g','#2e7d4f'))):
    v=B[b]; ph=phase(v[:,0]); e=ecl(ph); ph=(ph-.62706)%1; t=2000+(v[:,1]-51544.5)/365.25; a,z=A[i]
    a.errorbar(t[~e],v[~e,2],v[~e,3],fmt='o',ms=2.2,lw=.4,c=c,alpha=.75,label='outside eclipses'); a.plot(t[e],v[e,2],'x',ms=3,mew=.6,c='#888',label='in eclipse, not used for the fading')
    s=season(v[:,1]) if np.ndim(season(v[:,1])) else np.array([season(x) for x in v[:,1]])
    for y in np.unique(s):
        k=(s==y)&~e
        if k.sum()>=2: a.hlines(np.median(v[k,2]),t[k].min()-.05,t[k].max()+.05,color='k',lw=1.6,zorder=5)
    a.set_ylabel(f'${b}$ (mag)'); early=s<=2019; late=s>=2023
    for k,m,l in((early,'#1f4e79','seasons 2017 to 2019'),(late,'#c45a00','seasons 2023 and 2024')):
        for d in(-1,0,1):
            q=ph+d; w=k&(q>-.3)&(q<1.3); z.plot(q[w],v[w,2],'o',ms=2.4,c=m,alpha=.8,mew=0,label=l if d==0 else None)
    a.invert_yaxis(); a.set_ylim(17.27 if b=='r' else None,None); print(b,len(v),'outside',int((~e).sum()),'in eclipse',int(e.sum()))
A[0,0].legend(frameon=False,fontsize=7,loc='lower left',handletextpad=.3); A[0,1].legend(frameon=False,fontsize=7,loc='lower center',handletextpad=.1); A[1,0].set_xlabel('Year'); A[1,1].set_xlabel('Orbital phase (deeper eclipse at 0)')
plt.tight_layout(); plt.savefig(R/'pages/paper/figure-2.pdf'); plt.savefig(R/'pages/paper/figure-2.png',dpi=170)

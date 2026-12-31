# c_sheet.py : shot 15: picture and time plot of every picked object
import sys,csv; sys.path.insert(0,'../s11'); from hips import *; import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R,D=41.2172,1.7447; big=Image.open(sys.argv[1] if len(sys.argv)>1 else 'field_ls.jpg').convert('RGB'); T=list(csv.DictReader(open('neo.csv'))); lab=np.load('lab.npz')['lab']; g=lambda c:np.array([float(r[c]) if r[c] not in('','null') else np.nan for r in T]); t,w1,w2,qf=map(g,'mjd w1mpro w2mpro qual_frame'.split()); cc=np.array([r['cc_flags'][:2]=='00' for r in T])
P=list(csv.DictReader(open('picked.csv')))
for why in dict.fromkeys(r['why'] for r in P):
    Q=[r for r in P if r['why']==why]; K=-(-len(Q)//5); fig,ax=plt.subplots(K,10,figsize=(27,3.2*K),gridspec_kw=dict(width_ratios=[1,1.6]*5),squeeze=False); [a.axis('off') for a in ax.flat]
    for k,r in enumerate(Q):
        a,b=ax[k//5,k%5*2],ax[k//5,k%5*2+1]; a.axis('on'); b.axis('on'); x,y=xy(R,D,float(r['ra']),float(r['dec'])); a.imshow(np.asarray(big.crop((int(x)-40,int(y)-40,int(x)+40,int(y)+40))),extent=(20,-20,-20,20)); a.add_patch(plt.Circle((0,0),3,fill=False,color='yellow',lw=.7)); a.set_title(f"{k+1} {r['ra']} {r['dec']}",fontsize=7); a.tick_params(labelsize=6)
        m=(lab==int(r['id'])); u=m&cc&(qf>0); b.plot(t[u],w1[u],'b.',ms=2,label='W1'); b.plot(t[u],w2[u],'r.',ms=2,label='W2'); b.plot(t[m&~u],w1[m&~u],'x',color='grey',ms=2); b.invert_yaxis(); b.tick_params(labelsize=6); b.set_title(f"W1 {r['W1']} W1-W2 {r['colour']}+-{r['colour_err']} n {float(r['n_used']):.0f} chi {r['chi2_visit']}",fontsize=7)
    fig.suptitle(f'Shot 15, {why}: picture (arcsec, north up, east left; ring 3 arcsec) and NEOWISE W1 blue, W2 red (mag) against date (MJD)'); plt.tight_layout(rect=(0,0,1,.985)); plt.savefig(f'look_{why}.png',dpi=60); plt.close()

# Figure of the paper: season values outside the eclipses. Catalogue: trend.json (pair-trend.py). Own measuring and ZTF lists: numbers of pair-ztf-own-result.txt and pair-ztf-lists-result.txt.
import json,re,pathlib,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=pathlib.Path(__file__).parent; R=D.parents[1]; J=json.load(open(R/'data/candidates/pair/trend.json'))
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','font.family':'STIXGeneral','mathtext.fontset':'stix','pdf.fonttype':42})
own={b:dict((int(a),tuple(map(float,c.split(',')))) for a,c in re.findall(r'(\d{4}): \(([^)]*)\)',t)) for b,t in zip('gr',re.findall(r'season values \{(.*?)\}',(D/'pair-ztf-own-result.txt').read_text())[:2])}
lst={}
for b,t in zip('gr',re.findall(r'^\{(2018.*)\}$',(D/'pair-ztf-lists-result.txt').read_text(),re.M)): lst[b]={int(a):(float(m),float(e)) for a,m,e in re.findall(r'(\d{4}): \(np\.float64\(([\d.]+)\), np\.float64\(([\d.]+)\)',t)}
import runpy,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): Q=runpy.run_path(str(D/'pair-trend.py'),run_name='x')
def serr(b,Y): v=Q['X'][Q['ME'][b]]; o=~Q['ecl'](Q['phase'](v[:,0])); q=Q['season'](v[o,1]); m=v[o,2]; return [1.253*np.std(m[q==u],ddof=1)/np.sqrt((q==u).sum()) for u in Y] # error of a median
f,A=plt.subplots(1,2,figsize=(6.9,2.75),sharey=True)
for a,b,n,big in zip(A,'rg',('$r$ band','$g$ band'),(.013,.036)):
    Y=np.array(J[b]['Y']); d=np.array(J[b]['d']); z=d[Y==2018][0]
    a.axhspan(-big,big,color='#d9d9d9',lw=0,label='largest change of 100 comparison stars'); a.axhline(0,c='#888',lw=.6)
    a.errorbar(Y,d-z,serr(b,Y),fmt='o-',c='#1f4e79',ms=5,lw=1.2,label='ZTF light curves')
    o=own[b]; x=np.array(sorted(o)); a.errorbar(x+.13,[o[k][0] for k in x],[o[k][1] for k in x],fmt='s',c='#c45a00',ms=4.5,lw=1,mfc='white',label='our own photometry')
    l=lst[b]; x=np.array(sorted(l)); a.errorbar(x-.13,[l[k][0]-l[2018][0] for k in x],[l[k][1] for k in x],fmt='^',c='#3c7d5a',ms=4,lw=1,label='ZTF source lists')
    a.set_title(n,loc='left',fontsize=10); a.set_xlabel('Season (from August of the year)'); a.set_xticks(range(2017,2026)); a.tick_params(axis='x',labelsize=8)
A[0].invert_yaxis(); A[0].set_ylabel('Change since 2018 (mag; down = fainter)'); A[0].legend(frameon=False,fontsize=7.5,loc='lower left'); plt.tight_layout(); plt.savefig(R/'pages/paper/figure-1.png',dpi=200); plt.savefig(R/'pages/paper/figure-1.pdf')
print({b:len(own[b]) for b in own},{b:len(lst[b]) for b in lst})

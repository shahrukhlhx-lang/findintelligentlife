# A3: width and shape of the lines in the mean velocity spectrum of star 3 of look 2 against stars of the same page. Pattern = middle of cool stars of the page (ours left out). 961 steps, 846 to 870 nm
import pathlib,numpy as np,pickle,csv; H=pathlib.Path(__file__).resolve().parents[2]/'data/random/follow-up2'; S=140728898420995584; s,o,fl=pickle.load(open(H/'mean_spectra.pkl','rb')); f,e=o['flux.list.element'],o['flux_error.list.element']; w=np.linspace(846,870,961)
D={int(r['source_id']):r for k in(0,700) for r in csv.DictReader(open(H/f'raw/dr3_{k}.csv'))}; Q={int(r['source_id']):r for r in csv.DictReader(open(H/'raw/rvs_0.csv'))}; g=lambda i,c:float((Q.get(i) or {}).get(c) or D.get(i,{}).get(c) or 'nan')
J={int(s[i]):i for i in f if len(f[i])==961}; me=J[S]
import runpy; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-net.py'))); b=N['get'](N['IRSA'],'dr3_page.csv',dict(QUERY=f"SELECT source_id,rv_template_teff,rv_template_logg,vbroad,grvs_mag,bp_rp,parallax,phot_g_mean_mag FROM gaia_dr3_source WHERE source_id IN ({','.join(map(str,J))})",FORMAT='csv'),post=True,bad=N['err'],timeout=200); D.update({int(r['source_id']):{**D.get(int(r['source_id']),{}),**r} for r in csv.DictReader(b.decode().splitlines())}) # added later
print('stars on the page',len(J),'with temperature known',sum(np.isfinite(g(i,'rv_template_teff')) for i in J))
z=np.load(H/'velocity_block.npz'); 
def rough(i): k=(z['source_id']==i)&z['rv_validity_flag'].astype(bool); v,q=z['radial_velocity'][k].astype(float),np.hypot(z['radial_velocity_error'][k].astype(float),2); return (((v-np.average(v,weights=q**-2))/q)**2).sum()/(len(v)-1),v.std()
cool=[i for i in J if 4000<=g(i,'rv_template_teff')<=5250 and i!=S and 1/np.median(e[J[i]])>=10]; print('cool ones',len(cool))
dl=np.log(870/846)/960; lw=np.linspace(np.log(846.2),np.log(869.8),4000); kms=(lw[1]-lw[0])*299792.458
def pre(i): y=np.interp(np.exp(lw),w,f[J[i]]); return y/np.polyval(np.polyfit(lw-lw.mean(),y,3),lw-lw.mean())-1
Y={i:pre(i) for i in cool+[S]}; sm=lambda i:g(i,'rv_template_logg')>=4
def ccf(y,p,m=int(400/ (np.log(869.8/846.2)/3999*299792.458))): 
    y=y[m:-m]-y[m:-m].mean(); r=[]
    for k in range(-m,m+1): q=p[m+k:len(p)-m+k]; q=q-q.mean(); r.append((y*q).sum()/np.sqrt((y*y).sum()*(q*q).sum()))
    return np.arange(-m,m+1)*kms,np.array(r)
def width(x,c): 
    i=c.argmax(); h=c[i]/2; a=i
    while a>0 and c[a]>h: a-=1
    b=i
    while b<len(c)-1 and c[b]>h: b+=1
    return x[b]-x[a]
out=[]
for i in cool+[S]:
    P=np.median([Y[j] for j in cool if j!=i],0); x,c=ccf(Y[i],P); a,b=rough(i) if (z['source_id']==i).any() else (np.nan,np.nan); sn=1/np.median(e[J[i]]); pk=[k for k in range(1,len(c)-1) if c[k]>c[k-1] and c[k]>c[k+1] and c[k]>.5*c.max()]; out.append((i,c.max(),width(x,c),sn,g(i,'rv_template_teff'),g(i,'rv_template_logg'),a,b,[round(-x[k]) for k in pk])); 
    if i==S: xs,cs=x,c
W=np.array([r[2] for r in out[:-1]]); print('ours: match, width km/s, S/N, T, logg, chi2/dof, scatter, peaks',out[-1]); print('width of the others: middle',np.median(W).round(),'5-95%',np.quantile(W,[.05,.95]).round(),'as wide as ours',(W>=out[-1][2]).sum(),'of',len(W)); print('match middle',np.median([r[1] for r in out[:-1]]).round(2)); sw=[r for r in out[:-1] if r[5]>=4]; print('small stars:',[(round(r[1],2),round(r[2]),round(r[3]),r[4],round(r[6],1)) for r in sw]); print('widest',[(r[0],round(r[1],2),round(r[2]),round(r[3]),r[4],r[5],round(r[6],1)) for r in sorted(out[:-1],key=lambda r:-r[2])[:5]])
# two copies of the pattern of a small star (or of the middle star), each shifted and smeared: best pair against best single
from scipy.ndimage import gaussian_filter1d as gf
P=np.median([Y[r[0]] for r in sw],0) if len(sw)>=5 else np.median([Y[j] for j in cool],0); er=np.interp(np.exp(lw),w,e[me])*np.sqrt(4000/961.); y=Y[S]; m=60
def fit(cols): A=np.c_[tuple(cols)+(np.ones(len(y)),)][m:-m]/er[m:-m,None]; q=y[m:-m]/er[m:-m]; c,*_=np.linalg.lstsq(A,q,rcond=None); return ((q-A@c)**2).sum(),c
sh=lambda P,v:np.interp(lw-v/299792.458,lw,P); n=961
one=min(((*fit([sh(gf(P,s_/kms) if s_ else P,v)]),v,s_) for v in range(-150,151,5) for s_ in range(0,101,5)),key=lambda r:r[0]); two=min(((*fit([sh(P,v),sh(P,u)]),v,u) for v in range(-150,151,5) for u in range(v+20,151,5)),key=lambda r:r[0]); print('one smeared star: chi2',round(one[0],1),'strength',one[1].round(2),'shift, smear',one[2:],'| two sharp stars:',round(two[0],1),'strengths',two[1].round(2),'shifts',two[2:],'for',n)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; F,a=plt.subplots(2,1,figsize=(13,8)); a[0].plot(np.exp(lw),y+1,label='star 3 of look 2'); a[0].plot(np.exp(lw),P+.6,label='middle of the comparison stars'); a[0].legend(); a[0].set_xlabel('nm'); a[1].plot(-xs,cs,label='star'); a[1].plot(-xs,ccf(Y[cool[0]],P)[1],label='a comparison star'); a[1].legend(); a[1].set_xlabel('km/s'); plt.savefig(H/'look2-lines.png',dpi=60)

# added later: two smeared stars, and the rotation profile: one star with v sin i
def rot(P,v0):
    x=np.arange(-int(v0/kms),int(v0/kms)+1)*kms/v0; k=2*(1-.6)*np.sqrt(np.clip(1-x*x,0,1))+np.pi*.6/2*(1-x*x); return np.convolve(P,k/k.sum(),'same')
r=min(((*fit([sh(rot(P,q),v)]),v,q) for v in range(-60,61,5) for q in range(20,221,10)),key=lambda r:r[0]); print('one star turning fast: chi2',round(r[0],1),'strength, shift, v sin i',r[1].round(2),r[2:])
q=min(((*fit([sh(gf(P,a_/kms),v),sh(gf(P,a_/kms),u)]),v,u,a_) for v in range(-100,101,10) for u in range(v+20,121,10) for a_ in(10,20,30,40,50,60)),key=lambda r:r[0]); print('two smeared stars: chi2',round(q[0],1),q[1].round(2),q[2:]); print('no smear, one star',round(min(fit([sh(P,v)])[0] for v in range(-100,101,5)),1))

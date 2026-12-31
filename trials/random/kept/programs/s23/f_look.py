# f_look.py : four kinds of contradiction between Gaia (DR4 light curves, DR3 list) and ZTF (object list DR24). Output table.csv, pick.csv, pictures
import csv,pathlib,numpy as np; from scipy.spatial import cKDTree
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=pathlib.Path(__file__).parent; R,D=285.9258,-12.3291; rng=np.random.default_rng(23); fl=lambda x:float(x) if x not in('','null') else np.nan
S=list(csv.DictReader(open(H/'raw/gaia3.csv'))); ids=np.array([int(r['source_id']) for r in S]); c=lambda k:np.array([fl(r[k]) for r in S]); ra,de,G,C,ru=c('ra'),c('dec'),c('phot_g_mean_mag'),c('bp_rp'),c('ruwe'); f=np.cos(np.radians(D))*3600
xy=np.c_[(ra-R)*f,(de-D)*3600]; tr=cKDTree(xy); nn=tr.query(xy,k=2)[0][:,1]; inc=np.hypot(*xy.T)<720
Z=list(csv.DictReader(open(H/'raw/ztf.csv'))); z=lambda k:np.array([fl(r[k]) for r in Z]); zx=np.c_[(z('ra')-R)*f,(z('dec')-D)*3600]; fc=np.array([r['filtercode'] for r in Z]); zn,zm,zr=z('ngoodobs'),z('medianmag'),z('magrms')
L=dict(np.load(H/'lc.npz')); o=np.argsort(L['sid'],kind='stable'); sid=L['sid'][o]; u,st=np.unique(sid,return_index=True); sp=dict(zip(u,np.split(o,st[1:])))
def lc(i):
    k=sp[i]; t,y,e=[L[q][k].astype(float) for q in 'tfe']; g=np.isfinite(t+y+e)&(y>0)&(e>0); t,y,e=t[g],y[g],e[g]; j=np.argsort(t); t,y,e=t[j],y[j],e[j]; m=np.median(y) if len(y) else 1; return t,y/m,e/m
n=len(ids); why={'in circle':int(inc.sum()),'light curve fetched':0,'RUWE above 1.4 or none':0,'neighbour <0.5"':0,'fewer than 15':0}; use=np.zeros(n,bool); gs=np.full(n,np.nan); ge=np.full(n,np.nan); gn=np.zeros(n,int)
for a in range(n):
    if not inc[a] or ids[a] not in sp: continue
    why['light curve fetched']+=1
    if not ru[a]<=1.4: why['RUWE above 1.4 or none']+=1; continue
    if nn[a]<.5: why['neighbour <0.5"']+=1; continue
    t,y,e=lc(ids[a]); k=e<3*np.median(e) if len(e) else []
    if len(t)<15: why['fewer than 15']+=1; continue
    use[a]=True; gn[a]=len(t); gs[a]=y[k].std()*1.0857; ge[a]=np.median(e)*1.0857
print(why,'used',use.sum())
def match(b): # ZTF object with most measurements within 1.5"
    q=np.flatnonzero((fc==b)&(zn>=30)); t2=cKDTree(zx[q]); r=np.full(n,-1)
    for a,h in enumerate(t2.query_ball_point(xy,1.5)):
        if h: r[a]=q[max(h,key=lambda v:zn[q[v]])]
    return r
mr,mg=match('zr'),match('zg'); ok=use&(mr>=0); print('with ZTF r',ok.sum(),'of these also g',(ok&(mg>=0)).sum())
def rel(s,m,w): # scatter divided by the middle scatter of equally bright stars
    out=np.full(len(s),np.nan)
    for a in np.flatnonzero(w): out[a]=s[a]
    b=np.floor(m*2); 
    for v in np.unique(b[w]): k=w&(b==v); out[k]=s[k]/np.median(s[k]) if k.sum()>=10 else np.nan
    return out
zm_r=np.where(mr>=0,zm[mr],np.nan); zs_r=np.where(mr>=0,zr[mr],np.nan); zs_g=np.where(mg>=0,zr[mg],np.nan); zm_g=np.where(mg>=0,zm[mg],np.nan)
gR=rel(gs,G,use); zR=rel(zs_r,zm_r,ok); zG=rel(zs_g,zm_g,use&(mg>=0))
A=ok&(zR>3)&(gR<1.3); B=ok&(gR>3)&(zR<1.3); w=ok&np.isfinite(C); d=zm_r-G; p=np.polyfit(C[w],d[w],3); 
for _ in range(5): r_=d-np.polyval(p,C); s=1.4826*np.nanmedian(abs(r_[w])); k=w&(abs(r_)<4*s); p=np.polyfit(C[k],d[k],3)
r_=d-np.polyval(p,C); lim=max(.5,6*s); Cc=w&(abs(r_)>lim); anyz=cKDTree(zx).query(xy,k=1)[0]; Dd=use&(G<18.5)&(anyz>1.5)
print(f'a {A.sum()} b {B.sum()} c {Cc.sum()} (usual scatter {s:.3f} mag, limit {lim:.2f}) d {Dd.sum()} of {(use&(G<18.5)).sum()} brighter than 18.5'); iso=nn>4
print('without a Gaia neighbour within 4": a',(A&iso).sum(),'b',(B&iso).sum(),'c',(Cc&iso).sum(),'d',(Dd&iso).sum(),'; share of all used stars that have none',round((iso&use).sum()/use.sum(),3))
rows=[]
def row(a,t): 
    j=[x for x in tr.query_ball_point(xy[a],4) if x!=a]; rows.append(dict(kind=t,id=ids[a],ra=round(ra[a],5),dec=round(de[a],5),G=round(G[a],2),bp_rp=round(C[a],2),n_gaia=gn[a],gaia_scatter=round(gs[a],4),gaia_rel=round(gR[a],2),ztf_r=round(zm_r[a],2),n_ztf=int(zn[mr[a]]) if mr[a]>=0 else 0,ztf_scatter=round(zs_r[a],4),ztf_rel=round(zR[a],2),ztf_g_rel=round(zG[a],2),off_mag=round(r_[a],2),near_arcsec=round(nn[a],1),near_brightest=round(min([G[x] for x in j],default=99),1),oid=Z[mr[a]]['oid'] if mr[a]>=0 else ''))
for t,m,key in (('a',A,-zR),('b',B,-gR),('c',Cc,-abs(r_)),('d',Dd,G)):
    q=np.flatnonzero(m); q=q[np.argsort(key[q])]; [row(a,t+('*' if iso[a] else '')) for a in q]
with open(H/'table.csv','w',newline='') as o: wr=csv.DictWriter(o,rows[0].keys()); wr.writeheader(); wr.writerows(rows)
pick=[]
for t in 'abcd':
    q=[r for r in rows if r['kind'][0]==t]; q=[r for r in q if '*' in r['kind']][:6] or q[:6]; pick+=q; print('kind',t,'(alone within 4 arcsec first)'); [print('  ',*r.values()) for r in q]; e=[r for r in rows if r['kind'][0]==t][:6]; print('   most extreme of all:',[(r['ra'],r['dec'],r['G'],r['near_arcsec']) for r in e])
with open(H/'pick.csv','w',newline='') as o: wr=csv.DictWriter(o,rows[0].keys()); wr.writeheader(); wr.writerows(pick)
def draw(q,name,ttl):
    r=-(-len(q)//6); fig,ax=plt.subplots(r,6,figsize=(30,3.2*r),squeeze=False)
    for a,(i,s_) in zip(ax.ravel(),q): t,y,e=lc(i); k=e<5*np.median(e); a.errorbar(t[k],y[k],e[k],fmt='k.',ms=4,lw=.6); a.set_title(s_,fontsize=9); a.set_xlabel('DR4 time, days',fontsize=8); a.set_ylabel('G flux / median',fontsize=8)
    fig.suptitle(ttl); plt.tight_layout(); plt.savefig(H/name,dpi=50); plt.close()
rd=sorted(rng.choice(np.flatnonzero(use),30,replace=False)); draw([(ids[a],f'{ra[a]:.5f} {de[a]:.5f} G {G[a]:.2f}') for a in rd],'pic_random30.png','shot 23, Gaia DR4, 30 random stars')
draw([(r['id'],f"{r['kind']} {r['ra']} {r['dec']} G {r['G']}") for r in pick],'pic_pick_gaia.png','shot 23, Gaia light curves of the picked contradictions')
fig,ax=plt.subplots(1,3,figsize=(24,7)); k=ok; ax[0].loglog(gR[k],zR[k],'k.',ms=2); ax[0].loglog(gR[A|B],zR[A|B],'r.'); ax[0].set_xlabel('Gaia scatter / middle scatter'); ax[0].set_ylabel('ZTF r scatter / middle scatter'); ax[1].plot(C[w],d[w],'k.',ms=2); v=np.linspace(np.nanmin(C),np.nanmax(C),99); ax[1].plot(v,np.polyval(p,v),'r'); ax[1].set_ylim(-3,2); ax[1].set_xlabel('Gaia BP-RP'); ax[1].set_ylabel('ZTF r - Gaia G'); ax[2].plot(G[w],r_[w],'k.',ms=2); ax[2].plot(G[w&iso],r_[w&iso],'b.',ms=4); ax[2].set_ylim(-3,2); ax[2].set_xlabel('G'); ax[2].set_ylabel('difference after fit (blue: alone within 4 arcsec)'); [a.set_title('shot 23') for a in ax]; plt.savefig(H/'pic_overview.png',dpi=50)

# e_measure.py : measures every AllWISE star in every cut-out, takes out zero point and colour, finds contradictions. Output meas.csv, stars.csv, extra.csv
import csv,io,pathlib,warnings,numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.interpolate import RegularGridInterpolator; from scipy.spatial import cKDTree; from scipy.ndimage import maximum_filter,median_filter
H=pathlib.Path(__file__).resolve().parent; R,D=141.9927,-28.0370; fl=lambda x:float(x) if x not in('','null') else np.nan
A=list(csv.DictReader(open(H/'raw/allwise.csv'))); c=lambda k:np.array([fl(r[k]) for r in A]); ra,de=c('ra'),c('dec'); M=np.array([c(k) for k in('j_m_2mass','h_m_2mass','k_m_2mass','w1mpro','w2mpro')]); W=np.array([1.235,1.662,2.159,3.353,4.603]); F0=np.array([1594,1024,666.7,309.5,171.8]); LF=np.log(F0[:,None]*10**(-.4*M))
xy=np.c_[(ra-R)*np.cos(np.radians(D)),de-D]*3600; tr=cKDTree(xy); w1=M[3]; iso=np.array([all(not(w1[j]<w1[i]+2.5) for j in tr.query_ball_point(xy[i],15) if j!=i) for i in range(len(A))]); use=np.isfinite(M).all(0)&(w1>7)&(w1<13.5)&iso&(np.hypot(*xy.T)<720); print('AllWISE',len(A),'used stars',use.sum(),'not alone',((w1>7)&(w1<13.5)&~iso&(np.hypot(*xy.T)<720)).sum())
def wave(d):
    h=fits.Header.fromstring((H/f'raw/wave/{d}_head.bin').read_bytes()[2880:28800].split(b'END'+b' '*77)[0].decode('latin1')); b=(H/f'raw/wave/{d}_tail.bin').read_bytes(); b=b[b.find(b'XTENSION'):]; t=fits.open(io.BytesIO(fits.PrimaryHDU().header.tostring().encode()+b))[1].data[0]; X,Y,V=[np.array(q) for q in t]; V=V.reshape(-1,len(X),2) if V.size==len(X)*len(Y)*2 else V
    return h['CRPIX1'],h['CRPIX2'],RegularGridInterpolator((Y.astype(float),X.astype(float)),V[...,0],bounds_error=False,fill_value=None)
BAD=0
for b in (0,1,2,4,6,7,9,10,11,14,15,17,19): BAD|=1<<b   # TRANSIENT OVERFLOW SUR_ERROR(2) PHANTOM(4) NONFUNC(6) DICHROIC(7) MISSING(9) HOT COLD PHANMISS(14) NONLINEAR(15) PERSIST(17) OUTLIER(19)
g=np.arange(-9,10); GX,GY=np.meshgrid(g,g); meas=[]; ext=[]; info=[]
for r in csv.DictReader(open(H/'cuts.csv')):
    if not r['file']: continue
    b=(H/r['file']).read_bytes(); h=fits.open(io.BytesIO(b+b'\0'*4000000),ignore_missing_end=True); hd=h[1].header; I=h[1].data.astype(float); FL=h[2].data; cx,cy,wv=wave(r['det']); w=WCS(hd,key=' ') if True else None; px,py=w.all_world2pix(ra,de,0); ny,nx=I.shape
    bad=(FL&BAD)!=0; I[bad&~np.isfinite(I)]=np.nan; om=(6.15/206265)**2*1e12; out=np.full(len(A),np.nan); er=out.copy(); lam=out.copy()
    for i in range(len(A)):
        x0,y0=int(round(px[i])),int(round(py[i]))
        if not(9<=x0<nx-9 and 9<=y0<ny-9): continue
        s=I[y0-9:y0+10,x0-9:x0+10]; q=np.hypot(GX+x0-px[i],GY+y0-py[i]); a=q<2.5; rg=(q>5)&(q<8)&np.isfinite(s)&~bad[y0-9:y0+10,x0-9:x0+10]; 
        if (bad[y0-9:y0+10,x0-9:x0+10][a]).any() or not np.isfinite(s[a]).all() or rg.sum()<40: continue
        m=np.median(s[rg]); sd=1.4826*np.median(abs(s[rg]-m)); out[i]=(s[a]-m).sum()*om; er[i]=sd*np.sqrt(a.sum()*(1+a.sum()/rg.sum()*1.57))*om   # MJy/sr -> microJy... per pixel
        lam[i]=float(wv((py[i]+cy-hd['CRPIX2'],px[i]+cx-hd['CRPIX1'])))
    l=np.nanmedian(lam); ex=np.array([np.interp(np.log(l),np.log(W),LF[:,i]) if np.isfinite(LF[:,i]).all() else np.nan for i in range(len(A))])+np.log(1e6)
    j=M[0]-M[2]; k=use&(out>10*er); y=np.log(out)-ex; t=k.copy()
    for _ in range(6): p=np.polyfit(j[t],y[t],1); s=y-np.polyval(p,j); sg=1.4826*np.median(abs(s[t])); t=k&(abs(s)<3*sg)
    info.append((r['det'],r['mjd'],round(l,3),k.sum(),round(np.exp(np.polyval(p,.6)),3),round(sg,3)))
    zero=np.exp(np.polyval(p,j)); 
    for i in np.flatnonzero(use&np.isfinite(out)): meas.append((i,r['det'],float(r['mjd']),round(float(lam[i]),4),round(out[i]),round(er[i]),round(np.exp(ex[i])*zero[i]),r['file']))
    J=np.where(np.isfinite(I),I,np.nanmedian(I)); J=J-median_filter(J,15); sd=1.4826*np.median(abs(J)); pk=(J==maximum_filter(J,5))&(J>10*sd)&~bad; yy,xx=np.where(pk); ar,ad=w.all_pix2world(xx,yy,0); [ext.append((r['det'],r['mjd'],a,d,J[v,u]/sd)) for a,d,u,v in zip(ar,ad,xx,yy) if np.hypot((a-R)*np.cos(np.radians(D)),d-D)<.2]
print('detector, mjd, middle wavelength, stars, measured/expected for J-Ks 0.6, scatter'); [print(*i) for i in info]
with open(H/'meas.csv','w',newline='') as o: q=csv.writer(o); q.writerow('star,det,mjd,um,microJy,err,expected,file'.split(',')); q.writerows(meas)
S={}
for m in meas: S.setdefault((m[0],m[1]),[]).append(m)
rows=[]; ca=cb=ntest=0
for (i,d),v in S.items():
    f,e,x=np.array([q[4] for q in v],float),np.array([q[5] for q in v],float),np.array([q[6] for q in v],float); 
    if len(v)>=5: ntest+=1
    k=f/x-1; m=np.median(k); u=1.2533*k.std(ddof=1)/np.sqrt(len(k)) if len(k)>2 else np.nan; u=max(u,np.median(e/x)*1.25/np.sqrt(len(k))) if u==u else u; miss=((x>10*e)&(f<3*e)).sum(); A_=len(v)>=5 and abs(m)>.25 and abs(m)>6*u; B_=miss>=3; ca+=A_; cb+=B_
    rows.append((('a' if A_ else '')+('b' if B_ else ''),i,A[i]['designation'],round(ra[i],5),round(de[i],5),d,len(v),round(m,3),round(u,3),round(m/u,1) if u==u else '',miss,*np.round(M[:,i],2),A[i]['cc_flags'],A[i]['ext_flg'],A[i]['var_flg']))
rows.sort(key=lambda r:(-len(r[0]),-abs(r[7])))
with open(H/'stars.csv','w',newline='') as o: q=csv.writer(o); q.writerow('kind,star,name,ra,dec,det,n,diff,err,sigma,missing,J,H,Ks,W1,W2,cc,ext,var'.split(',')); q.writerows(rows)
print('star-detector pairs with 5+ pictures',ntest,'kind a',ca,'kind b',cb); [print(*r) for r in rows[:30]]
E=[]; 
for d in ('D2','D3','D4','D6'):
    q=[e for e in ext if e[0]==d]; X=np.array([((e[2]-R)*np.cos(np.radians(D))*3600,(e[3]-D)*3600) for e in q]); t=cKDTree(X); seen=np.zeros(len(q),bool)
    for a in range(len(q)):
        if seen[a]: continue
        n=t.query_ball_point(X[a],6.2); mj={q[b][1] for b in n}; seen[n]=True
        if len(mj)>=3 and tr.query(X[n].mean(0))[0]>9: E.append((d,len(mj),round(np.mean([q[b][2] for b in n]),5),round(np.mean([q[b][3] for b in n]),5),round(float(np.median([q[b][4] for b in n])),1),round(tr.query(X[n].mean(0))[0],1)))
print('points of light in all pictures',len(ext),'; kind c',len(E)); [print(*e) for e in E[:20]]
with open(H/'extra.csv','w',newline='') as o: q=csv.writer(o); q.writerow('det,pictures,ra,dec,strength,nearest_allwise'.split(',')); q.writerows(E)

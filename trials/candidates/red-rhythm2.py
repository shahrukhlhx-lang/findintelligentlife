# do other stars of the same brightness in the kept pages of the Gaia file show the rhythm of R3 (2.2768 a day), or rhythms as strong? If yes, the satellite makes it. Pages are read from disk.
import runpy,pathlib,io,contextlib,struct,numpy as np
D=pathlib.Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()): E=runpy.run_path(str(D/'red-epoch.py'))
M,g,C,get,url,sid,a,z,thrift,levels,pa=[E[k] for k in('M','g','C','get','url','sid','a','z','thrift','levels','pa')]
def page(c):
    q=M[4][g][1][C.index(c)]; oi=thrift(get(url,f'pages/{c}_index.bin'))[0][1]; dt={5:'<f8',4:'<f4'}[q[3][1]]; st=[x[3] if 3 in x else 0 for x in oi]+[len(sid)]
    for i,x in enumerate(oi):
        if st[i]<=a<st[i+1]:
            b=get(url,f'pages/{c}_{x[1]}.bin'); d,e=thrift(b); m=st[i+1]-st[i]; u=pa.decompress(b[e:e+d[3]],decompressed_size=d[2],codec='zstd',asbytes=True); l=struct.unpack('<I',u[:4])[0]; ok=levels(u[4:4+l],m); v=np.full(m,np.nan,dtype=dt); v[ok]=np.frombuffer(u[4+l:],dt)[:ok.sum()]; return st[i],v
P={c:page(c) for c in('g_obs_time','g_flux','g_flux_error')}; lo=max(p[0] for p in P.values()); hi=min(p[0]+len(p[1]) for p in P.values()); T,F,S=[P[c][1][lo-P[c][0]:hi-P[c][0]].astype(float) for c in('g_obs_time','g_flux','g_flux_error')]; I=sid[lo:hi]
def gls(t,y,s,fr):
    w=1/s**2; W=w/w.sum(); X=np.exp(2j*np.pi*np.outer(fr,t-t.mean())); C_,S_=X.real,X.imag; Y=y-(W*y).sum(); c,s_=C_@W,S_@W; YC,YS=C_@(W*Y),S_@(W*Y); CC=(C_*C_)@W-c*c; SS=(S_*S_)@W-s_*s_; CS=(C_*S_)@W-c*s_; return (SS*YC**2+CC*YS**2-2*CS*YC*YS)/((W*Y*Y).sum()*(CC*SS-CS**2))
f0=1/.439215; fr=np.arange(.02,12,1/9600); R=[]
for i in np.unique(I):
    k=(I==i)&np.isfinite(T+F+S)&(S>0); 
    if k.sum()<60: continue
    m=np.median(F[k])
    if m<=0 or abs(2.5*np.log10(m/329.1))>.6: continue
    y=F[k]/m; s=np.hypot(S[k]/m,.01); p=gls(T[k],y,s,fr); R.append((i==6448574124256099328,gls(T[k],y,s,np.array([f0]))[0],p.max(),1/fr[p.argmax()],k.sum()))
R=np.array(R); u=R[:,0]==1; print('stars of G 18.7 to 19.9 in the pages:',(~u).sum(),'| R3: at its rhythm %.3f, highest %.3f'%tuple(R[u][0,1:3]),'| others at this rhythm: highest %.3f'%R[~u,1].max(),'| others: highest peak anywhere',np.sort(R[~u,2])[-5:].round(3),'as high as R3:',(R[~u,2]>=R[u][0,2]).sum())

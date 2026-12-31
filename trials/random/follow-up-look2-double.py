# added later: could the 29 velocities of star 3 of look 2 be those of two equal stars that are caught in turn? |v - middle| = K |sin|, at three light periods only; velocities shuffled 1,000 times
import runpy,pathlib,numpy as np; V=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-look2-velocity.py')),run_name='x'); T,v,e=V['T'],V['v'],np.hypot(V['e'],5); rng=np.random.default_rng(22)
ph=np.linspace(0,np.pi,24,endpoint=False); ga=np.arange(-45,6,3.)
def best(P,v,e): # P: list; returns smallest chi2
    a=2*np.pi*T[None,:]/np.asarray(P)[:,None]; S=abs(np.sin(a[:,None,:]+ph[None,:,None])); b=np.inf; w=e**-2
    for g in ga: d=abs(v-g); K=(S*d*w).sum(-1)/(S*S*w).sum(-1); c=((d-K[...,None]*S)**2*w).sum(-1); m=c.min(); b,k=(m,(g,K.ravel()[c.argmin()],P[np.unravel_index(c.argmin(),c.shape)[0]])) if m<b else (b,k)
    return b,k
print('constant',round((((v-np.average(v,weights=e**-2))/e)**2).sum(),1))
for P0 in (2.7097,5.4194,1.9985):
    P=np.linspace(P0*(1-.0006),P0*(1+.0006),13); b,k=best(P,v,e); s=[]
    for _ in range(1000): i=rng.permutation(len(v)); s.append(best(P,v[i],e[i])[0])
    print(P0,'chi2',round(b,1),'middle, half swing, period',np.round(k,3),'shuffles as good',sum(np.array(s)<=b),'of 1000, middle shuffle',round(np.median(s),1))

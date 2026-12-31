# B: checks (stars against WISE, quasar) and the summed spectrum of the thing of look 15
import runpy,pathlib,numpy as np,csv; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-net.py'))); H=N['H']; a=np.load(H/'spherex_light.npy'); L=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-spherex-light.py')),run_name='x'); W1={n:l for n,l in zip(['star%d'%i for i in range(6)],L['S'])}
emp=np.char.startswith(a['n'],'empty'); ed=[.7,1.1,1.64,2.4,3.8,4.4,5.1]
scl={}; zero={}
for k in range(1,7):
    m=emp&(a['k']==k); q=a['f'][m]/a['e'][m]; med=np.median(a['f'][m]); zero[k]=med; scl[k]=max(1,1.4826*np.median(abs(q-np.median(q)))); print('camera',k,'empty places: measurements',m.sum(),'middle',round(med,2),'microjansky, scatter in errors',round(scl[k],2),'; usual error',round(np.median(a['e'][m])*scl[k],1))
E_=a['e']*np.array([scl[k] for k in a['k']]); F_=a['f']
def bins(n,edges):
    m=a['n']==n; o=[]
    for lo,hi in zip(edges[:-1],edges[1:]):
        j=np.flatnonzero(m&(a['lam']>=lo)&(a['lam']<hi))
        for _ in range(3): # leave out single wild values
            if len(j)<4: break
            w=E_[j]**-2; c=(F_[j]*w).sum()/w.sum(); g=abs(F_[j]-c)<4*np.hypot(E_[j],.05*abs(c)); 
            if g.all(): break
            j=j[g]
        if len(j)==0: o.append((np.nan,)*4+(0,)); continue
        w=E_[j]**-2; c=(F_[j]*w).sum()/w.sum(); o.append(((a['lam'][j]*w).sum()/w.sum(),c,w.sum()**-.5,(((F_[j]-c)/E_[j])**2).sum()/max(1,len(j)-1),len(j)))
    return np.array(o)
if __name__=='__main__':
    print('check against WISE: 3.4 (3.0 to 3.8) and 4.6 micrometres (4.1 to 5.0)')
    for n,l in list(W1.items())+[('quasar',None),('ours',None)]:
        b=bins(n,[3.0,3.82,4.4,5.0])[[0,1,2]]; w=(l[2],l[3]) if l else {'quasar':(309.54e6*10**(-.4*15.670),171.787e6*10**(-.4*14.404)),'ours':(309.54e6*10**(-.4*15.638),171.787e6*10**(-.4*14.518))}[n]; print(' ',n,'WISE',np.round(w),'SPHEREx at',b[:,0].round(2),b[:,1].round(),'+-',b[:,2].round(1),'ratio to WISE drawn as a power law',(b[:,1]/(w[0]*(b[:,0]/3.353)**(np.log(w[1]/w[0])/np.log(4.603/3.353)))).round(3))
    ed=np.r_[np.arange(.74,1.1,.09),np.arange(1.12,2.5,.115),np.arange(2.5,3.8,.13),np.arange(3.82,5.05,.12)]
    for n in('quasar','ours'): print('\n',n); [print('  %.3f  %7.1f +- %5.1f  chi %.1f n %d'%tuple(r)) for r in bins(n,ed)]

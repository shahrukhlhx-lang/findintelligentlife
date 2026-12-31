# k_pair.py : idea "hidden close companion": then ZTF, whose picture is wider, sees both stars all the time, and Gaia sees both only when it scans along the pair. Test on the 57 lone stars of kind b: is the highest Gaia level as bright as ZTF says the whole is? Control: lone stars of kind a and 300 random used-like lone stars are not in table.csv, so shuffles of the same 57 are used.
import csv,pathlib,numpy as np; from scipy.stats import spearmanr
H=pathlib.Path(__file__).parent; L=dict(np.load(H/'lc.npz')); rng=np.random.default_rng(23); X=[];Y=[];N=[]
for r in csv.DictReader(open(H/'table.csv')):
    if r['kind']!='b*' or r['off_mag'] in('','nan'): continue
    k=L['sid']==int(r['id']); y,e=L['f'][k].astype(float),L['e'][k].astype(float); g=np.isfinite(y+e)&(e<5*np.nanmedian(e)); y=y[g]/np.median(y[g]); X.append(10**(-.4*float(r['off_mag']))); Y.append(np.percentile(y,95)); N.append((r['ra'],r['dec']))
X,Y=np.array(X),np.array(Y); c=spearmanr(X,Y)[0]; s=[spearmanr(rng.permutation(X),Y)[0] for _ in range(10000)]; print(len(X),'stars; rank correlation of "ZTF whole / Gaia middle" with "highest Gaia level"',round(c,2),'; shuffles as high',sum(np.array(s)>=c),'of 10000')
for n,x,y in zip(N,X,Y):
    if n in (('286.09977','-12.35416'),('286.08113','-12.27083'),('285.84102','-12.32153')): print(n,'ZTF whole',round(x,2),'Gaia high level',round(y,2))

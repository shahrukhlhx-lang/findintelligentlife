# Catalina 2005 to 2013 (public form, no account): ours and up to 6 comparison stars each, small circles; stops after two failures in a row
import runpy,pathlib,re,csv,io,sys,numpy as np
D=pathlib.Path(__file__).resolve().parent; N=runpy.run_path(str(D/'slow-net.py')); get,S=N['get'],N['S']; C=list(csv.DictReader(open(D/'slow-comparison.csv')))
line=lambda x,y:np.polyfit(x-np.mean(x),y,1)[0]
for s,go in (('B','345102100003767'),('A','654116200001114')):
    c=[(x['ra'],x['dec']) for x in C if x['of_g']==go][:6]; X=[]; bad=0
    for i,(a,d) in enumerate([(S[s]['ra'],S[s]['de'])]+c):
        b=get('http://nunuku.caltech.edu/cgi-bin/getcssconedb_release_imgN.cgi',f'crts/{s}{i}.html',{'RADec':f'{a} {d}','Rad':'0.1','IMG':'nun','DB':'photcat','.submit':'Submit','OUT':'csv','SHORT':'short'},post=True,timeout=40); l=re.findall(r'(https?://[^" >\']+\.csv)',(b or b'').decode('utf8','replace')); q=get(l[0],f'crts/{s}{i}.csv',timeout=30) if l else None
        if q is None: bad+=1; print(s,i,'nothing',flush=True); 
        else: bad=0; R=list(csv.DictReader(io.StringIO(q.decode()))); X.append((i,np.array([[float(r['MJD']),float(r['Mag'])] for r in R if r.get('Mag')])))
        if bad>1 or (i==0 and q is None): break
    Q=[]
    for i,v in X:
        n=np.floor(v[:,0]); u=np.unique(n); y=np.array([np.median(v[n==k,1]) for k in u]); z=np.floor((u-53491)/365.25).astype(int)+2005; Q.append({int(k):np.median(y[z==k]) for k in np.unique(z) if (z==k).sum()>=4}); print(s,i,len(v),'middle',np.median(v[:,1]).round(3),{k:round(float(x),3) for k,x in Q[-1].items()},flush=True)
    if len(Q)>3:
        Y=sorted(set.intersection(*[set(q) for q in Q])); M=np.array([[q[y] for y in Y] for q in Q[1:]]); M-=M.mean(1)[:,None]; d=np.array([Q[0][y] for y in Y])-np.median(M,0); print(s,'ours minus theirs',dict(zip(Y,(d-d.mean()).round(3))),'theirs spread',np.std(M-np.median(M,0),0).round(3))

# CRTS for the 20 nearest comparison stars (list pair-comparison.csv), small circles, a pause between questions
import runpy,pathlib,re,csv; D=pathlib.Path(__file__).parent; N=runpy.run_path(str(D/'pair-net.py')); get=N['get']; f=0
for i,c in enumerate(list(csv.DictReader(open(D/'pair-comparison.csv')))[:20]):
    b=get('http://nunuku.caltech.edu/cgi-bin/getcssconedb_release_imgN.cgi',f'crts/n{i:02d}.html',{'RADec':f"{c['ra']} {c['dec']}",'Rad':'0.1','IMG':'nun','DB':'photcat','.submit':'Submit','OUT':'csv','SHORT':'long'},post=True,timeout=120,tries=1)
    l=re.findall(r'(https?://[^" >\']+\.csv)',(b or b'').decode('utf8','replace')); d=get(l[0],f'crts/n{i:02d}.csv',timeout=60) if l else None; f+=d is None; print(i,l[:1],d and len(d),flush=True)
    if f>=2 and i<3: break

# Public list of the ATLAS o and Catalina Mt. Bigelow images: which were kept and which were rejected by the rules of pair-catch-test.py (at least 15 setting stars, their scatter under 0.08 mag, depth 17.8 or more), with link and checksum. No brightness of our star.
import importlib.util,sys,pathlib,json,re,csv,hashlib,numpy as np
sys.argv=['x']; D=pathlib.Path(__file__).resolve().parent; s=importlib.util.spec_from_file_location('t',D/'pair-catch-test.py'); t=importlib.util.module_from_spec(s); s.loader.exec_module(t)
L={r['source']+'__'+re.sub(r'[^A-Za-z0-9]','_',r['product_id'].split(':')[-1])+'.fits':r for r in json.load(open(t.R/'list-2027-01-02.json'))['data']}; n=[0,0]
with open(D/'pair-catch-images.csv','w') as f:
    w=csv.writer(f); w.writerow(['source','filter','mjd_start','product_id','used','sha256_of_cutout'])
    for src,fl in [(a,'o') for a in t.A4]+[('catalina_bigelow','')]:
        q=sorted({(r['file'],float(r['mjd'])) for r in t.RAW if r['source']==src and r['filter']==fl}); tt=t.table(src,fl,'m15')[0]; keep=set(tt.tolist())
        for a,m in q:
            k=m in keep; n[not k]+=1; r=L[a]; w.writerow([src,fl,r['mjd_start'],r['product_id'],int(k),hashlib.sha256((t.R/'fits'/a).read_bytes()).hexdigest()])
print('used',n[0],'rejected',n[1])

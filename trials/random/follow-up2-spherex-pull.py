# B: list of the SPHEREx pictures of look 15, then of each the first part of a 0.1-degree cut-out: picture, marks, errors (not the star shapes, which are 4 MB each)
import runpy,pathlib,csv,io,re,urllib.request,time,json,hashlib; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-net.py'))); H=N['H']; O=H/'spherex'; O.mkdir(exist_ok=True); R,D=41.26321,1.74944
b=N['get'](N['IRSA'],'spherex_list.csv',dict(QUERY=f"SELECT obs_id,energy_bandpassname,t_min,t_exptime,s_ra,s_dec,obs_collection,access_url,cloud_access FROM spherex.obscore WHERE CONTAINS(POINT('ICRS',{R},{D}),s_region)=1",FORMAT='csv'),timeout=300,bad=N['err'])
L=list(csv.DictReader(io.StringIO(b.decode()))); from collections import Counter; print(len(L),Counter((r['obs_collection'],r['energy_bandpassname']) for r in L)); print(L[0])
if __name__=='__main__':
    import sys; lim=int(sys.argv[1]) if len(sys.argv)>1 else 3; bands=sys.argv[2] if len(sys.argv)>2 else '123456'; seen=set(); fail=0; n=0; t0=time.time()
    for r in sorted(L,key=lambda r:(r['energy_bandpassname'],float(r['t_min']))):
        q=(r['obs_id'],r['energy_bandpassname']); f=O/f"{q[1][-2:]}_{q[0]}.part"
        if q in seen or q[1][-1] not in bands: continue
        seen.add(q)
        if f.exists(): continue
        if n>=lim or fail>=6 or time.time()-t0>2400: break
        u=N['N']['now']()
        try:
            c=r['cloud_access'] or ''; m=re.search(r'"key"\s*:\s*"([^"]+)"',c); k=m[1] if m else None
            if k: url='https://irsa.ipac.caltech.edu/ibe/data/spherex/'+k.split('/',0)[-1]
            x=urllib.request.urlopen(r['access_url'],timeout=60).read().decode(); url=re.search(r'https://irsa[^<]*level2_[^<]*\.fits',x)[0]+f'?center={R},{D}&size=0.1'
            z=urllib.request.urlopen(url,timeout=90); d=z.read(105000); z.close(); f.write_bytes(d); N['N']['log'](u,url,'',200,len(d),hashlib.sha256(d).hexdigest(),'spherex/'+f.name,'first part only'); n+=1
        except Exception as e: fail+=1; N['N']['log'](u,r['access_url'],'','none',0,'','',repr(e)[:150]); print(q,e,flush=True)
        time.sleep(.3)
    print('got',n,'failed',fail,'MB',sum(p.stat().st_size for p in O.glob('*'))/1e6,'seconds',time.time()-t0)

import csv,re,subprocess,os,random,urllib.request,time
R,D=289.0533,-44.7888; os.makedirs('s8/c',exist_ok=True)
L=[r for r in csv.DictReader(open('s8/obs.csv')) if r['obs_collection']=='spherex_dr1']; random.SystemRandom().shuffle(L)
full={'D1','D2','D3','D4','D5','D6'}; tot=0; t0=time.time()
for n,r in enumerate(L):
    b=r['energy_bandpassname'][-2:]; f=f"s8/c/{b}_{r['t_min']}.fits"
    if n>=170 or time.time()-t0>1500: break
    if os.path.exists(f): continue
    try:
        x=urllib.request.urlopen(r['access_url'],timeout=60).read().decode(); u=re.search(r'https://irsa[^<]*level2_[^<]*\.fits',x)[0]+f'?center={R},{D}&size=0.2'
        q=urllib.request.urlopen(u,timeout=90)
        if b not in full: d=q.read(); full.add(b); open(f's8/full_{b}.fits','wb').write(d); d=d[:170000]
        else: d=q.read(170000); q.close()
        open(f,'wb').write(d); tot+=len(d)
    except Exception as e: print(f,e,flush=True)
print('MB partial',tot/1e6,'full',full)

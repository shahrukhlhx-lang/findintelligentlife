# The one repair of pair-catch-plan.md for ATLAS: all pictures of each night, filter o, seasons 2017 to 2025. Same archive, same cut-outs. No brightness here.
import importlib.util,pathlib,csv,time,concurrent.futures as cf
s=importlib.util.spec_from_file_location('p',pathlib.Path(__file__).parent/'pair-catch-pull.py'); p=importlib.util.module_from_spec(s); s.loader.exec_module(p)
W=[r for r in p.L if r['source'].startswith('atlas') and r['filter']=='o' and 57966<=r['mjd_start']<61253]; W.sort(key=lambda r:(r['mjd_start']*7919)%1)
print('wanted in all',len(W),flush=True)
with cf.ThreadPoolExecutor(3) as ex, open(p.D/'pictures-more.csv','w') as f:
    w=csv.writer(f); w.writerow('file state source filter mjd maglimit url sha256'.split()); n=b=0
    for x in ex.map(p.one,W):
        w.writerow(x); n+=1; b+=x[1]!='ok'
        if n%200==0: f.flush(); print(time.strftime('%H:%M'),n,'failed',b,flush=True)
print('done',n,'failed',b)

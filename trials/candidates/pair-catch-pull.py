# Loads small cut-outs around the pair from NASA's open archive of asteroid surveys (Small Bodies Node, search tool CATCH): ATLAS and Catalina. Coordinates only. Can be started again. No brightness is measured here.
# One picture a night for each ATLAS telescope and filter (deepest by the archive's own limit); two a night for Catalina Mt. Bigelow (first and third), all of Mt. Lemmon.
import json,pathlib,hashlib,csv,time,collections,re,urllib.request,concurrent.futures as cf
D=pathlib.Path(__file__).parents[2]/'data/candidates/pair/catch'; L=json.load(open(D/'list-2027-01-02.json'))['data']; G=collections.defaultdict(list)
for r in L:
    if r['source'].startswith('atlas') and r['filter'] in('o','c') or r['source'] in('catalina_bigelow','catalina_lemmon'): G[r['source'],r['filter'],int(r['mjd_start']-(.3 if 'haleak' in r['source'] or 'mauna' in r['source'] or 'catalina' in r['source'] else -.3 if 'suther' in r['source'] else .0))].append(r)
W=[]
for (s,f,n),q in sorted(G.items(),key=str):
    q.sort(key=lambda r:r['mjd_start'])
    W+= [max(q,key=lambda r:(r['maglimit'] or 0))] if s.startswith('atlas') else q if s=='catalina_lemmon' else q[0:3:2]
(D/'fits').mkdir(exist_ok=True)
def one(r):
    u=r['cutout_url']; u=re.sub(r'size=[^&]*','size='+('0.16deg' if r['source'].startswith('atlas') else '10.00arcmin'),u); name=r['source']+'__'+re.sub(r'[^A-Za-z0-9]','_',r['product_id'].split(':')[-1])+'.fits'; p=D/'fits'/name
    if not p.exists():
        for k in range(4):
            try:
                x=urllib.request.urlopen(u,timeout=120).read()
                if x[:6]==b'SIMPLE': p.write_bytes(x); break
            except Exception as e: err=str(e)[:80]
            time.sleep(5*(k+1))
        else: return [name,'failed',r['source'],r['filter'],r['mjd_start'],r['maglimit'],u,'']
        time.sleep(.5)
    return [name,'ok',r['source'],r['filter'],r['mjd_start'],r['maglimit'],u,hashlib.sha256(p.read_bytes()).hexdigest()]
if __name__=='__main__':
    print('pictures wanted',len(W),collections.Counter((r['source'],r['filter']) for r in W),flush=True)
    with cf.ThreadPoolExecutor(2) as ex, open(D/'pictures.csv','w') as f:
        w=csv.writer(f); w.writerow('file state source filter mjd maglimit url sha256'.split()); n=b=0
        for x in ex.map(one,W):
            w.writerow(x); n+=1; b+=x[1]!='ok'
            if n%100==0: f.flush(); print(time.strftime('%H:%M'),n,'failed',b,flush=True)
    print('done',n,'failed',b)

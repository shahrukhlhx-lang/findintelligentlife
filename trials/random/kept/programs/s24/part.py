# part.py : reads only the first bytes of a SPHEREx cut-out (the pictures come first, the big point-spread tables last) and logs it
import urllib.request,datetime,time,re; from fetch import get,log,H
def part(url,out,nbytes,rel='SPHEREx DR1'):
    o=H/out; o.parent.mkdir(parents=True,exist_ok=True)
    if o.exists(): return o.read_bytes()
    for t in range(3):
        time.sleep(2); now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        try: r=urllib.request.urlopen(url,timeout=120); n=r.headers.get('Content-Length'); b=r.read(nbytes) if nbytes else r.read(); r.close(); log(now,url,'',r.status,len(b),rel,out,f'try {t+1}; first bytes only, whole file {n}'); o.write_bytes(b); return b
        except Exception as e: log(now,url,'','fail',0,rel,'',f'try {t+1} '+repr(e)[:150]); print(url[-90:],repr(e)[:150])
def link(row): # address of the picture from the archive's link page
    b=get(row['access_url'],'raw/links/'+row['obs_id']+row['energy_bandpassname'][-2:]+'.xml','SPHEREx DR1 link page'); m=re.search(r'https://irsa[^<]*level2_[^<]*\.fits',(b or b'').decode()); return m[0] if m else None

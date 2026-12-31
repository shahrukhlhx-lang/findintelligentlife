# fetch.py : one question to an archive, at most three tries, every try written into queries.csv beside this file.
# get(url, out, release, params=None, post=False, rng=None, timeout=90, maxmb=60) -> bytes or None. A kept answer (out exists) is used again, not asked again.
import csv,time,datetime,pathlib,urllib.request,urllib.parse,urllib.error,json
H=pathlib.Path(__file__).resolve().parent; Q=H/'queries.csv'
def log(*r):
    new=not Q.exists()
    with open(Q,'a',newline='') as f:
        w=csv.writer(f)
        if new: w.writerow('time_utc,address,query,code,bytes,release,file,note'.split(','))
        w.writerow(r)
def get(url,out,release,params=None,post=False,rng=None,timeout=90,maxmb=60,tries=3):
    o=H/out; o.parent.mkdir(parents=True,exist_ok=True)
    if o.exists(): return o.read_bytes()
    qs=urllib.parse.urlencode(params or {}); hd={'User-Agent':'python-urllib'}
    if rng: hd['Range']=f'bytes={rng[0]}-{rng[1]}'
    for t in range(tries):
        time.sleep(2); now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        note=f'try {t+1}'+(f' bytes {rng[0]}-{rng[1]}' if rng else '')
        try:
            rq=urllib.request.Request(url if post or not qs else url+('&' if '?' in url else '?')+qs,data=qs.encode() if post else None,headers=hd)
            r=urllib.request.urlopen(rq,timeout=timeout); n=int(r.headers.get('Content-Length') or 0)
            if n>maxmb*1e6: log(now,url,json.dumps(params),r.status,0,release,'',note+f' refused: {n} bytes'); print('too big',n); return None
            b=r.read(); log(now,url,json.dumps(params),r.status,len(b),release,out,note); o.write_bytes(b); return b
        except urllib.error.HTTPError as e:
            x=e.read(); log(now,url,json.dumps(params),e.code,len(x),release,'',note+' '+x[:150].decode('utf8','replace').replace('\n',' ')); print(url,e.code,x[:200])
            if e.code in (400,404): return None
        except Exception as e: log(now,url,json.dumps(params),'fail',0,release,'',note+' '+repr(e)[:150]); print(url,repr(e)[:200])
    return None

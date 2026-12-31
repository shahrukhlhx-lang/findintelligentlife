# net.py : asks an archive once, keeps the raw answer, writes each question (also failures) into queries.csv.
# get(url,name,...) returns bytes. If the kept file is there, it is read and no network is used. OFFLINE=1 forbids the network.
import os,sys,csv,time,urllib.request,urllib.parse,urllib.error,hashlib
H=os.path.dirname(os.path.abspath(__file__)); LOG=H+'/queries.csv'; LAST=[0]
def now(): return time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
def log(row):
    new=not os.path.exists(LOG)
    with open(LOG,'a',newline='') as f:
        w=csv.writer(f)
        if new: w.writerow('utc method address query answer_code bytes release kept_as note'.split())
        w.writerow(row)
def total(): return sum(os.path.getsize(os.path.join(d,f)) for d,_,F in os.walk(H+'/raw') for f in F) if os.path.isdir(H+'/raw') else 0
def get(url,name,release='not stated',data=None,params=None,tries=3,maxmb=60,timeout=120,headers=None,quiet=False,bad=None):
    """bad: function(bytes)->True if the answer is an error text in spite of code 200"""
    p=H+'/raw/'+name
    if os.path.exists(p): return open(p,'rb').read()
    if os.path.exists(p+'.failed'): 
        if not quiet: print('kept failure:',name)
        return None
    if os.environ.get('OFFLINE'): print('OFFLINE, not kept:',name); return None
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if params: url=url+('&' if '?' in url else '?')+urllib.parse.urlencode(params)
    body=urllib.parse.urlencode(data).encode() if isinstance(data,dict) else data
    base,_,q=url.partition('?')
    for t in range(1,tries+1):
        w=2.5-(time.time()-LAST[0]); 
        if w>0: time.sleep(w)
        u=now(); code='';b=b'';note=''
        try:
            r=urllib.request.urlopen(urllib.request.Request(url,data=body,headers=headers or {}),timeout=timeout); code=r.status
            n=r.headers.get('Content-Length')
            if n and int(n)>maxmb*1e6: note=f'too big: {n}'; r.close()
            else: b=r.read()
        except urllib.error.HTTPError as e: code=e.code; b=e.read(); note='HTTPError'
        except Exception as e: code='none'; note=type(e).__name__+' '+str(e)[:120]
        LAST[0]=time.time()
        ok=code in(200,206) and not note and not(bad and bad(b))
        if code in(200,206) and not note and not ok: note='error text inside the answer'
        k='raw/'+name if ok else 'raw/'+name+f'.try{t}' 
        open(H+'/'+k,'wb').write(b)
        log([u,'POST' if body else 'GET',base,(q+(' BODY '+body.decode('utf8','replace') if body else ''))[:3000],code,len(b),release,k,note])
        if ok: return b
        if note.startswith('too big'): break
        time.sleep(3)
    open(p+'.failed','w').write(f'{t} tries, last {u}: {code} {note}\n'); print('FAILED',name,code,note,b[:200])
    return None

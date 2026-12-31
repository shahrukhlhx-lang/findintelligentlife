# net.py : every question to an archive goes through get(); it writes one line per try into queries.csv beside this file. Raw answers are saved untouched.
import urllib.request,urllib.parse,urllib.error,csv,os,time,pathlib,datetime
HERE=pathlib.Path(__file__).resolve().parent; Q=HERE/'queries.csv'
def log(*a):
    new=not Q.exists()
    with open(Q,'a',newline='') as f:
        w=csv.writer(f)
        if new: w.writerow('time_utc,address,question,answer_code,bytes,seconds,release,saved_as,note'.split(','))
        w.writerow(a)
def get(url,params=None,out=None,release='not recorded',note='',tries=3,timeout=100,post=False,headers=None,maxmb=60):
    p=HERE/out if out else None
    if p and p.exists() and p.stat().st_size: return p.read_bytes()
    enc=urllib.parse.urlencode(params) if params else ''
    u=url if post or not enc else url+'?'+enc
    for t in range(tries):
        now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'); t0=time.time(); code='';b=b'';err=''
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,data=enc.encode() if post else None,headers=headers or {}),timeout=timeout); code=r.status
            n=r.headers.get('Content-Length')
            if n and int(n)>maxmb*1e6: err=f'refused, {n} bytes'; log(now,url,enc,code,0,0,release,'',err); print(err); return None
            b=r.read()
        except urllib.error.HTTPError as e: code=e.code; err=(e.read()[:200]).decode('utf8','replace').replace('\n',' ')
        except Exception as e: code='none'; err=repr(e)[:200]
        good=code in(200,206) and len(b)>0
        log(now,url,enc if params else (headers or {}).get('Range',''),code,len(b),round(time.time()-t0,1),release,out if good else '',(note+' '+err).strip())
        if good:
            if p: p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(b)
            return b
        print('try',t+1,url[:80],code,err[:150]); time.sleep(4)
    return None
def total():
    return sum(int(r['bytes']) for s in HERE.parent.glob('s1[6-9]/queries.csv') for r in csv.DictReader(open(s)))/1e6+sum(int(r['bytes']) for s in HERE.parent.glob('s20/queries.csv') for r in csv.DictReader(open(s)))/1e6

# Which other public cameras saw the fading pair after 2019? Only dates, filters and exposure times are asked, NO brightness, so that a rule can be fixed first.
import urllib.request,urllib.parse,json,collections
R,D=139.95098,-15.71917
def go(u,d=None,h={}):
    try: return urllib.request.urlopen(urllib.request.Request(u,d,h),timeout=50).read().decode('utf8','replace')
    except urllib.error.HTTPError as e: return f'HTTP {e.code} '+e.read().decode('utf8','replace')[:300]
    except Exception as e: return type(e).__name__
def tap(u,q): return go(u,urllib.parse.urlencode({'REQUEST':'doQuery','LANG':'ADQL','FORMAT':'csv','QUERY':q}).encode())
S='https://api.skymapper.nci.org.au/public/tap/sync'
print('SkyMapper tables',tap(S,"SELECT table_name FROM tap_schema.tables WHERE table_name LIKE 'dr4%'")[:500],flush=True)
print('SkyMapper',tap(S,f"SELECT i.date,i.filter,i.exp_time,p.flags FROM dr4.photometry p JOIN dr4.images i ON p.image_id=i.image_id JOIN dr4.master m ON p.object_id=m.object_id WHERE 1=CONTAINS(POINT('ICRS',m.raj2000,m.dej2000),CIRCLE('ICRS',{R},{D},0.0006)) ORDER BY i.date")[:3500],flush=True)
q={'outfields':['instrument','proc_type','prod_type','dateobs_center','ifilter','exposure','proposal'],'search':[['instrument','decam'],['proc_type','instcal'],['prod_type','image'],['ra_center',R-1.1,R+1.1],['dec_center',D-1.0,D+1.0]]}
a=go('https://astroarchive.noirlab.edu/api/adv_search/find/?limit=1000',json.dumps(q).encode(),{'Content-Type':'application/json'})
try:
    L=[r for r in json.loads(a) if 'dateobs_center' in r]; c=collections.Counter((r['dateobs_center'][:4],r['ifilter'][:1],round(float(r['exposure']))) for r in L); print('DECam pictures near',len(L)); [print(*k,n) for k,n in sorted(c.items())]
except Exception as e: print('DECam',type(e).__name__,a[:400])

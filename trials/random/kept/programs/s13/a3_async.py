# a3_async.py submit|fetch : the same circle, without the join to the light table (the joined job was ABORTED by the server)
import sys,re; sys.path.insert(0,'../s11'); from lib import *
import re as _r
B='https://gea.esac.esa.int/tap-server/tap/async'; Q=re.search(r'f"(SELECT.*?<19)"',open('a_get.py').read(),re.S)[1].replace('{R}','271.2712').replace('{D}','-7.8492'); Q=Q.replace(',p.phot_g_n_obs,p.phot_g_flux_median,p.phot_g_flux_mad,p.phot_g_abbe_value','').replace(' LEFT JOIN gaiadr4.all_source_photometry AS p ON s.source_id=p.source_id',''); L=W/'s13/queries.csv'
def log(u,q,c,n,f=''): csv.writer(L.open('a',newline='')).writerow((time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),u,q,c,n,'','Gaia DR4',f,'async'))
if sys.argv[1]=='submit':
    for t in range(3):
        try: r=urllib.request.urlopen(urllib.request.Request(B,data=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',PHASE='RUN',QUERY=Q)).encode(),headers=UA),timeout=100); log(B,Q,r.status,0); open('job3.txt','w').write(r.url); print(r.url); break
        except Exception as e: log(B,Q,str(e)[:80],0); print(e); time.sleep(15)
else:
    j=open('job3.txt').read(); 
    for t in range(int(sys.argv[2]) if len(sys.argv)>2 else 1):
        try: p=urllib.request.urlopen(j+'/phase',timeout=60).read().decode()
        except Exception as e: p=str(e)
        print(p)
        if p in('COMPLETED','ERROR','ABORTED'): break
        time.sleep(20)
    if p=='COMPLETED': f=get(13,j+'/results/result','gaia.csv',release='Gaia DR4',timeout=200); print(f and f.stat().st_size)
    elif p in('ERROR','ABORTED'): print(re.sub('<[^>]*>',' ',urllib.request.urlopen(j+'/error',timeout=60).read().decode())[:500])

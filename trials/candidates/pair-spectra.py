# Has anybody a spectrum of our stars? ESO archive (question in the form it asks for) and DESI DR1 (NOIRLab). Coordinates only. Each with a control place that must answer.
import urllib.request,urllib.parse,time
P=[('fading pair',139.95098,-15.71917),('third red star',296.84994,-56.43883),('fourth red star',296.63567,-56.41587),('control: near 3C 273',187.2779,2.0524)]
def q(u,s):
    try: return urllib.request.urlopen(urllib.request.Request(u,urllib.parse.urlencode({'REQUEST':'doQuery','LANG':'ADQL','FORMAT':'csv','QUERY':s}).encode()),timeout=90).read().decode()
    except urllib.error.HTTPError as e: return f'HTTP {e.code} '+e.read().decode()[:200]
    except Exception as e: return type(e).__name__
for n,r,d in P:
    a=q('https://archive.eso.org/tap_obs/sync',f"SELECT TOP 40 target_name,dataproduct_type,instrument_name,obs_collection,s_ra,s_dec FROM ivoa.ObsCore WHERE dataproduct_type='spectrum' AND INTERSECTS(s_region,CIRCLE('ICRS',{r},{d},0.0008))=1"); print('ESO reduced',n,len(a.splitlines())-1,a[:400],flush=True); time.sleep(3)
    a=q('https://archive.eso.org/tap_obs/sync',f"SELECT TOP 40 object,instrument,dp_cat,dp_tech,exp_start FROM dbo.raw WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r},{d},0.003))=1 AND dp_cat='SCIENCE'"); print('ESO raw',n,len(a.splitlines())-1,a[:400],flush=True); time.sleep(3)
    a=q('https://datalab.noirlab.edu/tap/sync',f"SELECT TOP 20 targetid,mean_fiber_ra,mean_fiber_dec,z,spectype FROM desi_dr1.zpix WHERE mean_fiber_ra BETWEEN {r-.02} AND {r+.02} AND mean_fiber_dec BETWEEN {d-.02} AND {d+.02}"); print('DESI',n,len(a.splitlines())-1,a[:500],flush=True); time.sleep(2)

# directions of Gaia's passes near the three places (table commanded_scan_law; needs a waiting job without account)
import runpy,pathlib,urllib.request,urllib.parse,time,hashlib; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); R=N['R']
P={'blue':(265.32,-48.12,.75),'look2':(43.6029,36.8483,.6),'look9':(59.58384,36.83328,.6)}
def box(r,d,s):
    import math; c=s/math.cos(math.radians(d)); return ' OR '.join(f"(ra_fov{f} BETWEEN {r-c:.4f} AND {r+c:.4f} AND dec_fov{f} BETWEEN {d-s:.4f} AND {d+s:.4f})" for f in '12')
q='SELECT bjd_fov1,bjd_fov2,ra_fov1,dec_fov1,scan_angle_fov1,ra_fov2,dec_fov2,scan_angle_fov2 FROM gaiadr4.commanded_scan_law WHERE '+' OR '.join(box(*p) for p in P.values())
o=R/'scan_all.csv'
if not o.exists():
    U='https://gea.esac.esa.int/tap-server/tap/async'; u=N['now']()
    r=urllib.request.urlopen(urllib.request.Request(U,data=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',PHASE='RUN',QUERY=q)).encode(),headers={'User-Agent':'python-urllib'}),timeout=90); J=r.geturl(); print(J)
    for _ in range(50):
        time.sleep(10); s=urllib.request.urlopen(J+'/phase',timeout=60).read().decode()
        if s in('COMPLETED','ERROR','ABORTED'): break
    print(s,N['now']())
    if s=='COMPLETED': b=urllib.request.urlopen(J+'/results/result',timeout=120).read(); o.write_bytes(b); N['log'](u,U,q,200,len(b),hashlib.sha256(b).hexdigest(),'raw/scan_all.csv','async job'); print(len(b),b[:300])
    else: N['log'](u,U,q,s,0,'','','async job '+urllib.request.urlopen(J+'/error',timeout=60).read().decode()[:200])

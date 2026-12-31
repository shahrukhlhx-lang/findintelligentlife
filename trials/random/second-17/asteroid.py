# Look 17: every star-shaped passing point against SkyBoT (IMCCE), seen from Palomar (I41)
import urllib.request,urllib.parse,sys,time
for n,ra,de,jd in (('point of 2019-04-25',129.66273,34.66742,2458598.65252),):
    for r in (60,600):
        u='https://ssp.imcce.fr/webservices/skybot/api/conesearch.php?'+urllib.parse.urlencode({'-ep':jd,'-ra':ra,'-dec':de,'-rs':r,'-mime':'text','-output':'all','-loc':'I41','-filter':0})
        try: t=urllib.request.urlopen(u,timeout=90).read().decode()
        except Exception as x: t=str(x)
        print(n,'radius',r); print(t[:3000]); open(f'data/random/s17-second/skybot_{r}.txt','w').write(u+'\n'+t); time.sleep(3)

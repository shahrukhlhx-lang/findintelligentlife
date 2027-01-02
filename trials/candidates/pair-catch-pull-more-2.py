# The one repair of pair-catch-plan.md for Catalina Mt. Bigelow: all pictures of each night, seasons 2019 to 2024. No brightness here.
import importlib.util,pathlib,csv,time,random,concurrent.futures as cf
s=importlib.util.spec_from_file_location('p',pathlib.Path(__file__).parent/'pair-catch-pull.py'); p=importlib.util.module_from_spec(s); s.loader.exec_module(p)
W=[r for r in p.L if r['source']=='catalina_bigelow' and r['mjd_start']<60888]; random.Random(1).shuffle(W); print('wanted in all',len(W),flush=True)
with cf.ThreadPoolExecutor(3) as ex:
    n=b=0
    for x in ex.map(p.one,W):
        n+=1; b+=x[1]!='ok'
        if n%50==0: print(time.strftime('%H:%M'),n,'failed',b,flush=True)
print('done',n,'failed',b)

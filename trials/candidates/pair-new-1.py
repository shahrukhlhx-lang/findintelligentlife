# Was the fading reported before? More places, by position. Coordinates only. 31 December 2026
import urllib.request,urllib.parse,json,re
R,D=139.95098,-15.71917
def go(u,d=None,h={},t=50):
    try: return urllib.request.urlopen(urllib.request.Request(u,d,{'User-Agent':'Mozilla/5.0',**h}),timeout=t).read().decode('utf8','replace')
    except urllib.error.HTTPError as e: return f'HTTP {e.code} '+e.read().decode('utf8','replace')[:150]
    except Exception as e: return 'NO ANSWER '+type(e).__name__
a=go(f'https://api.alerce.online/ztf/v1/objects?ra={R}&dec={D}&radius=3&page_size=5'); print('ALeRCE',a[:900],flush=True)
a=go('https://api.fink-portal.org/api/v1/conesearch',json.dumps({'ra':R,'dec':D,'radius':3}).encode(),{'Content-Type':'application/json'}); print('Fink',len(a),a[:700],flush=True)
for h in('https://vizier.cds.unistra.fr/viz-bin/asu-tsv','https://vizier.iucaa.in/viz-bin/asu-tsv','https://vizier.nao.ac.jp/viz-bin/asu-tsv'):
    a=go(h+'?'+urllib.parse.urlencode({'-c':f'{R}{D}','-c.rs':4,'-out.meta':'h','-out.max':3,'-source':''}),t=70); n=sorted(set(re.findall(r'#Name: (\S+)|#RESOURCE=\S*|#Table\s+(\S+?):',a))); T=sorted(set(re.findall(r'#Table\s+(\S+?):|#Name:\s+(\S+)',a))); print(h[8:30],len(a),a[:120].replace('\n',' ') if len(a)<500 else '',len(T),[x[0] or x[1] for x in T][:90],flush=True)
a=go('https://simbad.cds.unistra.fr/simbad/sim-tap/sync?'+urllib.parse.urlencode({'request':'doQuery','lang':'adql','format':'tsv','query':f"SELECT b.main_id,b.otype,i.ids,b.nbref FROM basic b JOIN ids i ON i.oidref=b.oid WHERE CONTAINS(POINT('ICRS',b.ra,b.dec),CIRCLE('ICRS',{R},{D},0.0015))=1"})); print('SIMBAD Strasbourg',a[:700],flush=True)

# Loads only the one chip with our star from each DECam picture of pair-decam-pictures.csv, and its mask. NOIRLab archive, public. Looks at places only, not at brightness.
import csv,json,urllib.request,pathlib,hashlib,time
D=pathlib.Path(__file__).parent; O=D.parents[1]/'data/candidates/pair/decam'; O.mkdir(parents=True,exist_ok=True); B='https://astroarchive.noirlab.edu/api/'; RA,DE=139.95098,-15.71917
M=json.load(open(D/'pair-decam-masks.json'))
def get(u):
    for n in range(3):
        try: return urllib.request.urlopen(u,timeout=150).read()
        except urllib.error.HTTPError as e: print('HTTP',e.code,u[-60:],flush=True); time.sleep(10)
        except OSError as e: print(type(e).__name__,flush=True); time.sleep(10)
tot=0
for r in csv.DictReader(open(D/'pair-decam-pictures.csv')):
    ph=float(r['orbit']); d=lambda c:abs((ph-c+.5)%1-.5)
    PH1,PH2=.1413-.016,.6226+.0045; n=r['filter']+' '+r['date']
    if r['filter']=='VR': print(n,'left out: VR'); continue
    if d(PH1)<.075 or d(PH2)<.050: print(n,'left out: eclipse mask',ph); continue
    if (O/(r['md5']+'.fits')).exists(): continue
    h=get(B+f"header/{r['md5']}/?format=json")
    if not h: print(n,'no header'); continue
    k=[i for i,x in enumerate(json.loads(h)) if x.get('COR1RA1') and min(x[f'COR{j}RA1'] for j in(1,2,3,4))<RA<max(x[f'COR{j}RA1'] for j in(1,2,3,4)) and min(x[f'COR{j}DEC1'] for j in(1,2,3,4))<DE<max(x[f'COR{j}DEC1'] for j in(1,2,3,4))]
    if not k: print(n,'left out: our star lies on no chip',flush=True); continue
    for m,e in ((r['md5'],'.fits'),(M.get(r['md5']),'.mask.fits')):
        if not m: print(n,'no mask file'); continue
        x=get(B+f'retrieve/{m}/?hdus=0,{k[0]}')
        if not x: print(n,'not loaded',e); continue
        (O/(r['md5']+e)).write_bytes(x); tot+=len(x); csv.writer(open(O/'queries.csv','a')).writerow([time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),m,k[0],len(x),hashlib.sha256(x).hexdigest()])
    print(n,'chip',k,round(tot/1e6),'MB',flush=True)
    if tot>250e6: print('limit 250 MB'); break

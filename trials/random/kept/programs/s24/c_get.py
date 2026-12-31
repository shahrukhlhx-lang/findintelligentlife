# c_get.py : AllWISE list, 48 drawn cut-outs (first 486 kB = picture and flags), and the wavelength table of one file per detector (last 9 kB of the original file)
import csv,io,random; from part import *; from astropy.io import fits
R,D=141.9927,-28.0370
b=get('https://irsa.ipac.caltech.edu/TAP/sync','raw/allwise.csv','AllWISE',dict(FORMAT='csv',QUERY=f"SELECT designation,ra,dec,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w3mpro,w3snr,cc_flags,ext_flg,var_flg,pmra,pmdec,j_m_2mass,h_m_2mass,k_m_2mass FROM allwise_p3as_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{R},{D},0.24))=1"),timeout=250); print('AllWISE',(b or b'').count(b'\n')-1,flush=True)
L=sorted((x for x in csv.DictReader(open(H/'raw/obs.csv')) if x['obs_collection']=='spherex_dr1'),key=lambda x:(x['energy_bandpassname'],float(x['t_min']))); rng=random.Random(24); tot=0; out=[]
for d in ('D2','D3','D4','D6'):
    q=[x for x in L if x['energy_bandpassname'].endswith(d)]; q=sorted(rng.sample(q,12),key=lambda x:float(x['t_min']))
    for n,x in enumerate(q):
        u=link(x)
        if not u: out.append((d,x['obs_id'],x['t_min'],'no link','')); continue
        c=part(u+f'?center={R},{D}&size=0.4',f'raw/cut/{d}_{x["t_min"]}.fits',487000); tot+=len(c or b''); out.append((d,x['obs_id'],x['t_min'],u,f'raw/cut/{d}_{x["t_min"]}.fits' if c else ''))
    print(d,'MB so far',tot/1e6,flush=True)
with open(H/'cuts.csv','w',newline='') as o: w=csv.writer(o); w.writerow(('det','obs_id','mjd','url','file')); w.writerows(out)

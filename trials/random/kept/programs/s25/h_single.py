# h_single.py : the single exposures in g and r at the two marks (picture and the camera's own fault map), drawn side by side, and known minor planets there at those times (JPL)
import re,io,json,numpy as np; from fetch import get,H; from PIL import Image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(4,5,figsize=(22,18)); 
for k,n in enumerate(('blue','green')):
    s=(H/f'raw/exp_{n}.html').read_text(); E=re.findall(r'decam ([griz]) (\d+) (\w+)\s*(?:<[^>]*>)*, ([\d.]+) sec.*?observed ([\d-]+) @ ([\d:]+)',s,re.S); L=re.findall(r'src="(https://\w\.legacysurvey[^"]+)"',s); J=re.findall(r'href="(https://ssd-api[^"]+)"',s); i=0
    for (b,x,c,t,day,hr) in E:
        if b not in 'gr': continue
        for q,kd in enumerate(('image','dq')):
            u=[v for v in L if f'/{x}/{c}/' in v and v.endswith('kind='+kd)]; a=ax[2*k+q,i]
            if u: 
                u=re.sub(r'size=\d+','size=80',u[0]); d=get(u,f'raw/single/{n}_{b}_{x}_{kd}.jpg','Legacy Survey DR10 single exposure')
                if d: im=np.asarray(Image.open(io.BytesIO(d)).convert('L')); a.imshow(im,cmap='gray'); a.set_title(f'{n} {b} {x} {day} {hr} {t}s {kd}',fontsize=9); a.set_xlabel('pixel (0.26 arcsec, camera direction)')
        j=[v for v in J if f'obs-time={day}T{hr}' in v]
        if j: 
            o=get(re.sub(r'hwidth=[\d.]+','hwidth=0.02',j[0]),f'raw/jpl_{n}_{b}_{x}.json','JPL small-body identification today'); o=json.loads(o) if o else None; print(n,b,x,day,hr,'JPL within 72":','NOT CHECKED' if o is None else (o.get('n_second_pass'),o.get('fields_second'),o.get('data_second_pass'),o.get('message'),o.get('warning')))
        i+=1
plt.tight_layout(); plt.savefig(H/'pic_single.png',dpi=45)

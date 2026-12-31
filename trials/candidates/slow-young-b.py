# the same for B; G and colour from the middle of its Gaia DR4 light (zero points G 25.6874, BP 25.3385, RP 24.7479, those of DR3), parallax 8.8984 from the ASAS-SN list (Gaia DR2)
import runpy,pathlib,re,numpy as np
D=pathlib.Path(__file__).resolve().parent; R=D.parents[1]/'data'; G=-12.4180+25.6874; c=1.2555+25.3385-24.7479; M=G+5*np.log10(8.8984/100); print('B: G',round(G,3),'colour',round(c,3),'M_G',round(M,2))
t=(R/'random/follow-up2/raw/mamajek.txt').read_bytes().decode('latin1').splitlines(); h=next(l for l in t if l.startswith('#SpT')).split(); P=[]
for l in t:
    w=l.split()
    if len(w)==len(h) and l[0]!='#':
        try: P.append((float(w[h.index('Bp-Rp')]),float(w[h.index('M_G')]),float(w[h.index('Teff')])))
        except ValueError: pass
P=np.array(sorted(P)); print('single star of the table: M_G',np.interp(c,P[:,0],P[:,1]).round(2),'temperature',np.interp(c,P[:,0],P[:,2]).round(0))
age=None; T={}
for l in (R/'candidates/slow/raw/bhac15.txt').read_text('latin1').splitlines():
    m=re.search(r't \(Gyr\)\s*=\s*([\d.]+)',l); w=l.split()
    if m: age=float(m[1]); T[age]=[]
    elif age and w and re.match(r'^[\d.]+$',w[0]) and len(w)>20: T[age].append([float(x) for x in w])
print({round(a*1000):round(float(np.interp(c,(r:=np.array(v)[np.array(v)[:,0]>.15])[:,23][::-1]-r[:,24][::-1],r[:,22][::-1])),2) for a,v in T.items() if a>.004 and a<1.1})

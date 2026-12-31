# e_colour.py : (1) all 28 cases of kind a with their next Gaia neighbour; (2) single-colour specks: places in the field picture where only one of the three colours shows light (a thing that moved or flashed between the exposures); no download
import csv,pathlib,numpy as np; from scipy.ndimage import gaussian_filter,median_filter,label,center_of_mass,find_objects
from PIL import Image; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=pathlib.Path(__file__).resolve().parent; R,D=161.0882,-30.9389; P=np.asarray(Image.open(H/'raw/field.jpg')).astype(float); n=P.shape[0]; h=(n-1)/2
A=[(float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag'] or 99)) for r in csv.DictReader(open(H/'raw/gaia3.csv'))]; near=lambda x,y:sorted((round(np.hypot((a-x)*np.cos(np.radians(y)),b-y)*3600,1),round(g,1)) for a,b,g in A if abs(b-y)<.006 and abs(a-x)<.007)
print('kind a:'); [print(' ',r['ra'],r['dec'],'G',r['G'],'match',r['match_arcsec'],'others within 20":',near(float(r['ra']),float(r['dec']))[1:4]) for r in csv.DictReader(open(H/'table.csv')) if r['kind']=='a']
B=P-np.stack([median_filter(P[::2,::2,c],21).repeat(2,0).repeat(2,1) for c in range(3)],2); S=np.stack([gaussian_filter(B[:,:,c],1.2) for c in range(3)],2); sd=[1.4826*np.median(abs(S[:,:,c]-np.median(S[:,:,c]))) for c in range(3)]; out=[]
yy,xx=np.mgrid[:n,:n]; circ=np.hypot(xx-h,yy-h)<720
for c,nm in enumerate(('z (red)','r (green)','g (blue)')):
    o=[q for q in range(3) if q!=c]; M=(S[:,:,c]>9*sd[c])&np.all([S[:,:,q]<.25*S[:,:,c] for q in o],0)&circ; L,k=label(M); 
    for i,s in enumerate(find_objects(L)):
        m=L[s]==i+1
        if m.sum()<6: continue
        v,u=np.nonzero(m); v=v+s[0].start; u=u+s[1].start; x,y=h-u.mean(),h-v.mean(); de=D+y/3600; ra=R+x/3600/np.cos(np.radians(de)); q=np.cov(np.vstack([u,v])) if len(u)>2 else np.eye(2); w=np.sqrt(np.linalg.eigvalsh(q)); out.append((nm,round(ra,5),round(de,5),int(m.sum()),round(4*w[1],1),round(w[1]/max(w[0],.3),1),round(float(S[:,:,c][L==i+1].max()/sd[c])),near(ra,de)[:1]))
out.sort(key=lambda r:-r[6]); print('single-colour specks',len(out)); bright=[(a,b) for a,b,g in A if g<13]; far=[r for r in out if min(np.hypot((a-r[1])*np.cos(np.radians(D)),b-r[2])*3600 for a,b in bright)>60]; print('of these more than 60" from stars brighter than G 13:',len(far)); [print(' ',*r) for r in far[:30]]
with open(H/'specks.csv','w',newline='') as f: w=csv.writer(f); w.writerow('colour,ra,dec,pixels,length_arcsec,long_to_wide,strength,next_gaia'.split(',')); w.writerows(far)
L=far[:18]; fig,ax=plt.subplots(3,6,figsize=(24,12.5))
for a,r in zip(ax.ravel(),L):
    y=int(round(h-(r[2]-D)*3600)); x=int(round(h-(r[1]-R)*3600*np.cos(np.radians(r[2])))); a.imshow(P[max(y-20,0):y+21,max(x-20,0):x+21].astype('uint8'),extent=[20,-20,-20,20]); a.set_title(f'{r[0]} {r[1]} {r[2]}'); a.set_xlabel('arcsec, east left')
plt.tight_layout(); plt.savefig(H/'pic_specks.png',dpi=45)

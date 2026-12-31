# f_patch.py : size and place of the completely empty rectangles (value exactly 0) in g and r; picture of each
import io,csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits
from scipy.ndimage import label
RA,DE=313.9784,-37.3468; cd=np.cos(np.radians(DE)); O=[]
for k in range(9):
    D=fits.open(f'raw/piece{k+1}.fits')[0].data; i,j=k%3-1,1-k//3
    for n,b in enumerate('gr'):
        lb,c=label(D[n]==0)
        for u in range(1,c+1):
            yy,xx=np.where(lb==u)
            if len(yy)<800: continue
            e=(xx.min()==0 or yy.min()==0 or xx.max()==799 or yy.max()==799); x=-i*480.2+(399.5-xx.mean())*.6; y=j*480.2+(yy.mean()-399.5)*.6; O.append((k+1,b,round(RA+x/cd/3600,5),round(DE+y/3600,5),round((np.ptp(xx)+1)*.6,1),round((np.ptp(yy)+1)*.6,1),round(len(yy)/((np.ptp(xx)+1)*(np.ptp(yy)+1)),2),bool(e),slice(max(0,yy.min()-30),yy.max()+31),slice(max(0,xx.min()-30),xx.max()+31)))
W=csv.writer(open('empty.csv','w')); W.writerow('piece band ra dec width_arcsec height_arcsec filled touches_edge_of_piece'.split()); [W.writerow(o[:8]) for o in O]; [print(*o[:8]) for o in O]
fig,A=plt.subplots(1,max(len(O),2),figsize=(3.2*max(len(O),2),4.6))
for a,o in zip(A,O):
    q=fits.open(f'raw/piece{o[0]}.fits')[0].data['gr'.index(o[1])][o[8],o[9]]; a.imshow(q,origin='lower',cmap='gray',vmin=-.05,vmax=.1,extent=[q.shape[1]*.3,-q.shape[1]*.3,-q.shape[0]*.3,q.shape[0]*.3]); a.set_title(f'{o[1]} {o[2]} {o[3]}\n{o[4]} x {o[5]} arcsec',fontsize=7); a.tick_params(labelsize=6)
fig.suptitle('Shot 29: rectangles without any data, offsets in arcsec'); fig.tight_layout(); fig.savefig('empty.png',dpi=70)

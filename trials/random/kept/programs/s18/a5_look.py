# a5_look.py : groups the RACS sources of four lists into places (12 arcsec), compares place and brightness between lists, measures each place in the mean of four VLASS passes; two picture sheets (places, 30 random); one sheet of the whole field
import json,csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from a4_points import IM,EP,off,RA,DE,ref
from astropy.io import fits; from astropy.wcs import WCS
P=json.load(open('points.json')); R=P['racs']; cd=np.cos(np.radians(DE)); im0,N0,w0,h0=IM['2.1']; ST=np.nanmean([IM[e][0] for e in EP],axis=0); sg=1.4826*np.nanmedian(abs(ST-np.nanmedian(ST))); print('mean of four passes: noise %.3f mJy/beam (pixels agree to one: %s)'%(sg,[tuple(np.round(IM[e][2].all_world2pix(RA,DE,0),1)) for e in EP]))
LB=['RACS low1 0.89 GHz','RACS low2 0.94 GHz','RACS mid 1.37 GHz','RACS high 1.66 GHz']; G=[]
for q in sorted(R,key=lambda q:-q['peak']):
    for g in G:
        if np.hypot((q['ra']-g[0]['ra'])*cd,q['dec']-g[0]['dec'])*3600<12: g.append(q); break
    else: G.append([q])
# common shift of each list against RACS mid
U={}
for l in LB:
    a=[]
    for g in G:
        x=[q for q in g if q['lab']==l]; y=[q for q in g if q['lab']==LB[2]]
        if x and y: a.append(((x[0]['ra']-y[0]['ra'])*cd*3600,(x[0]['dec']-y[0]['dec'])*3600))
    U[l]=np.median(a,axis=0); print(l,'common shift against mid %.2f %.2f arcsec from'%tuple(U[l]),len(a),'places')
pl=[]
for n,g in enumerate(G):
    r,d=g[0]['ra'],g[0]['dec']; x,y=map(int,np.round(w0.all_world2pix(r,d,0))); inn=8<=x<ST.shape[1]-8 and 8<=y<ST.shape[0]-8; b=ST[y-6:y+7,x-6:x+7] if inn else None
    print('\nPLACE %d %.5f %.5f from centre %.0f arcsec'%(n,r,d,np.hypot(*off(r,d))),'VLASS mean: highest within 6 arcsec %.2f mJy (%.1f noise)'%(b.max(),b.max()/sg) if inn else 'outside the VLASS cut-out')
    y0=[q for q in g if q['lab']==LB[2]]
    for l in LB:
        x=[q for q in g if q['lab']==l]
        if not x: print('   %s: not in the list'%l); continue
        q=x[0]; e=lambda s:float(s) ; t=''
        if y0 and l!=LB[2]: dx=(q['ra']-y0[0]['ra'])*cd*3600-U[l][0]; dy=(q['dec']-y0[0]['dec'])*3600-U[l][1]; f=3600 if e(q['era'])<.05 and l==LB[0] else 1; t='shift against mid %+.1f %+.1f'%(dx,dy)
        print('   %s peak %.2f total %.2f noise %.2f, given place error %s %s; %s'%(l,q['peak'],q['tot'],float(q['noise']),q['era'][:6],q['edec'][:6],t))
    pl.append((r,d,'place %d'%n))
def sheet(L,out,wd=40):
    n=-(-len(L)//2); f,a=plt.subplots(n,10,figsize=(26,2.7*n),squeeze=False); [x.axis('off') for x in a.flat]; a=a.reshape(-1,5)
    for (r,d,t),A in zip(L,a):
        for ax,e in zip(A,EP+['mean']):
            im,N,w=(IM[e][0],IM[e][1],IM[e][2]) if e!='mean' else (ST,None,w0); x,y=map(int,np.round(w.all_world2pix(r,d,0))); 
            if not(wd<=x<im.shape[1]-wd and wd<=y<im.shape[0]-wd): ax.set_title(t+' edge',fontsize=6); continue
            s=.14 if e!='mean' else sg; ax.axis('on'); ax.imshow(im[y-wd:y+wd+1,x-wd:x+wd+1],origin='lower',cmap='gray_r',vmin=-2*s,vmax=8*s,extent=[wd,-wd,-wd,wd]); ax.plot(0,0,'ro',mfc='none',ms=16,mew=.6); ax.set_title(f'{t} {r:.4f} {d:.4f} pass {e}',fontsize=6); ax.tick_params(labelsize=5); ax.set_xlabel('arcsec (east left)',fontsize=5)
    plt.tight_layout(); plt.savefig(out,dpi=50)
sheet(pl,'a5_places.png'); sheet([(r,d,'random') for r,d in P['random']]+[(s['ra'],s['dec'],'point %d'%i) for i,s in enumerate(P['points'])],'a5_random.png')
f,a=plt.subplots(1,1,figsize=(13,13)); from scipy.ndimage import gaussian_filter; z=gaussian_filter(np.nan_to_num(ST),2.5); s=1.4826*np.median(abs(z)); a.imshow(z,origin='lower',cmap='gray_r',vmin=-2*s,vmax=9*s); 
for r,d,t in pl: x,y=w0.all_world2pix(r,d,0); a.plot(x,y,'ro',mfc='none',ms=12); a.text(x+10,y+10,t[6:],color='r')
a.set_title('VLASS mean of four passes, smoothed 2.5 pixels; red = RACS places; 1 pixel = 1 arcsec, north up, east left'); a.set_xlabel('pixel'); a.set_ylabel('pixel'); plt.tight_layout(); plt.savefig('a5_field.png',dpi=60)

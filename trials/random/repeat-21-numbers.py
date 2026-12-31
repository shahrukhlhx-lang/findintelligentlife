# repeat-21-numbers.py : run inside the work folder of repeat-21.sh; numbers of shot 21 that no kept program prints, and tests by the testing agent (made afterwards, not part of the look)
import csv,json,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.table import Table
from astropy.io import fits
R,D=131.0582,-70.4024; f=np.cos(np.radians(D))*3600; e=np.load('field.npz'); x=(e['RA']-R)*f; y=(e['DEC']-D)*3600; E=e['PI']/1000; T=e['TIME']; ok=(E>=.2)&(E<=5)
B=list(csv.DictReader(open('blobs.csv'))); bx=np.array([float(b['x']) for b in B]); by=np.array([float(b['y']) for b in B]); cx,cy=251,-277
print('photons in the margin 720-830 arcsec',(np.hypot(x,y)[ok]>720).sum(),'inside 720',(np.hypot(x,y)[ok]<=720).sum())
print('flags in the field',np.unique(e['FLAG'],return_counts=True),'telescopes',np.unique(e['TM_NR'],return_counts=True))
print('VSX in 200 arcsec:'); [print('  ',o['Name'],o['VariabilityType'],o.get('SpectralType'),'%.0f arcsec from the middle'%np.hypot((float(o['RA2000'])-131.2662)*f,(float(o['Declination2000'])+70.4793)*3600)) for o in json.load(open('raw/l_glow_vsx.json'))['VSXObjects']['VSXObject']]
N=list(csv.DictReader(open('raw/ned12.csv'))); s=lambda r:np.hypot((float(r['ra'])-131.2662)*f,(float(r['dec'])+70.4793)*3600)
print('NED',len(N),'inside 200 arcsec',sum(s(r)<200 for r in N),'of these with type',[r for r in N if s(r)<200 and r['prefphytype'].strip()],'with z',[r for r in N if s(r)<200 and r['z'].strip()])
print('NED with type or z:',[(r['prefname'],r['prefphytype'],r['z'],round(s(r)/60,1)) for r in N if r['prefphytype'].strip() or r['z'].strip()])
C=Table.read('raw/erass1main.vot',format='votable'); X=(np.array(C['ra'])-R)*f; Y=(np.array(C['dec'])-D)*3600; d=np.hypot(X-cx,Y-cy)
print('catalogue sources: all',len(C),'within 200 of the glow',(d<200).sum(),'200-400',(d[(d>=200)]<400).sum(),'with width above zero',(np.array(C['extent_likelihood'])>0).sum())
print('blob minus catalogue (east, north, arcsec), and error of the blob:'); O=[]
for i,b in enumerate(B):
    j=np.hypot(X-bx[i],Y-by[i]).argmin(); 
    if np.hypot(X-bx[i],Y-by[i])[j]<30: O.append((bx[i]-X[j],by[i]-Y[j])); print('  ',i+1,np.round(O[-1],1),b['poserr'])
O=np.array(O); print('   mean',O.mean(0).round(1),'+-',(O.std(0,ddof=1)/np.sqrt(len(O))).round(1))
# exposure: could the glow be only more exposure? plane through the catalogue's exposure
ex=np.array(C['b1_exposure'],float); A=np.c_[np.ones(len(X)),X,Y]; q=np.linalg.lstsq(A,ex,rcond=None)[0]; print('exposure s at the glow %.0f, middle of the field %.0f, change per 100 arcsec east %.1f north %.1f, rest %.1f'%(q@[1,cx,cy],q[0],q[1]*100,q[2]*100,(ex-A@q).std()))
# width: was any blob compared with a point? Here: each blob against the mean of the others
w=np.array([np.sqrt((float(b['major'])**2+float(b['minor'])**2)/2) for b in B]); ew=np.array([np.hypot(float(b['major'])*float(b['e_major']),float(b['minor'])*float(b['e_minor']))/2/v for b,v in zip(B,w)])
for i in range(len(B)): o=np.arange(len(B))!=i; m=np.average(w[o],weights=1/ew[o]**2); print('  blob',i+1,'width %.1f +- %.1f, others %.1f, difference %.1f sigma'%(w[i],ew[i],m,(w[i]-m)/ew[i]))
# length: a round blob never gives exactly 1. Same distances, directions thrown by chance, 10000 times
rng=np.random.default_rng(21); r2=lambda a,b:np.sqrt((lambda v:v[1]/v[0])(np.linalg.eigvalsh(np.cov(np.vstack([a,b])))))
for i,b in enumerate(B):
    k=ok&(np.hypot(x-bx[i],y-by[i])<60); h=np.hypot(x[k]-bx[i],y[k]-by[i]); v=r2(x[k]-bx[i],y[k]-by[i]); z=[]
    for _ in range(10000): a=rng.random(len(h))*2*np.pi; z.append(r2(h*np.cos(a),h*np.sin(a)))
    print('  blob',i+1,'photons in 60 arcsec',k.sum(),'length/width %.2f, round blobs give in the middle %.2f, as long or longer: %d of 10000'%(v,np.median(z),(np.array(z)>=v).sum()))
# second eye no. 2: the chain of hard photons, box 80 x 500, anywhere, two directions
k=(E>=2.3)&(E<5)&(np.hypot(x,y)<800); hx,hy=x[k],y[k]; P=[(a,b,u,v) for u,v in((40,250),(250,40)) for a in range(-700,701,20) for b in range(-700,701,20) if np.hypot(abs(a)+u,abs(b)+v)<800]; P=np.array(P,float)
cnt=lambda a,b:((abs(a[None]-P[:,:1])<P[:,2:3])&(abs(b[None]-P[:,1:2])<P[:,3:4])).sum(1); n=cnt(hx,hy); i=n.argmax(); j=np.where((P==[-340,-100,40,250]).all(1))[0][0]; mx=[]
for _ in range(1000): t=np.sqrt(rng.random(len(hx)))*800; a=rng.random(len(hx))*2*np.pi; mx.append(cnt(t*np.cos(a),t*np.sin(a)).max())
print('chain: hard photons',len(hx),'expected in a box %.1f'%(len(hx)*40000/(np.pi*800**2)),'at -340,-100:',n[j],'fullest box',P[i],n[i],'made-up skies with a box as full as the one at -340,-100:',(np.array(mx)>=n[j]).sum(),'as the fullest:',(np.array(mx)>=n[i]).sum(),'of 1000')
# second eye no. 3: the companion of blob 1
from scipy.stats import poisson
px,py=-646.,-11.
for _ in range(5): k=ok&(np.hypot(x-px,y-py)<25); px,py=x[k].mean(),y[k].mean()
k=ok&(np.hypot(x-px,y-py)<25); g=np.arange(-300,301,4.); GX,GY=np.meshgrid(g+px,g+py); Fg=lambda a,b:(np.hypot(a-px,b-py)>60)&(np.hypot(a-px,b-py)<150)&(np.hypot(a-bx[0],b-by[0])>60)&(np.hypot(a,b)<820)
bg=(ok&Fg(x,y)).sum()/(Fg(GX,GY).sum()*16)*np.pi*25**2; j=np.hypot(X-px,Y-py).argmin(); print('companion of blob 1: middle %.0f %.0f = %.4f %.4f, photons in 25 arcsec %d, expected %.1f, chance %.1e; distance to blob 1 %.0f; nearest in the catalogue %s at %.0f arcsec, likelihood %.1f'%(px,py,R+px/f,D+py/3600,k.sum(),bg,poisson.sf(k.sum()-1,bg),np.hypot(px-bx[0],py-by[0]),C['name'][j],np.hypot(X-px,Y-py)[j],C['b0_detect_likelihood'][j]))
# which catalogue source has a width, and which sources in the circle did the blob program not find
L=np.array(C['extent_likelihood'],float); [print('with a width:',C['name'][j],'%.4f %.4f'%(C['ra'][j],C['dec'][j]),'from the middle of the field %.0f arcsec, from the glow %.0f'%(np.hypot(X[j],Y[j]),d[j]),{c:(C[c][j]) for c in C.colnames if 'ext' in c or c in('b0_detect_likelihood','b1_counts','b1_counts_error')}) for j in np.where(L>0)[0]]
inside=np.hypot(X,Y)<720; near=np.array([np.hypot(bx-a,by-b).min() for a,b in zip(X,Y)]); print('catalogue sources in the circle',inside.sum(),'not among the 9 blobs:',[(str(C['name'][j]),int(X[j]),int(Y[j]),round(float(C['b0_detect_likelihood'][j]),1)) for j in np.where(inside&(near>15))[0]])
# hard control at the same place as the 112 photons; glow with only the three points cut out (the kept program cuts a fourth)
free=lambda a,b:np.all([np.hypot(a-p,b-q)>45 for p,q in list(zip(bx,by))+[(185,750),(325,-700),(820,-75),(750,-120)]],0)&(np.hypot(a,b)<800); g=np.arange(-800,801,5.); GX,GY=np.meshgrid(g,g); F=free(GX,GY)
k=(E>=2.3)&(E<5)&free(x,y); print('hard photons in 150 arcsec around 280,-240: %d, expected %.1f'%((np.hypot(x[k]-280,y[k]+240)<150).sum(),k.sum()*(np.hypot(GX[F]-280,GY[F]+240)<150).mean()))
Q=[(X[j],Y[j]) for j in np.where(d<200)[0]]; b=(E>.6)&(E<2.3); gx,gy=np.meshgrid(np.arange(-420,421,3.)+cx,np.arange(-420,421,3.)+cy)
for r in (30,45):
    G=lambda a,c:free(a,c)&np.all([np.hypot(a-p,c-q)>r for p,q in Q],0); u=np.hypot(x[b]-cx,y[b]-cy)[G(x[b],y[b])]; v=np.hypot(gx-cx,gy-cy)[G(gx,gy)]; n=(u<200).sum(); m=((u>240)&(u<400)).sum(); a=(v<200).sum()/((v>240)&(v<400)).sum(); print('only the three points cut out, %d arcsec: %d photons, excess %.0f +- %.0f (%.1f sigma)'%(r,n,n-m*a,np.sqrt(n+m*a*a),(n-m*a)/np.sqrt(n+m*a*a)))

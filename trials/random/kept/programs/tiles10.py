import urllib.request,math,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
R,D=296.9342,-56.3008; S=.5; N=1440
big=Image.new('RGB',(2*N,2*N))
for i in range(2):
    for j in range(2):
        dx=(j-.5)*N*S; dy=(.5-i)*N*S; d=D+dy/3600; r=R-dx/3600/math.cos(math.radians(d))
        f=f's10/t{i}{j}.jpg'; b=urllib.request.urlopen(f'https://www.legacysurvey.org/viewer/jpeg-cutout?ra={r}&dec={d}&layer=ls-dr10&pixscale={S}&size={N}',timeout=90).read(); open(f,'wb').write(b); print(f,len(b)); big.paste(Image.open(f).convert('RGB'),(j*N,i*N))
big.save('s10/big.png')
a=np.asarray(big).astype(float); L=a.max(2); bg=np.median(a.reshape(-1,3),0); b=a-bg
m=nd.gaussian_filter(L,1)>bg.max()+35; lab,n=nd.label(m); idx=np.arange(1,n+1)
s=np.array([nd.sum(b[:,:,k],lab,idx) for k in range(3)]).T; ar=nd.sum(m,lab,idx); cy,cx=np.array(nd.center_of_mass(m,lab,idx)).T
ok=(ar>12)&(ar<900)&(s.sum(1)>0); f=s/np.maximum(s.sum(1,keepdims=True),1); print('objects',ok.sum())
def pos(x,y): d=D+(N-y-.5)*S/3600; return R-(x+.5-N)*S/3600/math.cos(math.radians(d)),d
from collections import OrderedDict
g=f[:,1]-(f[:,0]+f[:,2])/2; T=OrderedDict(blue=f[:,2],red=f[:,0],green=g,magenta=-g); P=[]
for k,v in T.items():
    o=[i for i in np.argsort(-v) if ok[i]][:12]
    for i in o: P.append((k,i)); print(k,'%.5f %.5f'%pos(cx[i],cy[i]),'area %d rgb %.2f %.2f %.2f'%(ar[i],*f[i]))
q=[i for i in np.random.default_rng().choice(np.flatnonzero(ok),30,replace=False)]; P+=[('rand',i) for i in q]
w=Image.new('RGB',(12*110,7*110),'red'); dr=ImageDraw.Draw(w)
for n_,(k,i) in enumerate(P):
    c=big.crop((int(cx[i])-25,int(cy[i])-25,int(cx[i])+25,int(cy[i])+25)).resize((106,106)); X,Y=n_%12*110,n_//12*110; w.paste(c,(X,Y)); dr.text((X+2,Y+2),f'{k[:3]}{n_%12}',fill='yellow')
w.save('s10/sheet.png')

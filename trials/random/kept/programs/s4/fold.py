import sys; sys.path.insert(0,'random'); from lcs import *
t,fl,e=lcs(4)['5683319842414951936']; t=t+2455197.5; y=-2.5*np.log10(fl/np.median(fl)); z=list(csv.DictReader(open('random/s4/z_139.9510.csv')))
v=np.array([(float(x['hjd']),float(x['mag'])-16.734) for x in z if x['filtercode']=='zr' and int(x['catflags'])==0]); f,a=plt.subplots(1,3,figsize=(22,6))
for x,P in zip(a,(3.1152,6.93008,3.46504)): x.plot((t/P)%1,y,'k.'); x.plot((v[:,0]/P)%1,v[:,1],'r.',ms=3); x.invert_yaxis(); x.set_title(f'{P}  black Gaia, red ZTF r')
plt.tight_layout(); plt.savefig('random/s4/fold.png',dpi=46)
for n,b in(('zg',.12),('zr',.12)):
    w=np.array([(float(x['mjd']),float(x['mag'])) for x in z if x['filtercode']==n and int(x['catflags'])==0]); print(n,[(int(s),round(float(np.median(w[(w[:,0]>s)&(w[:,0]<s+365),1])),3)) for s in range(58050,60850,365) if ((w[:,0]>s)&(w[:,0]<s+365)).sum()>5])
print('Gaia',[(int(s),round(float(np.median(y[(t-2400000>s)&(t-2400000<s+365)])),3)) for s in range(56900,58900,365)])

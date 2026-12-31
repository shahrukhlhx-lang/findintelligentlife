from frames import *
for n,(h,w,l,d,m,s) in enumerate(frames):
 v=[sum(d[w*j+10:w*j+80])-70*m for j in range(35,55)]
 print('%2d %4d %s %s %5.2f %3d %4.1f %4.1f %4d %4d '%(n,h['FIELDID'],h['FILTER'][-1],h['SHUTOPEN'][5:16],h['HOURANGD'],h['FRAMENUM'],h['SEEING'],h['MAGZP'],m,sum(v)),''.join(' .:oOX#@'[max(0,min(7,int(.5+asinh(a/s/10)*1.25)))] for a in v),round(max(v)/s/8,1))

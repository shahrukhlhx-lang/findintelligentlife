"""Run python3 results.py after python3 frames.py (standard library only).
contact.png uses the CSV index, zero-based, eight images across, y increasing
downwards. x,y are 1-based cutout positions, X,Y inferred quadrant positions.
fixed_DN is x=11..85 y=41..50. DN uses the same columns but adaptive rows.
Errors estimate background noise only, assuming independent pixels, including
the uncertainty of the sideband mean. No correction for template selection.
RA,Dec in degrees, offsets east,north in arcsec. Widths and dy in pixels.
L10 is the connected length at 10 percent of the smoothed peak.
"""
from measure import *
from collections import Counter
from statistics import correlation,linear_regression
# Nominal ZTF quadrant centre used by position() assumes a 3072 x 3080 quadrant.
def box(w,s,a,lo,hi):
 pts=[(a(x,y),x,y) for y in range(lo,hi+1) for x in range(11,86)]
 N=len(pts);f=sum(p[0] for p in pts)
 return f,s*sqrt(N+N*N/(16*w)),sum(v*x for v,x,y in pts)/f,sum(v*y for v,x,y in pts)/f
def measure(n):
 h,w,s,m,a=data(n)
 score,xc,lo,hi=search(n)
 f,e,_,_=box(w,s,a,41,50)
 z=h['MAGZP']
 _,sx,sy=max((a(x,y),x,y) for x in range(35,60) for y in range(12,32))
 pts=[(a(i,j),i,j) for i in range(sx-7,sx+8) for j in range(sy-7,sy+8)]
 star=sum(v for v,i,j in pts);sx=sum(v*i for v,i,j in pts)/star;sy=sum(v*j for v,i,j in pts)/star
 row=dict(file=files[n],index=n,utc=h['SHUTOPEN'],field=int(h['FIELDID']),ccd=int(h['CCDID']),quad=int(h['QID']),band=h['FILTER'][-1],HA=h['HOURANGD'],seeing=h['SEEING'],ZP=z,sky=m,noise=s,star_DN=star,star_x=sx,star_y=sy,star_X=position(h,sx,sy)[0],star_Y=position(h,sx,sy)[1],fixed_DN=f,fixed_error=e,score=score,status='clear' if score>=7 else 'possible' if score>=4 else 'none')
 if score<4:return row
 # Expand template to include adjacent rows with significant flux
 def rs(y):return sum(a(x,y) for x in range(11,86))/(sqrt(75)*s)
 while lo>40 and rs(lo-1)>3:lo-=1
 while hi<51 and rs(hi+1)>3:hi+=1
 flux,err,x,y=box(w,s,a,lo,hi)
 X,Y,ra,dec,E,N=position(h,x,y)
 # 5-pixel running average of collapsed x profile
 prof={i:mean(a(k,j) for k in range(i-2,i+3) for j in range(lo,hi+1)) for i in range(3,w-1)}
 py={j:rs(j) for j in range(40,52)}
 def width(p,level):
  peak=max(p,key=p.get);l=r=peak
  while p.get(l-1,0)>=p[peak]*level:l-=1
  while p.get(r+1,0)>=p[peak]*level:r+=1
  return r-l+1
 row.update(ymin=lo,ymax=hi,DN=flux,err=err,mag=z-2.5*log10(flux),x=x,y=y,X=X,Y=Y,RA=ra,Dec=dec,east=E,north=N,dy=y-sy,FWHMx=width(prof,.5),FWHMy=width(py,.5),L10=width(prof,.1),peak5=max(prof.values()))
 return row
def compare(first,second):
 # map pixel centres of first into detector of second using local affine WCS
 h,w,s,m,a=data(first);h2,w2,s2,m2,b=data(second)
 def plane(h):
  p=position(h,45,45)[4:]
  dx,dy=[tuple(i-j for i,j in zip(position(h,x,y)[4:],p)) for x,y in [(46,45),(45,46)]]
  return p,dx,dy
 (e0,n0),(ex,nx),(ey,ny)=plane(h)
 (E,N),(A,B),(C,D)=plane(h2)
 def inside(x,y):
  e=E+(x-45)*A+(y-45)*C-e0;n=N+(x-45)*B+(y-45)*D-n0
  i=45+(e*ny-n*ey)/(ex*ny-nx*ey);j=45+(n*ex-e*nx)/(ex*ny-nx*ey)
  return 10.5<=i<85.5 and 40.5<=j<50.5
 pix=[b(x,y) for x in range(1,w2+1) for y in range(31,61) if inside(x,y)]
 f,err=box(w,s,a,41,50)[:2];k=len(pix);err2=s2*sqrt(k+k*k/(16*w2))
 print('comparison',first,second,f,err,sum(pix),err2,'expected',f*10**(.4*(h2['MAGZP']-h['MAGZP'])))
if __name__=='__main__':
 rows=[measure(n) for n in range(len(files))]
 with open('measurements.csv','w') as file:
  wr=csv.DictWriter(file,fieldnames=rows[1].keys());wr.writeheader();wr.writerows(rows)
 cat={r['filefracday']:r for r in csv.DictReader(open('exposures.csv'))}
 assert all(cat[r['file'][4:18]]['field']==str(r['field']) for r in rows)
 print(len(cat),Counter((r['field'],r['band'],r['status']) for r in rows))
 ok=[r for r in rows if r['status']=='clear']
 for r in rows:
  if r['status']!='none':print('%2d %s %s %4.1f %5d+-%3d %5.2f %5.1f %5.2f %5.1f %6.1f %9.5f %9.5f %5.1f %5.2f %5.2f %2d %2d %2d'%(tuple(r[k] for k in 'index utc band score DN err mag x y X Y RA Dec east north dy FWHMx FWHMy L10'.split())))
 for k in 'east north RA Dec dy X Y FWHMx FWHMy L10'.split():
  v=[r[k] for r in ok];print(k,min(v),median(v),max(v),stdev(v))
 for i,j in [('star_X','X'),('star_Y','Y'),('seeing','FWHMy'),('DN','FWHMy'),('star_DN','DN')]:
  a,b=zip(*[(r[i],r[j]) for r in ok]);print(i,j,correlation(a,b),linear_regression(a,b))
 for pair in [(34,33),(38,37),(9,10),(16,17),(21,22),(23,24)]:compare(*pair)
 for n in [8,9,11,34,36,39,40,46,47]:print(n,*(round(rows[n][i],2) for i in ['fixed_DN','fixed_error','star_DN','score']))
 print('dates',len(set(r['utc'][:10] for r in ok)))
 t=[r for r in cat.values() if r['field']=='664' and r['filefracday']>='20181101' and r['filefracday']<='20190507']
 print('coverage',len(t),sum(1 for r in rows if cat[r['file'][4:18]] in t))
 print('664 gap',sum(r['field']=='664' and files[30][4:18]<r['filefracday']<files[34][4:18] for r in cat.values()))
 for r in ok:
  print(r['utc'][:16],r['band'],round(r['mag'],2),'HA',r['HA'])
 print('Nov 5 g ratios, band, star, ZP corrected band',rows[11]['DN']/rows[8]['DN'],rows[11]['star_DN']/rows[8]['star_DN'],10**(.4*(rows[8]['mag']-rows[11]['mag'])))
 print('Nov 5 g flat IDs',*(frames[n][0]['CIDHIFLT'] for n in [8,11]))
 # Independent search for isolated outliers outside the two star masks and streak.
 for n,(h,w,l,d,m,s) in enumerate(frames):
  hits=[]
  for j,v in enumerate(d):
   x,y=j%w+1,j//w+1
   if abs(v-m)>6*s and hypot(x-49,y-22)>14 and hypot(x-9,y-72)>12 and abs(y-45.5)>6:
    hits.append((x,y,v-m,(v-m)/s,position(h,x,y)))
  if hits:print(files[n],hits)

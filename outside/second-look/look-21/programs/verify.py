from report import *
def verify():
 tables=['detections','checks','profiles','shape','comparison','trials']
 for name in tables:
  with open(name+'.csv') as f:
   rows=list(csv.reader(f))
  assert all(len(row)==len(rows[0]) for row in rows),name
 for j in (0,1,2,3):
  A=scan(j)
  data=S if j==1 else E0
  if j==3:data=[p for p in data if nearest(p)>=.75]
  if j==1:data=[p for p in data if hypot(*p[:2])<=R]
  for l,i,r,x,y,k,m,f,q in peaks(A,cut,1.8):
   ds=[D(p,(x,y)) for p in data if band(p[2],i) and p[4]>=q]
   assert sum(d<=r for d in ds)==k and sum(1.5*r<d<=max(3*r,3) for d in ds)==m,(j,x,y,k,m)
   assert abs(log10(tail(k,m,f))-l)<1e-5
 assert len(P)==26 and len(B)==10 and len(mask)==51
 print('Independent peak recounts and table dimensions passed.')
verify()

# skypos.py ra dec [deg] : SkyDex entries near a place (offline copy of their front page)
import re,sys,math
t=open('./data/random/skydex/home.html').read()
r,d=float(sys.argv[1]),float(sys.argv[2]); R=float(sys.argv[3]) if len(sys.argv)>3 else .5; n=0; hit=[]
for m in re.finditer(r'\\?"ra\\?":(-?[\d.]+),\\?"dec\\?":(-?[\d.]+)',t):
    n+=1; a,b=float(m[1]),float(m[2]); s=math.hypot(((a-r+180)%360-180)*math.cos(math.radians(d)),b-d)
    if s<R: hit.append((s,a,b,re.findall(r'\\?"(?:id|slug)\\?":\\?"([^"\\]+)',t[max(0,m.start()-3000):m.start()])[-1:]))
print('SkyDex positions',n,'near:',sorted(hit)[:8])

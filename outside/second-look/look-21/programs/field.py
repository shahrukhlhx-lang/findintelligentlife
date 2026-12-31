from report import *
from xml.etree import ElementTree as ET
with open('field.svg','w') as out:
 def draw(s):print(s,file=out)
 draw('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1090" width="1000" height="1090" style="font-family:Helvetica,Arial,sans-serif;background:white">')
 def text(x,y,s,col='#152e43',size=16):
  draw(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" font-weight="600" stroke="white" stroke-width="3" paint-order="stroke">{s}</text>')
 def circ(x,y,r,color,w=1):
  draw(f'<circle cx="{500-18*x:.2f}" cy="{540-18*y:.2f}" r="{18*r:.2f}" fill="none" stroke="{color}" stroke-width="{w}"/>')
 text(42,44,'eROSITA   /   0.2–2.3 keV',size=26)
 text(755,44,'North ↑     East ←')
 circ(0,0,25,'#a5b6c1')
 draw('<g fill="#20425b" opacity=".59">')
 for x,y,e,*_ in E0:
  if band(e,5):draw(f'<circle cx="{500-18*x:.2f}" cy="{540-18*y:.2f}" r="1.35"/>')
 draw('</g>')
 circ(*convert(0,0,1),11.5,'#13816f',2)
 for i,(_,_,r,x,y,k,m,f,q) in enumerate(P,1):
  draw(f'<g><title>E{i} | {k} observed, {m*f:.1f} expected</title>')
  circ(x,y,r,'#2659cd',2)
  text(500-18*x+18*r+3,545-18*y,'E'+str(i),'#214ca7',14)
  draw('</g>')
 circ(4.5,-7.5,6,'#ca471c',3)
 text(302,652,'M1','#ca471c',17)
 text(45,1040,'Blue   /   compact peaks','#214ca7')
 text(352,1040,'Orange   /   6′ candidate','#ca471c')
 text(672,1040,'Green   /   Swift search area','#13816f')
 draw('<path d="M62 955h90" stroke="#152e43" stroke-width="3"/>')
 text(98,945,'5′')
 draw('</svg>')
ET.parse('field.svg')

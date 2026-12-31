# Draws the shots in the dark. Run once: python3 draw.py > shots.csv   (refuses to overwrite; no seed, so nobody can steer it)
import secrets, math, sys, pathlib
if (pathlib.Path(__file__).parent/'shots.csv').stat().st_size: sys.exit('shots.csv is already drawn')
DATA=['Gaia DR4 light curves','SPHEREx DR1 colours','NEOWISE infrared over time','ZTF light curves','Pan-STARRS or Legacy Survey pictures','radio: VLASS, LoTSS or RACS','ultraviolet: GALEX','X-rays: eROSITA, Chandra or XMM','old photographs: DSS or Harvard plates','Hubble or Euclid pictures']
WAY=['what is there in one archive and missing in another','what changed between the oldest and the newest record','the strangest colour','the strangest shape or pattern','what moves differently from its neighbours','two archives that contradict each other about the same object','what is too regular','what everybody would throw away as an error']
r=secrets.SystemRandom()
print('shot,ra,dec,data,way')
for i in range(1,31):
    print(f"{i},{r.uniform(0,360):.4f},{math.degrees(math.asin(r.uniform(-1,1))):+.4f},{r.choice(DATA)!r},{r.choice(WAY)!r}".replace("'",'"'))

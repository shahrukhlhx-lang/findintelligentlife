# e_jpl.py : shot 14: known asteroids and comets within 0.3 deg of the bar during the red plate (JPL small-body identification; 413 = Siding Spring)
import sys; sys.path.insert(0,'../s11'); from lib import *
f=get(14,'https://ssd-api.jpl.nasa.gov/sb_ident.api','jpl.json',{'mpc-code':'413','obs-time':'1991-01-20_15:10:00','fov-ra-center':'08-49-48.6','fov-dec-center':'M63-58-14','fov-ra-hwidth':'0.5','fov-dec-hwidth':'0.3','two-pass':'true','suppress-first-pass':'true'},release='JPL sb_ident, live',timeout=200); print(f and f.read_text()[:1500])

# b2_frame.py : odd thing 1: speed against the centre of the Milky Way for every distance (parallax -3..+3 errors) and every possible line-of-sight speed; compared with the escape speed near the Sun, about 530 km/s (textbook value, taken as a round number)
import numpy as np,astropy.units as u; from astropy.coordinates import SkyCoord,Galactocentric,CylindricalRepresentation
for n in(-3,-1,0,1,3):
    D=1000/(.716+n*.042); best=(1e9,)
    for rv in range(-600,601,20):
        c=SkyCoord(ra=180.32286*u.deg,dec=-32.94792*u.deg,distance=D*u.pc,pm_ra_cosdec=-46.3*u.mas/u.yr,pm_dec=-70.1*u.mas/u.yr,radial_velocity=rv*u.km/u.s).transform_to(Galactocentric()); v=np.array([c.v_x.value,c.v_y.value,c.v_z.value]); s=np.linalg.norm(v); x,y=c.x.value,c.y.value; R=np.hypot(x,y); vphi=(x*v[1]-y*v[0])/R
        if s<best[0]: best=(s,rv,-vphi)
        if rv in(-300,0,300): print('distance %.0f pc, line of sight %+d km/s: total %.0f km/s, turning with the disc %+.0f km/s'%(D,rv,s,-vphi))
    print('   smallest possible total: %.0f km/s at line of sight %+d, turning %+.0f'%best)

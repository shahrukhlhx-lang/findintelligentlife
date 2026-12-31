# e_galaxy.py : shot 13: speed of stars 1 and 2 around the Milky Way's middle, for the measured distance and for others inside the error (Sun's own motion removed; astropy v4.0 frame)
import numpy as np,astropy.units as u; from astropy.coordinates import SkyCoord,Galactocentric,galactocentric_frame_defaults as gd; gd.set('v4.0')
for n,r,d,pa,pd,rv,P in (('1',271.281939,-7.990088,-3.059,-13.290,99.6,(.073,.089,.105,.129,.138)),('2',271.249451,-7.685530,-3.973,-10.645,56.5,(.096,.117,.138,.157))):
    for p in P:
        c=SkyCoord(r*u.deg,d*u.deg,distance=(1/p)*u.kpc,pm_ra_cosdec=pa*u.mas/u.yr,pm_dec=pd*u.mas/u.yr,radial_velocity=rv*u.km/u.s).transform_to(Galactocentric()); v=np.array([c.v_x.value,c.v_y.value,c.v_z.value]); print(n,'parallax',p,'distance kpc %.1f'%(1/p),'from the middle %.1f kpc'%np.sqrt(c.x**2+c.y**2+c.z**2).to_value(u.kpc),'height %.1f'%c.z.to_value(u.kpc),'speed in the Milky Way %.0f km/s'%np.linalg.norm(v),v.round(0))
print('galactic place',SkyCoord(271.28*u.deg,-7.99*u.deg).galactic)

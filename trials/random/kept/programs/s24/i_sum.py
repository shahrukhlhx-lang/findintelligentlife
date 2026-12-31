# i_sum.py : light of the galaxy (2MASS extended J 13.623) plus the star 9.8 arcsec away (J 15.862), against the point-source J 14.900 that AllWISE used
print('galaxy whole / point value',round(10**(-.4*(13.623-14.900)),2),'; plus star',round(10**(-.4*(13.623-14.900))+10**(-.4*(15.862-14.900)),2))

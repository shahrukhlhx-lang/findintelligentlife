# b2_des.py : odd thing 1 in a second archive with dates: single DECam exposures of the Dark Energy Survey listed by the Legacy viewer; then small cut-outs per year from it, if it answers
from net import *
b=get('https://www.legacysurvey.org/viewer/exposures/',dict(ra=54.44346,dec=-44.41818,layer='ls-dr10'),'raw/second/odd1_exposures.html','Legacy viewer','list of exposures',tries=2,timeout=60); t=(b or b'').decode('utf8','replace'); print(len(t)); import re; print(re.sub(r'<[^>]+>',' ',t)[:2500])

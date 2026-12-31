# g_store.py list <prefix> : what lies in the public Gaia DR4 file store
from net import *; import sys,re
p=sys.argv[1]; b=get('https://gaia-dr4.eu-1.cdn77-storage.com/',{'prefix':p,'delimiter':'/','max-keys':1000,**({'marker':sys.argv[3]} if len(sys.argv)>3 else {})},sys.argv[2] if len(sys.argv)>2 else None,'Gaia DR4 file store','list')
t=(b or b'').decode(); D=re.findall('<Prefix>([^<]+)</Prefix>',t); K=re.findall(r'<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>',t,re.S); print(len(D),D[:12],D[-3:]); print(len(K),K[:5],K[-2:],'truncated' if '<IsTruncated>true' in t else '')

# Catalina (CRTS, 2005 to 2013), public form, no account: our star and all stars within 3 arcmin
import runpy,pathlib,re; N=runpy.run_path(str(pathlib.Path(__file__).with_name('pair-net.py'))); get=N['get']
b=get('http://nunuku.caltech.edu/cgi-bin/getcssconedb_release_imgN.cgi','crts_small.html',{'RADec':'139.950981 -15.719165','Rad':'0.1','IMG':'nun','DB':'photcat','.submit':'Submit','OUT':'csv','SHORT':'long'},post=True,timeout=300,tries=1)
if b:
    t=b.decode('utf8','replace'); print(len(t)); print(re.findall(r'href="?([^" >]+(?:csv|dat|txt|vot)[^" >]*)',t)[:5]); i=t.find('csv'); print(re.sub(r'<[^>]+>','',t[-1500:]))
    for l in sorted(set(re.findall(r'(https?://[^" >]+\.csv)',t)))[:1]: c=get(l,'crts_small.csv',timeout=200); print(l,c and (len(c),c[:400]))

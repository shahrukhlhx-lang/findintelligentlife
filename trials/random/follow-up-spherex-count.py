# how many SPHEREx pictures cover the thing of look 15? only counted, nothing loaded
import runpy,pathlib,re; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); get=N['get']
q="SELECT COUNT(*) AS n, MIN(t_min) AS t1, MAX(t_max) AS t2 FROM spherex.obscore WHERE CONTAINS(POINT('ICRS',41.26321,1.74944),s_region)=1"
b=get(N['IRSA'],'spherex_count.txt',dict(QUERY=q,FORMAT='csv'),timeout=170,tries=1); print((b or b'')[-700:])
b=get('https://irsa.ipac.caltech.edu/SIA','spherex_sia_b.txt',dict(COLLECTION='spherex_qr2',POS='circle 41.26321 1.74944 0.01',MAXREC='600',RESPONSEFORMAT='CSV'),timeout=170,maxmb=2,tries=1); print((b or b'').count(b'\n'),(b or b'')[-500:])

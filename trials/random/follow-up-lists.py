# star lists at the VizieR copy in South Africa (the other copies did not answer), all columns, small circles round the places
import runpy,pathlib,re,sys; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-net.py'))); get=N['get']
P={'blue1':(265.41682,-48.04886),'blue2':(265.22358,-48.19010),'look2':(43.6029,36.8483),'look15':(41.26321,1.74944),'look18':(253.20447,-31.66721),'look9':(59.58384,36.83328)}
def viz(who,cats,rad,tag,mx=30):
    r,d=P[who]; b=get('https://vizier.idia.ac.za/viz-bin/asu-tsv',f'vz/{who}_{tag}.tsv',{'-source':cats,'-c':f'{r}{d:+}','-c.rs':str(rad),'-out.all':'1','-out.max':str(mx),'-out.add':'_r','-sort':'_r'},timeout=100)
    if b is None: return None
    out=[]; T=b.decode('utf8','replace'); 
    for blk in re.split(r'(?m)^#Table\s',T)[1:]:
        L=blk.split('\n'); name=L[0].split(':')[0].strip(); ttl=next((x[7:] for x in L if x.startswith('#Title:')),''); D=[x for x in L[1:] if x and not x.startswith('#')]
        if len(D)<4: continue
        h=D[0].split('\t'); 
        for x in D[3:]: out.append((name,L[0][:90],dict((a,c.strip()) for a,c in zip(h,x.split('\t')) if c.strip())))
    return out
def show(who,cats,rad,tag,mx=30,full=True):
    o=viz(who,cats,rad,tag,mx); print(f'\n## {who} {tag} ({cats}) within {rad}":','NO ANSWER' if o is None else 'none found' if not o else '')
    for n,t,d in o or []: print('  ',n,{k:v for k,v in d.items()} if full else list(d.items())[:12])
    return o
if __name__=='__main__': a=sys.argv; show(a[1],a[2],a[3],a[4],a[5] if len(a)>5 else 30)

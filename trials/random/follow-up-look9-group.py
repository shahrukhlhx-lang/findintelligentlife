# is there a published young group at the place, distance and motion of the red star of look 9?
import runpy,pathlib; X=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up-lists.py'))); P=X['P']; viz=X['viz']
P.update({'star_a':(61.19,36.41),'star_b':(58.03,34.05),'star_c':(59.33,37.41)}); P['region']=(60.0,36.5)
def t(w,c,rad,tag,keys=None,mx=60):
    o=viz(w,c,rad,tag,mx); print('\n##',w,c,'NO ANSWER' if o is None else f'{len(o)} rows'); [print('  ',n[-18:],{k:v for k,v in d.items() if keys is None or any(q.lower() in k.lower() for q in keys)}) for n,_,d in o or []]
K=['name','plx','pmra','pmde','age','_r','nstar','type','sptok','leaf','n','ra_']
t('region','J/A+A/686/A42/clusters',14400,'hunt24',['Name','Plx','pmRA','pmDE','logAge50','_r','Type','N'])
t('region','J/ApJ/917/23/table2',18000,'kerr2',None); t('region','J/AJ/160/279/table2',14400,'kounkel',None,20)
for w in('star_a','star_b','star_c','look9'):
    for c,g in(('J/ApJ/917/23/table1','kerr'),('J/AJ/160/279/table1','kounkel1'),('J/A+A/686/A42/members','hunt24m')): t(w,c,60,g,None,5)
for w in('star_a','star_b','star_c','look9'):
    for c,g in(('J/AJ/164/57','perob2'),('J/ApJ/917/23','kerrall')): t(w,c,60,g,None,6)

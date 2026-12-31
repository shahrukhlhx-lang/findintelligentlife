# one list per question: did the list look here at all?
import runpy,pathlib,re; N=runpy.run_path(str(pathlib.Path(__file__).with_name('blue-net.py'))); get=N['get']; err=lambda b:len(b)<50
def ask(t,c,rm,note):
    b=get(N['VZ'],f"vz/single_{t.replace('/','_')}_{note}.tsv",{'-source':t,'-c':c,'-c.rm':str(rm),'-out.add':'_r','-out.max':'500'},timeout=170,tries=1,bad=err)
    if b is None: print(t,note,'NO ANSWER',flush=True); return
    d=[float(x) for x in re.findall(r'(?m)^\s*(\d+\.\d+)\t',b.decode('utf8','replace'))]; print(f'{t} {note}, within {rm} arcmin of {c}: {len(d)}'+(f', nearest {min(d):.1f} arcmin' if d else ''),flush=True)
o='265.41683-48.04885'
ask('J/MNRAS/508/3877/rpm_ext',o,5/60,'here5sec'); ask('J/MNRAS/508/3877/rpm_ext',o,120,'here'); ask('J/MNRAS/508/3877/rpm_ext','180.0-30.0',120,'control'); ask('J/A+A/662/A40/hotsd',o,60,'here')
ask('II/335/galex_ais',o,60,'here'); ask('II/335/galex_ais','180.0-30.0',30,'control'); ask('II/339/uvotssc1',o,30,'here'); ask('II/378/xmmom6s',o,30,'here'); ask('IX/69/xmm4d13s',o,30,'here'); ask('IX/70/csc21mas',o,30,'here'); ask('II/341/vphasp',o,10,'here'); ask('II/376/vvv4',o,3,'here')

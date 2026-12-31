# A2, A3: is the star in Gaia's lists of two-component velocities, mean velocity spectra, descriptions of the passes? prints columns and sizes only
import runpy,pathlib; N=runpy.run_path(str(pathlib.Path(__file__).with_name('follow-up2-net.py'))); G=N['store'](); S=G['S']['look2']
for p in ('RvsEpochParametersDouble','RvsMeanSpectrum','RvsTransitDescription'):
    L=G['files']('Spectroscopy/'+p,S); print('\n',p,L[:3],len(L))
    r=G['find']('Spectroscopy/'+p,S)
    if not r: print('  not in it'); continue
    (k,n),f,g,C=r; m=f.metadata.row_group(g); print('  group',g,'of',f.metadata.num_row_groups,'rows',m.num_rows,k[-45:]); print('  ',[(c,str(f.schema_arrow.field(j).type) if j<len(f.schema_arrow) else '',round(m.column(j).total_compressed_size/1e6,2)) for j,c in enumerate(C)],'index',m.column(1).has_offset_index)
print(N['total']()/1e6)

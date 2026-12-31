#!/usr/bin/env python3
"""pack.py WORK FINE: gather the finished set from the machines' folders and write its README table"""
import sys,os,shutil,struct,glob,subprocess
B,F=sys.argv[1:3]; M={'LINE':'v1','CURV':'v2','DIMS':'v3','PART':'v4'}
desc=[l.rstrip('\n').split('|') for l in open(B+'/tools/desc.txt')]
for d in('drawings','dxf','cml','plot','pictures'): os.makedirs(F+'/'+d,exist_ok=True)
file={}
for g,v in M.items():
    os.makedirs(F+'/drawings/'+g,exist_ok=True)
    for p in sorted(glob.glob(B+'/%s/out/%s/*'%(v,g))):
        shutil.copy(p,F+'/drawings/'+g+'/'+os.path.basename(p))
        if '/MC0' in p: file[open(p,'rb').read()[0x18:0x28].decode().strip()]=(g,os.path.basename(p))
    for k in('dxf','cml','plot'):
        for p in glob.glob(B+'/%s/export/%s/*.*'%(v,k)): shutil.copy(p,F+'/'+k+'/')
    for p in glob.glob(B+'/%s/reopened/*.png'%v): shutil.copy(p,F+'/pictures/')
rows=[]; miss=[]; n=lambda k,x:os.path.exists(F+'/%s'%k+'/'+x)
for name,what,pair in desc:
    if name not in file: miss.append(name+' (no file)'); continue
    g,f=file[name]; l=name.lower()
    for k,e in(('dxf','dxf'),('cml','cml'),('pictures','png')):
        if not n(k,l+'.'+e): miss.append(name+' (no %s)'%k)
    rows.append('| %s | %s/%s | %s | %s | %s | %s |'%(name,g,f,what.replace('|','\\|'),pair or '',l+(' +plot' if n('plot',l+'.plt') else ''),'yes' if n('pictures',l+'.png') else 'no'))
print(len(rows),'rows'); print('missing:',miss); print('not described:',[x for x in file if x not in[d[0] for d in desc]])
open(B+'/table.md','w').write('\n'.join(['| drawing | file | what is in it | pair of | picture, DXF, CML | opened again |','|---|---|---|---|---|---|']+rows)+'\n')

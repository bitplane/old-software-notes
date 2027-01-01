#!/usr/bin/env python3
# gen.py SPEC.py  : writes JIL command files for drawing (drive/) and reopening (view/)
import sys, os, shutil
W=os.path.expanduser('~/work/jil2d')
S={}
exec(open(sys.argv[1],encoding='latin1').read(),S)
D=S['D']   # (name, body, (x0,y0,x1,y1))
RESET=('.delete all;newln;set-layer current 0;set-style current 1;\n'
 'set UNITS in;set DIMUNIT in;set DWGSCALE 1;.draw-scale 1;set DIMFORMT #.##;\n'
 'set TOLERANCE off;set DIMTAIL ();set TXTSIZE = .156;set TITLSIZE = .25;set TXTANG = 0;\n'
 'set JUSTIFY (-1 -1);set INSTANG = 0;set INSTSCL = 1;set OSHOOT = .1;\n')
def put(d,f,text):
    b=text.replace('\n','\r\n').encode('latin1')
    assert len(b)<2000,(f,len(b))
    open(f'{W}/{d}/{f}','wb').write(b)
master=[]; vm=[]
PRE=S.get('PRE','')
for i,(n,body,box) in enumerate(D):
    save='' if 'NOSAVE' in body else f'newln;\n.write-binary all {n}.DWG DWGSCALE;\n.write-binary all {n}.FIG;\n'
    put('drive',f'D{i:02d}.JIL',RESET+body.strip()+'\n'+save)
    master.append(f'.read-macro D{i:02d}.JIL;')
    if box:
        x0,y0,x1,y1=box
        cx,cy=(x0+x1)/2,(y0+y1)/2
        z=0.82*min(6.6/max(x1-x0,1e-9),3.9/max(y1-y0,1e-9))
        view=f'.zoom {cx:.12g} {cy:.12g} {z:.6g};'
    else:
        view='fit;'
    v=''
    for ext,suf in (('DWG','D'),('FIG','F')):
        v+=(f'{PRE}.delete all;newln;\n.read-binary {n}.{ext};\nunselectall;\n{view}\nredraw;\n'
            f'echo Opened {n}.{ext};\nwrite-mon {suf}{i:02d}.MON;\n')
    put('view',f'V{i:02d}.JIL',v)
    vm.append(f'.read-macro V{i:02d}.JIL;')
put('drive','M.JIL','\n'.join(master+['.delete all;','.write-binary all DONE.FIG;'])+'\n')
put('view','M.JIL','\n'.join(vm+['.delete all;','.write-binary all DONE.FIG;'])+'\n')
open(f'{W}/out/names.txt','w').write('\n'.join(n for n,_,_ in D)+'\n')

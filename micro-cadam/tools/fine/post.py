#!/usr/bin/env python3
"""post.py GROUP LIST.txt STEP: after a run that filed the drawings (in tools/box, W = machine folder)
 reopen: restart, log on, CALL each drawing, picture in W/reopened/ ;  dxf: export each with the program's translator, DXF and CML in W/export/"""
import sys,os,re,subprocess,time
import mc
W=mc.W; group,lst,step=sys.argv[1:4]; img=W+'/hd/c.qcow2'
names=[]
for f in lst.split('+'):
    for l in open(f):
        if '|' in l and l[0] not in '=#+': names.append(l.split('|')[0].strip())
if len(sys.argv)>4: names=[n for n in names if n in sys.argv[4:]]
off=lambda: mc.alive() and mc.quit()
def disk(*cmds):
    env=dict(os.environ,MTOOLS_SKIP_CHECK='1'); raw=W+'/c.raw'
    subprocess.run(['qemu-img','convert','-O','raw',img,raw],check=True)
    for c in cmds: subprocess.run([x.replace('@',raw+'@@32256') for x in c],env=env)
    return raw
def prompt(s,secs=60):
    for i in range(secs*2):
        t=mc.tm() if mc.grab().size[1]==400 else []
        l=[x for _,x in t if x.strip()]
        if l and l[-1].endswith(s): return
        time.sleep(0.5)
    raise RuntimeError('no '+s)
if step=='reopen':
    off(); os.makedirs(W+'/reopened',exist_ok=True)
    raw=disk(['mdel','-i','@','::/MCADAM/JRNL.TMP','::/MCADAM/MODAL.TMP']); subprocess.run(['qemu-img','convert','-O','qcow2',raw,W+'/hd/r.qcow2']); os.remove(raw)
    os.replace(img,W+'/hd/c-made.qcow2'); os.replace(W+'/hd/r.qcow2',img)
    mc.boot(); prompt('C:\\MCADAM>'); mc.typed('MCADAM'); mc.expect('Key group',60); mc.typed(group+',DATA'); mc.expect('Key filename')
    for n in names:
        mc.typed(n+',1'); ok=True
        for i in range(20):
            s=mc.say_line()
            if re.search(r'Id=%s +1'%re.escape(n),s) or 'not found' in s: break
            time.sleep(0.3)
        ok='not found' not in s; mc.settle(same=3); mc.see('x'); os.replace(W+'/shots/x.png',W+'/reopened/%s.png'%n.lower()); print('ok  ' if ok else 'FAIL',n,'' if ok else s[-160:],flush=True)
        if not ok: mc.do('f1:FL')
    mc.quit()
if step=='dxf':
    off(); w=W+'/dxfin'; os.makedirs(w,exist_ok=True); os.makedirs(W+'/export',exist_ok=True); bat=['@ECHO OFF','MD KEEP']
    for k in range(0,len(names),10):
        f='D%02d'%(k//10); part=names[k:k+10]
        open(w+'/'+f,'w').write('\r\n'.join(['C','%-4s'%group,'DATA  ','Y','3','N','N']+['%s\r\n%s'%('%-16s%-4s'%(n,'1'),'%-20s'%('F%03d'%(k+i))) for i,n in enumerate(part)]+['',''] )) 
        bat+=['IF EXIST *.INP DEL *.INP','COPY %s DXFDATA'%f,'OUTPP','ETMAINP <MCCML.INP','CMLDXF <MCDXF.INP','COPY *.CML KEEP','DEL *.CML','COPY MCERRLOG KEEP\\%s.LOG'%f]
    open(w+'/ALL.BAT','w').write('\r\n'.join(bat+['ECHO ALL DONE',''])); fs=[w+'/'+f for f in os.listdir(w)]
    raw=disk(['mcopy','-n','-o','-i','@']+fs+['::/MCADAM/DXF/']); subprocess.run(['qemu-img','convert','-O','qcow2',raw,W+'/hd/x.qcow2']); os.remove(raw)
    keep=W+'/hd/c-before.qcow2'; os.replace(img,keep); os.replace(W+'/hd/x.qcow2',img)
    mc.boot(); prompt('C:\\MCADAM>'); mc.typed('CD DXF'); mc.typed('ALL')
    for i in range(600):
        if any('ALL DONE' in x for _,x in mc.tm()): break
        time.sleep(1)
    print(mc.dump()); mc.do('wait:2'); mc.quit()
    os.makedirs(W+'/export/raw',exist_ok=True); raw=disk(['mcopy','-s','-n','-o','-m','-i','@','::/MCADAM/DXF/KEEP','::/MCADAM/DXF/F*.DXF',W+'/export/raw/']); os.remove(raw)
    os.replace(img,W+'/hd/c-dxf.qcow2'); os.replace(keep,img)
    for i,n in enumerate(names):
        for a,b in(('raw/F%03d.DXF','dxf'),('raw/KEEP/F%03d.CML','cml')):
            p=W+'/export/'+a%i; os.makedirs(W+'/export/'+b,exist_ok=True)
            if os.path.exists(p): os.replace(p,W+'/export/%s/%s.%s'%(b,n.lower(),b))
            else: print('no',b,n)

if step=='plot':
    off(); os.makedirs(W+'/export/plot',exist_ok=True); mc.boot(); prompt('C:\\MCADAM>'); mc.typed('SET HPGL=LPT1'); mc.typed('PLOT'); mc.expect('Key group',60); mc.typed(group+',DATA'); mc.expect('Key filename')
    a=0
    for n in names:
        mc.typed(n+',1'); mc.do('wait:10'); mc.settle(same=4); b=os.path.getsize(W+'/lpt.out')
        if b>a: open(W+'/export/plot/%s.plt'%n.lower(),'wb').write(open(W+'/lpt.out','rb').read()[a:b])
        print(n,b-a,flush=True); a=b
    mc.quit()

#!/usr/bin/env python3
"""mc.py: drive Micro CADAM 1.3C in QEMU (run in tools/box, W = work folder). As a program: mc.py ACTION...
boot quit save:TAG load:TAG f1:CODE w:WORD sel:x,y ind:x,y psel:X,Y pind:X,Y yn type:TEXT str:TEXT key:K wait:S see:NAME text"""
import os,sys,socket,time,subprocess,json
from PIL import Image
W=os.environ['W']; SHOP=os.environ['SHOP']; S=W+'/mon.sock'; POSF=W+'/mouse.pos'
mon=None; ms=None
def boot():
    global mon,ms
    mon=ms=None
    if os.path.exists(S): os.remove(S)
    cmd=[SHOP+'/tools/sandbox',W,'--','qemu-system-i386','-m','16','-cpu','pentium','-vga','std','-boot','a',
      '-drive','file=%s/hd/a.qcow2,format=qcow2,if=floppy'%W,'-drive','file=%s/hd/c.qcow2,format=qcow2,if=ide'%W,
      '-nic','none','-display','none','-rtc','base=1993-06-01T12:00:00',
      '-chardev','socket,id=ms,path=%s/ms.sock,server=on,wait=off'%W,'-serial','chardev:ms',
      '-parallel','file:%s/lpt.out'%W,'-monitor','unix:%s,server,nowait'%S]
    p=subprocess.Popen(cmd,stdout=open(W+'/qemu.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
    open(W+'/qemu.pid','w').write(str(p.pid)); pos(0,384)
    for i in range(50):
        if os.path.exists(S): break
        time.sleep(0.2)
def alive():
    try: x=socket.socket(socket.AF_UNIX); x.connect(S); x.close(); time.sleep(0.3); return True
    except OSError: return False
def pos(*a):
    if a: open(POSF,'w').write('%d %d'%a)
    return tuple(map(int,open(POSF).read().split()))
def ans():
    b=b''
    while not b.rstrip().endswith(b'(qemu)'): b+=mon.recv(65536)
    return b.decode(errors='replace')
def cmd(c):
    global mon
    if mon is None:
        mon=socket.socket(socket.AF_UNIX); mon.connect(S); mon.settimeout(60); ans(); mon.sendall(b'cont\n'); ans()
    mon.sendall((c+'\n').encode()); return ans()
def grab():
    p=W+'/scr%d.ppm'%os.getpid(); cmd('screendump '+p)
    for i in range(40):
        try:
            im=Image.open(p); im.load(); os.remove(p); return im.convert('RGB')
        except Exception: time.sleep(0.03)
def settle(n=40,gap=0.15,same=2):
    a=None; k=0
    for i in range(n):
        time.sleep(gap); b=grab(); bb=b.tobytes(); k=k+1 if bb==a else 0
        if k>=same: break
        a=bb
    return b
N={' ':'spc','\\':'backslash','.':'dot',':':'shift-semicolon','/':'slash','-':'minus',',':'comma','=':'equal','_':'shift-minus','*':'shift-8','+':'shift-equal','(':'shift-9',')':'shift-0',';':'semicolon',"'":'apostrophe','?':'shift-slash','"':'shift-apostrophe','&':'shift-7','#':'shift-3','%':'shift-5','$':'shift-4','!':'shift-1','@':'shift-2','^':'shift-6','<':'shift-comma','>':'shift-dot','[':'bracket_left',']':'bracket_right','~':'shift-grave_accent','|':'shift-backslash'}
def sk(k): cmd('sendkey %s 40'%k); time.sleep(0.09)
def typed(v,enter=True):
    for ch in v: sk(N.get(ch) or ('shift-'+ch.lower() if ch.isupper() else ch))
    time.sleep(0.15)
    if enter: sk('ret'); time.sleep(0.2)
    settle()
def packet(dx,dy,l=False,r=False,mid=False):
    global ms
    if ms is None:
        ms=socket.socket(socket.AF_UNIX); ms.connect(W+'/ms.sock'); time.sleep(0.2)
    b0=0x80|(0 if l else 4)|(0 if mid else 2)|(0 if r else 1)
    ms.sendall(bytes([b0,dx&255,(-dy)&255,0,0])); time.sleep(0.02)
def go(X,Y):                                   # screen pixel
    cmd('info status'); tx,ty=round(X*0.8),round(Y*0.8); x,y=pos(); dx,dy=tx-x,ty-y
    while dx or dy:
        a=max(-6,min(dx,6)); b=max(-6,min(dy,6)); packet(a,b); dx-=a; dy-=b
    pos(tx,ty); time.sleep(0.25)
def click(b='l'):
    cmd('info status'); packet(0,0,l=b=='l',r=b=='r',mid=b=='m'); time.sleep(0.15); packet(0,0); time.sleep(0.3); settle()
win=1.0; cen=(0.0,0.0)
def xy(x,y): return 320+75*(x-cen[0])/win, 242-75*(y-cen[1])/win
def sel(x,y): go(*xy(x,y)); click('l')
def ind(x,y): go(*xy(x,y)); click('m')
def psel(X,Y): go(X,Y); click('l')
def yn(): click('r')
POP={'PT':(-1,-120),'LN':(23,-120),'CR':(47,-120),'SP':(71,-120),'TY':(-25,-96),'EL':(23,-96),'RL':(47,-96),'CN':(71,-96),'OF':(95,-96),
 'GP':(-25,-72),'SY':(23,-72),'DT':(47,-72),'DM':(71,-72),'AN':(23,-48),'NT':(71,-48),'FL':(-25,-24),'SH':(-1,-24),'AV':(23,-24),'OR':(47,-24),'WN':(-1,0),'YN':(71,0)}
def f1(code):
    go(320,240); sk('f1'); time.sleep(0.4); settle(); dx,dy=POP[code]; go(320+dx,240+dy); click('l')
def tm():
    p=W+'/tm%d.bin'%os.getpid(); cmd('pmemsave 0xb8000 4000 "%s"'%p); time.sleep(0.1); d=open(p,'rb').read(); os.remove(p)
    return [(i,bytes(d[i*160:i*160+160:2]).decode('cp437').replace('\0',' ').rstrip()) for i in range(25)]
def text(im=None):
    import ocr
    im=im or grab()
    if im.size[1]==400: return [(y,t) for y,t in tm() if t.strip()][-6:]
    return [(y,t) for y,t in ocr.lines(im,0,56)+ocr.lines(im,424,480) if '____' not in t]
def expect(v,secs=20):
    for k in range(int(secs*4)):
        s=say_line()
        if any(x in s for x in v.split('^')): return
        time.sleep(0.25)
    raise RuntimeError('expected %r, saw %r'%(v,s[:300]))
def say_line(): return ' | '.join(t.strip() for y,t in text())
def word(v,nth=0):
    import re
    seen=[]
    for k in range(3):
        for y,t in text():
            if y<420: continue
            seen.append(t); ms_=[m for m in re.finditer(r'(?<![^/ ])'+''.join('(?:%s|\\?)'%re.escape(c) for c in v)+r'(?= *[/?]| *$)',t)]
            if len(ms_)>nth:
                m=ms_[nth]
                if '?' in m[0] and k<2: break
                psel(8*(m.start()+m.end())/2,y+7); return
        go(600,300); time.sleep(0.4)
    raise RuntimeError('no word %r in %r'%(v,seen[-3:]))
def body(v):
    import ocr
    for k in range(4):
        for y,t in ocr.lines(grab(),58,425):
            i=t.find(v)
            if i>=0 and (i==0 or t[i-1] in ' *'): psel(8*(i+len(v)/2),y+7); return
        time.sleep(0.4)
    raise RuntimeError('no text %r'%v)
def dump():
    import ocr
    if grab().size[1]==400: return '\n'.join('%2d %s'%x for x in tm() if x[1].strip())
    return '\n'.join('%3d %s'%x for x in ocr.lines(grab(),58,425))
def say(tag=''):
    t=text(); f=[' '.join(x.split()) for y,x in t]
    f=[x.replace('(C)1993 ALTIUM 1.3C','').strip() for x in f]
    line='%-22s| %s'%(tag,' | '.join(f)); open(W+'/trace.log','a').write(line+'\n'); return line
def see(name): p=W+'/shots/%s.png'%name; grab().convert('P',palette=Image.ADAPTIVE,colors=16).save(p,optimize=True); return p
def quit():
    global mon,ms
    cmd('info status'); mon.sendall(b'quit\n'); time.sleep(1); mon=ms=None
def pause():
    if mon: cmd('stop')
def do(a):
    op,_,v=a.partition(':'); nums=lambda: map(float,v.split(','))
    if op=='boot': boot()
    elif op=='quit': quit()
    elif op=='save': cmd('savevm '+v); json.dump(pos(),open(W+'/pos-'+v,'w'))
    elif op=='load': cmd('loadvm '+v); pos(*json.load(open(W+'/pos-'+v))); cmd('cont')
    elif op=='f1': f1(v)
    elif op=='w': word(v)
    elif op in('sel','ind'): globals()[op](*nums())
    elif op=='psel': psel(*nums())
    elif op=='pind': go(*nums()); click('m')
    elif op=='yn': yn()
    elif op=='b': body(v)
    elif op=='dump': print(dump())
    elif op=='x': expect(v)
    elif op=='park': go(620,240)
    elif op=='cen': globals()['cen']=tuple(nums())
    elif op=='win': globals()['win']=float(v)
    elif op=='type': typed(v)
    elif op=='str': typed(v,False)
    elif op=='key': sk(v); settle()
    elif op=='k':
        for k in v.split(','): sk(k)
    elif op=='raw':
        for ch in v: sk(N.get(ch) or ('shift-'+ch.lower() if ch.isupper() else ch))
    elif op=='wait': cmd('info status'); time.sleep(float(v))
    elif op=='see': see(v)
    elif op=='text': print(say())
    else: raise SystemExit('unknown '+a)
if __name__=='__main__':
    try:
        quiet=sys.argv[1]=='-q'
        for a in sys.argv[1+quiet:]:
            do(a)
            if not quiet and a.split(':')[0] not in('boot','quit','text','see','win','wait'): print(say(a))
    finally: pause()

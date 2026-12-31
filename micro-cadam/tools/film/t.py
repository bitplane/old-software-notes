#!/usr/bin/env python3
"""t.py ACTION... | t.py -f FILE [from to]  : drive Micro CADAM in QEMU (run in tools/box), keep a still of every step.
Actions: boot quit say:ID f1:CODE w:X sel:x,y ind:x,y psel:X,Y pind:X,Y yes type:TEXT str:TEXT key:K move:X,Y
wait:S see:NAME zoom:X,Y,W|full band:on|off note:NAME|VALUE scale:N rec:on|off"""
import os,sys,socket,time,subprocess,json,re
from PIL import Image
W=os.path.expanduser('~/work/micro-cadam')
if not os.path.isdir(W): W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOP=os.environ['SHOP']; S=W+'/mon.sock'; RAW=W+'/raw'
ST=W+'/state.json'
st=dict(cur=[0,480],idx=0,line='',zoom='full',band='off',notes=[],scale=75/1.2,rec=False)
if os.path.exists(ST): st.update(json.load(open(ST)))
def save(): json.dump(st,open(ST,'w'))
def boot():
    cmd=[SHOP+'/tools/sandbox',W,'--','qemu-system-i386','-m','16','-cpu','pentium','-vga','std',
         '-drive','file=%s/hd/w98.img,format=raw,if=ide'%W,'-drive','file=%s/hd/d.img,format=raw,if=ide,index=1'%W,'-nic','none','-display','none','-rtc','base=localtime',
         '-chardev','socket,id=ms,path=%s/ms.sock,server=on,wait=off'%W,'-serial','chardev:ms',
         '-parallel','file:%s/lpt.out'%W,'-monitor','unix:%s,server,nowait'%S]
    if os.path.exists(S): os.remove(S)
    p=subprocess.Popen(cmd,stdout=open(W+'/qemu.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
    open(W+'/qemu.pid','w').write(str(p.pid))
    st['cur']=[0,384]
    for i in range(50):
        if os.path.exists(S): break
        time.sleep(0.2)
mon=None
def M():
    global mon
    if mon is None:
        mon=socket.socket(socket.AF_UNIX); mon.connect(S); mon.settimeout(30); ans(); cmd('cont')
    return mon
def ans():
    b=b''
    while not b.rstrip().endswith(b'(qemu)'): b+=mon.recv(65536)
def cmd(c): M(); mon.sendall((c+'\n').encode()); ans()
def grab():
    p=W+'/scr.ppm'; cmd('screendump '+p)
    for i in range(20):
        try:
            im=Image.open(p); im.load(); return im.convert('RGB')
        except Exception: time.sleep(0.05)
def frame(kind,label='',text='',dur=0.0,im=None):
    if not st['rec']: return
    im=im or grab()
    im.save(RAW+'/%05d.png'%st['idx'],compress_level=1)
    open(RAW+'/log.jsonl','a').write(json.dumps(dict(f=st['idx'],line=st['line'],kind=kind,label=label,text=text,dur=dur,cur=[c*1.25 for c in st['cur']],
        zoom=st['zoom'],band=st['band'],notes=st['notes']))+'\n'); st['idx']+=1
def settle(n=30,gap=0.35):
    a=None; same=0
    for i in range(n):
        time.sleep(gap); b=grab(); bb=b.tobytes()
        same=same+1 if bb==a else 0
        if same>=2: return b
        a=bb
    return b
N={' ':'spc','\\':'backslash','.':'dot',':':'shift-semicolon','/':'slash','-':'minus',',':'comma','=':'equal','_':'shift-minus','*':'shift-8','+':'shift-equal','(':'shift-9',')':'shift-0',';':'semicolon',"'":'apostrophe','?':'shift-slash','"':'shift-apostrophe'}
def sk(k): cmd('sendkey %s 60'%k); time.sleep(0.17)
def typed(v,enter=True,lab='KEY'):
    s=''
    for ch in v:
        sk(N.get(ch) or ('shift-'+ch.lower() if ch.isupper() else ch)); s+=ch
        time.sleep(0.05); frame('type',lab,s,0.16)
    if enter:
        sk('ret'); time.sleep(0.3); b=settle(); frame('enter',lab,v+'  \u21b5',0.6,b)
    else: time.sleep(0.5); frame('typed',lab,v,0.4)
C=None
def packet(dx,dy,l=False,r=False,mid=False):
    global C
    if C is None:
        C=socket.socket(socket.AF_UNIX); C.connect(W+'/ms.sock'); time.sleep(0.2)
    b0=0x80|(0 if l else 4)|(0 if mid else 2)|(0 if r else 1)
    C.sendall(bytes([b0,dx&255,(-dy)&255,0,0])); time.sleep(0.04)
def rel(X,Y):
    while X or Y:
        dx=max(-6,min(X,6)); dy=max(-6,min(Y,6)); packet(dx,dy); X-=dx; Y-=dy
def go(X,Y):
    M(); tx,ty=round(X*0.8),round(Y*0.8); x0,y0=st['cur']
    d=((tx-x0)**2+(ty-y0)**2)**.5*1.25
    if d<1: return
    n=max(7,min(22,int(7+d/28))) if st['rec'] else 1
    px,py=x0,y0
    for i in range(1,n+1):
        a=i/n; a=a*a*(3-2*a)
        x=round(x0+(tx-x0)*a); y=round(y0+(ty-y0)*a); rel(x-px,y-py); px,py=x,y; st['cur']=[x,y]
        if st['rec']: time.sleep(0.07); frame('move','','',1/30)
    time.sleep(0.45)
    frame('at','','',0.12)
def click(b,label):
    M(); frame('down',label,'',0.3)
    packet(0,0,l=b=='l',r=b=='r',mid=b=='m'); time.sleep(0.25); packet(0,0); time.sleep(0.5)
    im=settle(); frame('after',label,'',0.45,im)
def xy(v):
    x,y=map(float,v.split(',')); return 320+st['scale']*x, 242-st['scale']*y
POP={'PT':(-1,-120),'LN':(23,-120),'CR':(47,-120),'SP':(71,-120),'TY':(-25,-96),'EL':(23,-96),'RL':(47,-96),'CN':(71,-96),'OF':(95,-96),
 'GP':(-25,-72),'SY':(23,-72),'DT':(47,-72),'DM':(71,-72),'AN':(23,-48),'NT':(71,-48),'FL':(-25,-24),'SH':(-1,-24),'AV':(23,-24),'OR':(47,-24),'WN':(-1,0),'YN':(71,0)}
def f1(code):
    X,Y=st['cur'][0]*1.25,st['cur'][1]*1.25
    nx=min(max(X,170),440); ny=min(max(Y,230),330)
    if abs(nx-X)>2 or abs(ny-Y)>2: go(nx,ny)
    X,Y=st['cur'][0]*1.25,st['cur'][1]*1.25
    sk('f1'); time.sleep(0.6); im=settle(); frame('f1','KEY','F1',0.55,im)
    dx,dy=POP[code]; go(X+dx,Y+dy); click('l','SELECT')
def do(a):
    op,_,v=a.partition(':')
    if op=='boot': boot()
    elif op=='quit':
        M(); mon.sendall(b'quit\n'); time.sleep(1.5); globals()['mon']=None; globals()['C']=None
    elif op=='say': st['line']=v; print('..',v,st['idx'],flush=True); M(); frame('say','','',0.2)
    elif op=='f1': f1(v)
    elif op=='w': go(int(v),435); click('l','SELECT')
    elif op in('sel','ind','psel','pind'):
        X,Y=xy(v) if op[0]!='p' else map(float,v.split(','))
        go(X,Y); click('l' if op.endswith('sel') else 'm','SELECT' if op.endswith('sel') else 'INDICATE')
    elif op=='home': M(); rel(-900,-700); st['cur']=[0,0]
    elif op=='move': go(*map(float,v.split(',')))
    elif op=='pmove': go(*xy(v))
    elif op=='yes': click('r','YES')
    elif op=='type': M(); typed(v)
    elif op=='str': M(); typed(v,False)
    elif op=='key': M(); sk(v); time.sleep(0.4); im=settle(); frame('key','KEY',{'ret':'\u21b5','f1':'F1'}.get(v,v),0.7,im)
    elif op=='wait': M(); time.sleep(float(v))
    elif op=='hold': M(); im=settle(); frame('hold','','',float(v),im)
    elif op=='see': M(); time.sleep(0.3); grab().save(W+'/out/%s.png'%v)
    elif op=='where':
        M(); time.sleep(0.6); g=grab(); px=g.load()
        G={(x,y) for y in range(480) for x in range(640) if px[x,y][1]>200 and px[x,y][0]<90 and px[x,y][2]<90}
        C9=[(x,y) for x,y in G if all((x+i,y) in G for i in range(-4,5)) and all((x,y+i) in G for i in range(-4,5))]
        print('where',C9[:4],'want',[c*1.25 for c in st['cur']])
    elif op=='zoom': st['zoom']=v
    elif op=='band': st['band']=v
    elif op=='note':
        if v=='clear': st['notes']=[]
        else: st['notes']=st['notes']+[v.split('|')]
    elif op=='scale': st['scale']=75/float(v)
    elif op=='rec': st['rec']=v=='on'
    else: raise SystemExit('unknown '+a)
args=sys.argv[1:]
if args[:1]==['-f']:
    L=[l.split('#')[0].strip() for l in open(args[1])]
    parts={}; cur=None
    for l in L:
        if not l: continue
        if l.startswith('['): cur=l[1:-1]; parts[cur]=[]
        else: parts[cur]+=l.split(' ') if not l.startswith(('type:','str:','note:')) else [l]
    args=[a for p in args[2:] for a in parts[p]]
try:
    for a in args: do(a); save()
finally:
    save()
    if mon: cmd('stop')

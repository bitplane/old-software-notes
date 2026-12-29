# links the four cube edges that V cannot walk, by steering the editor's crosshair and using P
import sys, subprocess, time, struct
W='/home/user/tmp/oc-try-cpc-cao-loriciels'
sys.path.insert(0,'~/oldcad-data/programs/cpc-cao-loriciels/new/notes/tools')
from caoread import number
def x(*a): subprocess.run(['xdotool',*a],check=True)
def key(k,d=.16,s=.5,shift=False):
    if shift: x('keydown','Shift_L'); time.sleep(.1)
    x('keydown',k); time.sleep(d); x('keyup',k)
    if shift: x('keyup','Shift_L')
    time.sleep(s)
def ram():
    subprocess.run(['python3','-I',W+'/ramdump.py',W+'/r/ram.bin'],check=True,stdout=subprocess.DEVNULL)
    return open(W+'/r/ram.bin','rb').read()
def state():
    m=ram(); b=0x100
    scr=[(number(m[b+9+3*i:b+12+3*i]),number(m[b+609+3*i:b+612+3*i])) for i in range(8)]
    links={tuple(sorted((i+1,j+1))) for i in range(8) for j in m[b+3009+4*i:b+3013+4*i] if j<8}
    cur=(struct.unpack('<H',m[0xb697:0xb699])[0],struct.unpack('<H',m[0xb699:0xb69b])[0])
    return scr,links,m[0x640a]+1,m[0x640b]+1,cur
def pick(): key('p',shift=True,s=1.0)
rate={'x':17.0,'y':17.0}
key('Alt_L',s=1.0)
for a,b in [(1,4),(2,7),(3,6),(5,8)]:
    scr,links,prev,cur,c=state()
    if tuple(sorted((a,b))) in links: continue
    key('Right',d=.2,s=.6)
    for n in range(20):
        scr,links,prev,cur,c=state()
        near=min(range(8),key=lambda i:(scr[i][0]-c[0])**2+(scr[i][1]-c[1])**2)+1
        dx,dy=scr[b-1][0]-c[0],scr[b-1][1]-c[1]
        if near==b and abs(dx)<40 and abs(dy)<40: break
        ax,d,pos,neg=('x',dx,'Right','Left') if abs(dx)>abs(dy) else ('y',dy,'Up','Down')
        t=max(.08,min(4.0,abs(d)/rate[ax]*.9))
        key(pos if d>0 else neg,d=t,s=.6)
        c2=state()[4]; k=0 if ax=='x' else 1
        moved=abs(c2[k]-c[k])
        if moved and t>.3 and c2[k] not in (4,636,330): rate[ax]=moved/t
        print(' move',ax,round(d),'hold',round(t,2),'cursor',c2,flush=True)
    pick(); print('edge',a,b,'picked',state()[3],flush=True)
    for n in range(10):
        if state()[3]==a: break
        key('space',s=1.0)
    pick(); s=state(); print(' prev/cur',s[2],s[3],flush=True)
    if (s[2],s[3])==(a,b): key('v',shift=True,s=1.5)
    print(' links now',len(state()[1]),flush=True)
s=state(); print('screen',[(round(p),round(q)) for p,q in s[0]]); print(sorted(s[1]))

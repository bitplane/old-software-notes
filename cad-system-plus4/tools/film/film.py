"""The whole film in one take, frame by frame. tools/box bash run.sh film.py"""
import wave,zlib,json,struct,re
from cad import *
LINES={l.split('|')[0]:float(l.split('|')[2]) for l in open('script.txt') if l[0]!='#'}
def vlen(i):
    w=wave.open('voice/%s.wav'%i); return w.getnframes()/w.getframerate()
class Rec:
    def __init__(s,f): s.f=open(f,'wb'); s.n=0; s.last=None
    def write(s,b):
        if b!=s.last: s.last=b; s.z=zlib.compress(b,1)
        s.f.write(struct.pack('<I',len(s.z))+s.z); s.n+=1
LAB={' ':'SPACE','\n':'RETURN','RETURN':'RETURN','DOWN':'CRSR ↓','SPACE':'SPACE'}
class Film(Cad):
    end=0; cues=None; pts=0
    def now(s): return s.rec.n/30
    def cue(s,*a): s.cues.append([s.rec.n,*a])
    def say(s,i):
        if s.now()<s.end: s.wait(s.end-s.now())
        s.t=s.now(); s.end=s.t+vlen(i)+LINES[i]; s.cue('say',i); print(round(s.t,1),i,flush=True)
    def at(s,t):
        "wait until t seconds into the line being said"
        if s.t+t>s.now(): s.wait(s.t+t-s.now())
    def cap(s,t): s.cue('key',LAB.get(t,t.upper()))
    def view(s,v): s.cue('view',v)
    def panel(s,*p): s.cue('panel',list(p))
    def data(s,line,gap,kind='pt',pace=None):
        "type a DATA line; the panel follows the numbers. pace: {corner:seconds into the line}"
        m=re.match(r'(\d+ data )',line); s.type(m.group(1),gap)
        rest=line[m.end():]; cur=''; vals=[]; js=[]
        for c in rest+'\n':
            if kind=='pt' and pace and not vals and not cur and c.isdigit() and s.pts+1 in pace: s.at(pace[s.pts+1])
            s.type(c,gap)
            if c.isdigit() or c=='.': cur+=c
            elif cur:
                if kind=='pt':
                    if cur!='999':
                        vals.append(cur); s.panel('corner',s.pts+1,list(vals))
                        if len(vals)==3: s.pts+=1; vals=[]; s.wait(.25)
                else: js.append(cur)
                cur=''
            if kind=='ed' and c in ',\n' and js and js[-1]!='999': s.panel('join',list(js))
    def stand(s,vals,gap=.14,fast=False,line=None):
        "ALAPADATOK: six numbers, then SPACE"
        s.item(1); s.until('nezo',30); s.wait(.5)
        got=[]
        for k,v in enumerate(vals):
            if k==2 and line: s.say(line)
            s.type(str(v),gap); got.append(str(v)); s.panel('view',list(got)); s.wait(.15); s.key('RETURN',.3)
        s.wait(1.0 if not fast else .5); s.key('SPACE',.8); s.until('kilepes',30); s.wait(.4)
    def draw(s,go=True,line=None):
        if go: s.item(4,.1)
        if line: s.say(line)
        t=0
        s.sp=4
        while not s.gfx() and t<60: s.wait(.2); t+=.2/s.sp
        s.sp=1
        s.view('draw'); s.panel()
        # wait until the picture stops changing
        same=0; last=None
        while same<8:
            s.wait(.25); a=s.shot().tobytes(); same=same+1 if a==last else 0; last=a
        s.cue('done')
    def back(s): s.key('SPACE',.5); s.until('kilepes',30); s.wait(.5)
    def quit(s): s.item(6,.12); s.until('ready',30); s.wait(.6); s.view('text')

PERSP=[170,-140,110,36,29,15]; END=[3000,28.9,15,36,29,15]
def film(b):
    b.view('menu'); b.panel()
    b.cue('intro')
    for i in ('a1','a2','a3','a4'): b.say(i)
    b.say('b1'); b.view('menuz')
    for t in (1.0,2.0,3.0,4.0,5.0): b.at(t); b.key('DOWN')
    b.say('b2'); b.item(1,.2); b.until('ready',30); b.wait(.3); b.view('text')
    # the corners
    b.say('c1'); b.at(1.0); b.type('8020 data ',.14)
    b.at(2.6); b.panel('corner',0,[],1); b.at(4.6); b.panel('corner',0,[],2); b.at(6.4); b.panel('corner',0,[],3); b.at(7.2); b.view('textz'); b.at(8.2); b.panel('corner',0,[])
    def nums(t,gap=.14):
        cur=''; vals=[]
        for c in t:
            b.type(c,gap)
            if c.isdigit() or c=='.': cur+=c
            elif cur:
                if cur!='999':
                    vals.append(cur); b.panel('corner',b.pts+1,list(vals)); b.wait(.3)
                    if len(vals)==3: b.pts+=1; vals=[]; b.wait(.4)
                cur=''
    b.say('c2'); b.at(1.3); nums('0,',.3); b.at(2.3); nums2=None
    b.pts=0
    def one(seq,times,gap=.2):
        "one corner, each number typed as it is named"
        vals=[]
        for (txt,t) in zip(seq,times):
            b.at(t); b.type(txt,gap); vals.append(re.sub(r'\D','',txt)); b.panel('corner',b.pts+1,list(vals))
        b.pts+=1
    b.panel('corner',1,['0']); one_rest=None
    b.at(2.2); b.type('14,',.2); b.panel('corner',1,['0','14']); b.at(3.3); b.type('29, ',.2); b.panel('corner',1,['0','14','29']); b.pts=1
    b.say('c3'); one(['72,','14,','29, '],[.2,1.6,2.4],.18)
    def row(t,gap,tail='\n'):
        "several corners in one go"
        cur=''; vals=[]
        for c in t+tail:
            b.type(c,gap)
            if c.isdigit(): cur+=c
            elif cur:
                if cur!='999':
                    vals.append(cur); b.panel('corner',b.pts+1,list(vals))
                    if len(vals)==3: b.pts+=1; vals=[]; b.wait(.2)
                cur=''
    row('72,44,29,  0,44,29',.11)
    b.say('c4'); b.at(.6); row('8021 data 0,0,17, 72,0,17, 72,10,17,   0,10,17',.075)
    b.at(4.2); row('8022 data 0,48,17, 72,48,17, 72,58,17, 0,58,17'.replace('8022 data ','8022 data '),.07) if False else None
    b.type('8022 data ',.07); row('0,48,17, 72,48,17, 72,58,17,  0,58,17',.07)
    b.say('c5'); b.type('8023 data ',.08); b.at(1.3); row('12,3,0, ',.2,'')
    b.at(3.6); row('12,20,29, 12,38,29, ',.11,''); b.at(5.9); row('12,55,0, ',.11,''); b.at(7.1); row('12,0,17, 12,58,17',.09)
    b.say('c6'); b.type('8024 data ',.07); row('60,3,0, 60,20,29, 60,38,29, 60,55,0,  60,0,17, 60,58,17',.05)
    b.say('c7'); b.type('8025 data ',.07); row('0,24,29, 72,24,29, 0,34,29, 72,34,29',.06); b.at(3.4); b.type('8026 data 999\n',.12)
    # the joins
    def joins(line,gap,tail='\n'):
        js=joins.js; cur=''
        for c in line+tail:
            b.type(c,gap)
            if c.isdigit(): cur+=c
            elif cur:
                if cur!='999': js.append(cur); b.panel('join',list(js))
                cur=''
    joins.js=[]
    b.wait(.4); b.say('d1'); b.panel('join',[]); b.at(3.6); b.type('9020 data ',.11); b.at(5.4); joins('1,',.2,''); b.at(5.9); joins('2,',.2,''); b.at(6.4); joins('3,',.2,''); b.at(6.9); joins('4,',.2,''); b.at(7.5); joins('1,',.2,''); b.at(8.5); joins('0,',.2,'')
    b.say('d2'); joins(' 5,6,7,8,5,0, 9,10,11,12,9,0',.07)
    joins.js=[]; b.type('9021 data ',.06); joins('13,14,15,16,0,17,18,0',.06)
    b.say('d3'); joins.js=[]; b.type('9022 data ',.06); joins('19,20,21,22,0,23,24,0',.06)
    joins.js=[]; b.type('9023 data ',.06); joins('25,26,0,27,28,0',.06)
    b.type('9024 data 999\n',.08)
    # first look
    b.say('e1'); b.panel(); b.type('run\n',.25); b.until('kilepes',60); b.view('menu'); b.wait(.4); b.at(2.4); b.stand(PERSP,.14,line='e1b')
    b.say('e2'); b.item(2,.2); b.until('kilepes',30); b.wait(.5); b.say('e2c'); b.item(3,.2); b.until('kilepes',30); b.wait(.4); b.at(1.6); b.item(4,.1); b.say('p1'); b.draw(go=False,line='p2')
    b.say('e3'); 
    b.wait(vlen('e3')+2.0); b.png('persp'); b.cue('keep','persp')
    b.view('menu'); b.back()
    b.say('s1'); b.item(5,.14); b.until('targy',30); b.wait(.8); b.type('2',.6); b.until('nev',30); b.wait(.4); b.say('s2'); b.type('picnic\n',.2); b.sp=3; b.wait(1.5); b.show('saved'); b.key('SPACE',.5); b.until('kilepes',30); b.sp=1
    # the end view
    b.say('f1'); b.at(1.0); b.stand(END,.17,line='f1b')
    b.draw(line='f1c'); b.panel('label','NEW TABLE',['the heavy strips at','each side are the seats','','feet come out past','the middle of the seat']); b.say('f2'); b.wait(.3); b.view('feet'); b.at(3.6); b.view('draw'); b.wait(vlen('f2')+1.2-(b.now()-b.t)); b.png('end'); b.cue('keep','end')
    # the old one
    b.back(); b.panel(); b.view('menu'); b.say('g1'); b.at(2.2); b.quit(); b.pts=12
    b.panel('corner',13,[]); b.type('8023 data ',.07); row('12,20,0, 12,20,29, 12,38,29, 12,38,0,  12,0,17, 12,58,17',.075)
    b.say('g1b'); b.pts=18; b.type('8024 data ',.05); row('60,20,0, 60,20,29, 60,38,29, 60,38,0,  60,0,17, 60,58,17',.04)
    b.say('g2'); b.panel(); b.type('run\n',.15); b.until('kilepes',60); b.view('menu'); b.say('g2b'); b.sp=2; b.stand(END,.1,line='g2c'); b.item(2,.12); b.until('kilepes',30); b.item(3,.12); b.until('kilepes',30); b.sp=1; b.wait(.3); b.draw(line='g2d')
    b.panel('label','OLD TABLE',['the heavy strips at','each side are the seats','','feet in under the top,','whole seat hangs out']); b.say('g3'); b.wait(1.4); b.view('feet'); b.at(5.4); b.view('draw'); b.wait(vlen('g3')+1.6-(b.now()-b.t)); b.png('old'); b.cue('keep','old')
    # the good one back
    b.back(); b.panel(); b.view('menu'); b.say('h1'); b.item(5,.12); b.until('targy',30); b.wait(.5); b.type('1',.4); b.until('nev',30); b.wait(.3); b.type('picnic\n',.15); b.sp=2.5; b.wait(2.5); b.key('SPACE',.5); b.until('kilepes',30); b.sp=1; b.wait(.3)
    b.sp=2; b.stand(PERSP,.1,line='h1b'); b.sp=1; b.draw(line='h1c')
    b.panel()
    b.say('h2'); b.wait(vlen('h2')+4.0); b.png('final'); b.cue('keep','final')

b=Film.start(); b.wait(3); b.until('kilepes',90); b.wait(1)
json.dump(b.palette(),open('raw/pal.json','w'))
b.cues=[]; b.rec=Rec('raw/film.raw')
try: film(b)
finally:
    json.dump(b.cues,open('raw/film.json','w')); b.rec.f.close(); print('frames',b.rec.n,b.rec.n/30,flush=True); b.rec=None

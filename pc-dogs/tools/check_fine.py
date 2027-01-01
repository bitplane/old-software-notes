"""check_fine.py FOLDER - compares what pcdogs.py reads from the fine test drawings (and their .CPS) with the numbers that were typed to draw them.
Run as: python3 -B -I check_fine.py ../../testdata/fine"""
import math,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pcdogs import Drawing,words
F=sys.argv[1]; bad=[]
def near(a,b,t=.002):
    if isinstance(a,(tuple,list)): return len(a)==len(b) and all(near(x,y,t) for x,y in zip(a,b))
    return abs(a-b)<=t if isinstance(a,(int,float)) else a==b
def L(a,b,style=0,pen=1): return ('line',a,b,style,pen)
def A(c,s,sw,pen=1): return ('arc',c,s,sw,pen)
def T(xy,h,ang,text,it=0,un=0,just='L'): return ('text',xy,h,ang,text,it,un,just)
def D(h,text): return ('dim',h,text)
def rect(x,y,w,h): return [L((x,y),(x+w,y)),L((x+w,y),(x+w,y+h)),L((x+w,y+h),(x,y+h)),L((x,y+h),(x,y))]
base=L((40,40),(140,40)); dl=L((40,40),(140.25,40)); txt='ABC 123'
def flag(x,y): return [L((x,y),(x,y+40)),L((x,y+40),(x+25,y+32)),L((x+25,y+32),(x,y+24)),A((x+10,y+10),(x+15,y+10),-270)]
E={ # name: (live objects, deleted objects)
'LINE':([base],0),'LINEPEN2':([L((40,40),(140,40),0,2)],0),'LINEDASH':([L((40,40),(140,40),1)],0),'LINEV0':([base],0),'LINEDEL':([],1),
'LINEMOV':([L((40,70),(140,70))],1),'LINEROT':([L((40,40),(40+100*math.cos(math.pi/6),90))],1),'LINEMIR':([L((30,60),(160,60),2),L((40,80),(140,80))],1),
'LINEPCH':([L((40,40),(140,40),0,2)],0),'LINEORIG':([base],0),
'ORDAB':([L((40,40),(140,100)),L((40,100),(140,40),0,2)],0),'ORDBA':([L((40,100),(140,40),0,2),L((40,40),(140,100))],0),
'RECT':(rect(40,40,100,60),0),'POLYOPEN':(rect(40,40,100,60)[:3],0),
'CIRCLE':([A((100,100),(130,100),360)],0),'ARCACW':([A((100,100),(130,100),90)],0),'ARCCW':([A((100,100),(130,100),-90)],0),'ARCZERO':([A((100,100),(130,70),90)],0),
'PERPANG':([base,L((60,100),(60,40)),L((100,40),(100+69.4615*math.cos(math.pi/6),40+69.4615*math.sin(math.pi/6)))],0),
'TANGENT':([A((60,100),(80,100),360),A((160,100),(190,100),360),L((58,119.89975),(157,129.84962))],0),
'PARALLEL':([base,L((40,50),(140,50)),L((40,60),(140,60)),L((40,70),(140,70))],0),
'FIXARC':([A((95,120),(80,100),73.7398)],0),'FIXFULL':([A((95,120),(110,100),360)],0),
'TXT':([T((40,40),5,0,txt)],0),'TXTBIG':([T((40,40),10,0,txt)],0),'TXTANG':([T((40,40),5,45,txt)],0),'TXTSLNT':([T((40,40),5,0,txt,it=1)],0),
'TXTUND':([T((40,40),5,0,txt,un=1)],0),'TXTMID':([T((25,40),5,0,txt,just='C')],0),'TXTRESIZ':([T((40,40),10,0,txt)],1),
'TXTLONG':([T((40,40),5,0,'THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789 TWICE OVER')],0),'TXTACC':([T((40,40),5,0,'é ü ñ Å ° ± µ £'.replace('°','\u2219' if False else '°'))],0),
'DIM':([dl,D(5,'100')],0),'DIMBRK':([dl,D(5,'100')],0),'DIMOUT':([dl,D(5,'100')],0),'DIMDEC':([dl,D(5,'100.25')],0),'DIMTOL':([dl,D(5,'100*0.5')],0),
'DIMOWN':([dl,D(5,'ABOUT A HUNDRED')],0),'DIMCOPY':([dl,D(5,'100'),L((60,140),(110.125,140)),D(2.5,'50')],0),'DIMCPOFF':([dl,D(5,'100'),L((60,140),(110.125,140)),D(2.5,'100')],0),
'DIMARROW':([L((40,40),(140,100)),D(5,'100')],0),
'HATBOX':(rect(40,40,80,60),0),'HATSPACE':(rect(40,40,80,60),0),'HATANG':(rect(40,40,80,60),0),
'NUMFRAC':([L((10.01,20.002),(133.466,20.791)),L((50,50),(50.001,50))],0),'NUMNEG':([base],0),
'NUMEDGE':([L((0,50),(60,50)),L((400,100),(420,100)),L((40,200),(0,200))],0),'NUMBIG':([L((20,30),(170,30)),D(5,'150')],0),'SCALE21':([L((20,40),(120,40))],0),
'SYMTURN':([L((100,100),(60,100)),L((60,100),(68,125)),L((68,125),(76,100)),A((90,110),(90,115),-270)],0),'SYMDEL':([],4),
'COPYROT':([L((40,40),(40+100*math.cos(math.radians(a)),40+100*math.sin(math.radians(a)))) for a in(0,30,60,90)],0),
'SHEETA0':([base,T((1000,700),5,0,'A0')],0),
'ALL':([L((40,180),(140,180))]+rect(40,40,120,80)+[A((100,80),(120,80),360),D(5,'120'),A((220,80),(250,80),-90),L((200,40),(280,40),2),L((200,30),(280,30),1,2),T((40,140),10,0,'ALL SORTS')]+flag(300,100)+[('point',(350,50))],0),
}
HATCH={'HATBOX':(5,135),'HATSPACE':(10,135),'HATANG':(5,30),'ALL':(6,135)}     # spacing in mm, angle in degrees
def live(d):
    out=[];dead=0;hat=[];skip=0
    for v,vw in d.views.items():
        for it in vw.items:
            if it.dead: dead+= it.kind!='symbol'; continue
            if it.kind=='symbol': continue
            if it.kind=='hatch': skip=it.count; continue
            if skip: skip-=1; hat.append(it); continue
            k=it.kind
            if k=='line': out.append(L(it.a,it.b,it.style,it.pen))
            elif k=='arc': out.append(A(it.centre,it.start,it.sweep,it.pen))
            elif k=='text': out.append(T(it.xy,it.height,it.angle,it.text,it.italic,it.underline,it.just))
            elif k=='dim': out.append(D(it.height,it.text))
            else: out.append((k,it.xy))
    return out,dead,hat
for n,(want,nd) in E.items():
    for f in(n,n+'.CPS'):
        d=Drawing(words(os.path.join(F,f))); got,dead,hat=live(d)
        if d.notes: bad.append((f,d.notes))
        if len(got)!=len(want) or not all(near(a,b) for a,b in zip(got,want)): bad.append((f,'objects',got,want))
        if dead!=nd: bad.append((f,'deleted',dead,nd))
        if n in HATCH:
            gap,ang=HATCH[n]; c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang))
            if not hat: bad.append((f,'no hatch'))
            off=sorted({round(-h.a[0]*s+h.a[1]*c,2) for h in hat})
            if not all(abs((-(h.b[0]-h.a[0])*s+(h.b[1]-h.a[1])*c))<.01 for h in hat): bad.append((f,'hatch angle'))
            if not all(abs((b-a)/gap-round((b-a)/gap))<.005 for a,b in zip(off,off[1:])): bad.append((f,'hatch gap',off))
    v=d.views
    if n=='LINEV0' and not(v[0].items and not v[1].items if 1 in v else v[0].items): bad.append((n,'view'))
    if n=='LINEORIG' and v[1].origin!=(20,20): bad.append((n,'origin',v[1].origin))
    if n=='NUMNEG' and v[1].origin!=(200,150): bad.append((n,'origin',v[1].origin))
    if n=='SCALE21' and (v[1].num,v[1].den)!=(2,1): bad.append((n,'scale'))
    if n=='NUMBIG' and (d.units,v[1].num,v[1].den)!=('m',1,1000): bad.append((n,'scale',d.units,v[1].num,v[1].den))
    if n=='SHEETA0' and d.paper!=(1189,841): bad.append((n,'paper',d.paper))
for b in bad: print(str(b)[:400])
print(len(E),'drawings checked, and their .CPS;',len(bad),'differences')

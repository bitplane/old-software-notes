"""makes the test sheet, one object of each kind, through the program's own commands: testsheet(s,first,last) does steps first..last. Every object is written down in objects.jsonl as it is asked for."""
import json,time
from studio import *
LAYERS=[(1,'OBJECTS',10),(2,'CURVES',11),(3,'TEXT',14),(4,'DIMENSION',12),(5,'LEADERS',13),(6,'STYLES',9),(7,'HATCHES',6),(8,'FILLS',15),(9,'LABELS',7),(10,'HIDDEN',10),(11,'PROTECTED',12)]
X=lambda c:round(5+26.4*c,2)
Y=lambda r:160-26*r
STYLES=['SOLID','DASHED','HIDDEN','CENTER','PHANTOM','DOT','DASHDOT','BORDER','DIVIDE','CROSS','DBL-SLASH','SLASH','FENCE','FENCE2']
HATCHES=['Horiz','Vert','Cross','Slash','SlashR','Parq1','Flemish','Plus','Diam','Box','BRICK','DblSlash','Grid']
FILLS=['SOLID','BRICK','BW25%','CHECK','WAVES','DIAMOND','HNYCB']
def P(x,y): return f'{round(x,2):g},{round(y,2):g}'
class Sheet:
    def __init__(k,s): k.s=s; k.layer=(1,'OBJECTS',10); k.style='SOLID'; k.width='Slim'; k.fill='none'; k.done={tuple(o['at']) for o in map(json.loads,open(D+'/objects.jsonl')) if o['kind']=='label'}
    def note(k,kind,label,**how):
        with open(D+'/objects.jsonl','a') as f: f.write(json.dumps(dict(kind=kind,label=label,layer=k.layer[0],layer_name=k.layer[1],colour=k.layer[2],line_style=k.style,line_width=k.width,fill=k.fill,**how))+'\n')
    def on(k,n): k.layer=LAYERS[n-1]; k.s.layer(n)
    def do(k,keys,*pts): k.s.home(); k.s.keys(keys); time.sleep(.25); k.s.xy(*pts); time.sleep(.2); k.s.home()
def setup(k):
    s=k.s; s.new(); s.aspect()
    for n,name,c in LAYERS: s.layer(n,name,c)
def row0(k):
    s=k.s; k.on(1); y=Y(0)
    x=X(0); k.do('dl',P(x+2,y+8),P(x+22,y+22)); k.note('line','LINE',start=[x+2,y+8],end=[x+22,y+22])
    x=X(1); k.do('db',P(x+2,y+8),P(x+22,y+22)); k.note('box','BOX',corner=[x+2,y+8],opposite=[x+22,y+22])
    x=X(2); s.home(); s.keys('dcsro'); k.do('dcp',P(x+12,y+15),P(x+19,y+15)); k.note('circle by radius','CIRCLE RADIUS',centre=[x+12,y+15],radius=7)
    x=X(3); s.home(); s.keys('dcsdo'); k.do('dcp',P(x+5,y+15),P(x+19,y+15)); k.note('circle by diameter','CIRCLE DIAM',diameter_from=[x+5,y+15],diameter_to=[x+19,y+15],means_centre=[x+12,y+15],means_radius=7)
    x=X(4); s.home(); s.keys('dcspo'); k.do('dcp',P(x+5,y+15),P(x+12,y+22),P(x+19,y+15)); k.note('circle through 3 points','CIRCLE 3 PTS',points=[[x+5,y+15],[x+12,y+22],[x+19,y+15]],means_centre=[x+12,y+15],means_radius=7)
    x=X(5); s.home(); s.keys('dcseo'); k.do('dcp',P(x+12,y+15),P(x+22,y+20)); k.note('ellipse','ELLIPSE',centre=[x+12,y+15],half_axes=[10,5]); s.home(); s.keys('dcsro'); s.home()
    x=X(6); k.do('dac',P(x+12,y+12),P(x+20,y+12),P(x+12,y+20)); k.note('arc, centre and two points','ARC',centre=[x+12,y+12],p1=[x+20,y+12],p2=[x+12,y+20],arc_direction_button='as the program starts (lit)')
    x=X(7); s.home(); s.keys('daa'); time.sleep(.3); s.xy(P(x+12,y+13)); time.sleep(.4); print('ARC CALC',text()); grab().save(D+'/shots/s_arccalc.png')
def arccalc(k):
    s=k.s; x=X(7); y=Y(0)            # goes on in the window that row0 left open
    for key,v in(('r',8),('s',30),('e',150)): s.key(key); time.sleep(.15); s.type(f'{v}\n'); time.sleep(.15)
    grab().save(D+'/shots/s_arccalc.png'); s.key('o'); time.sleep(.4); s.home(); k.note('arc from radius and angles (Arc Calc)','ARC CALC',centre=[x+12,y+13],radius=8,start_deg=30,end_deg=150,window_says='+ = clockwise')
def row0b(k):
    s=k.s; k.on(1); y=Y(0); x=X(8)
    k.do('dl',P(x+3,y+8),P(x+20,y+8)); k.do('dl',P(x+20,y+18),P(x+8,y+22)); k.do('dat',P(x+3,y+8),P(x+20,y+8),P(x+20,y+18),P(x+8,y+22))
    k.note('arc between the ends of two lines (Tan)','ARC TANGENT',line1=[[x+3,y+8],[x+20,y+8]],line2=[[x+20,y+18],[x+8,y+22]],given=[[x+3,y+8],[x+20,y+8],[x+20,y+18],[x+8,y+22]])
    x=X(9); s.home(); s.keys('dpsho'); k.do('dpp',P(x+12,y+15),P(x+20,y+15)); k.note('polygon, 6 sides','POLYGON 6',centre=[x+12,y+15],corner=[x+20,y+15])
def row1(k):
    s=k.s; k.on(2); y=Y(1)
    x=X(0); k.do('de',P(x+2,y+8),P(x+22,y+10),P(x+10,y+24)); k.note('Bezier','BEZIER',start=[x+2,y+8],end=[x+22,y+10],third=[x+10,y+24])
    x=X(1); s.home(); s.keys('doslo'); s.home(); s.keys('dop'); time.sleep(.25); s.xy(P(x+2,y+8),P(x+20,y+8),P(x+22,y+16),P(x+10,y+22)); s.type('c\n'); time.sleep(.3); s.home(); k.note('complex line, closed with C','COMPLEX LINE',points=[[x+2,y+8],[x+20,y+8],[x+22,y+16],[x+10,y+22]],closed=True)
    x=X(2); s.home(); s.keys('dosso'); s.home(); k.do('dop',P(x+2,y+8),P(x+8,y+22),P(x+14,y+8),P(x+22,y+20)); k.note('spline','SPLINE',points=[[x+2,y+8],[x+8,y+22],[x+14,y+8],[x+22,y+20]])
def row1b(k):
    s=k.s; k.on(2); y=Y(1)
    x=X(4); s.home(); s.keys('dosto'); s.home(); s.keys('dop'); time.sleep(.3); s.type('3\n'); time.sleep(.3); s.xy(P(x+3,y+8),P(x+20,y+8),P(x+20,y+20)); time.sleep(.3); s.home(); k.note('tape, width 3','TAPE',points=[[x+3,y+8],[x+20,y+8],[x+20,y+20]],width=3); s.keys('doslo'); s.home()
    x=X(6); k.do('mm',P(x+12,y+15)); k.note('mark','MARK',at=[x+12,y+15])
    for c,(a,n) in zip((7,8,9),(('n','NOTCH'),('d','DELTA'),('w','WIRE'))): arrow_(k,c,1,a,n)
def arrow_(k,c,r,a,n):
    s=k.s; x=X(c); y=Y(r); s.home(); s.keys('mos'); time.sleep(.2); s.key('l'); s.type('8\n'); time.sleep(.15); s.key('i'); s.type('4\n'); time.sleep(.15); s.key(a); time.sleep(.15); s.key('o'); time.sleep(.2); s.home()
    k.do('mop',P(x+4,y+15),P(x+20,y+15)); k.note(f'arrow, {n.lower()}',f'ARROW {n}',tip=[x+4,y+15],tail=[x+20,y+15],length=8,width=4)
def testsheet(s,*steps):
    k=Sheet(s)
    for n in steps:
        t0=time.time(); globals()[n](k); print(n,round(time.time()-t0,1),'s')
def redo(k):
    s=k.s; k.on(1); y=Y(0); x=X(8); s.home(); s.keys('ee'); s.win(P(x+1,y+6),P(x+21,y+24)); time.sleep(.3); s.key('y'); time.sleep(.5); s.home(); s.keys('iu'); s.home()
    a,b,c,d=(x+2,y+8),(x+10,y+8),(x+10,y+18),(x+3,y+20)
    k.do('dl',P(*a),P(*b)); k.do('dl',P(*c),P(*d)); k.do('dat',P(*a),P(*b),P(*c),P(*d))
    k.note('arc between the ends of two lines (Tan)','ARC TANGENT',line1=[a,b],line2=[c,d],given=[a,b,c,d])
def row1c(k):
    s=k.s; k.on(2); y=Y(1); x=X(5)
    s.home(); s.keys('dr'); time.sleep(.3)
    for key,v in(('x','9*COS(2*t)*COS(t)'),('y','9*COS(2*t)*SIN(t)'),('i','72')): s.key(key); time.sleep(.3); s.type(v+'\n'); time.sleep(.3)
    grab().save(D+'/shots/s_param.png'); s.key('o'); time.sleep(.5); print(text()[:2]); s.xy(P(x+12,y+15)); time.sleep(.8); s.home()
    k.note('parametric curve (Param)','PARAM',x='9*COS(2*t)*COS(t)',y='9*COS(2*t)*SIN(t)',t_from=0,t_to=360,iterate=72,at=[x+12,y+15])
    x=X(3); s.home(); s.keys('dosfo'); s.home(); s.keys('dop'); time.sleep(.3); print(text()[:1])
    q=[(3,9),(6,16),(9,21),(12,20),(13,15),(12,11),(15,9),(18,13),(20,19),(22,22)]; s.pt(x+q[0][0],y+q[0][1]); time.sleep(.2); print(text()[:1])
    for a,b in q[1:]: s.move(*s.at(x+a,y+b),.35,curve=0)
    time.sleep(.2); grab().save(D+'/shots/s_free.png'); s.press(); time.sleep(.3); print(text()[:1]); s.home(); k.note('freehand line, drawn with the mouse along about these points','FREEHAND',points=[[x+a,y+b] for a,b in q]); s.keys('doslo'); s.home()
def row2(k):
    s=k.s; k.on(3); y=Y(2)
    for c,a,lab,t in((0,'l','TEXT LEFT','Left'),(1,'c','TEXT CENTER','Center'),(2,'r','TEXT RIGHT','Right')):
        s.text_setup(5,4,0,1,a,'1'); x=X(c)+(2,12,22)[c]; s.say(x,y+14,t); k.note('text, one line',lab,at=[x,y+14],text=t,height=5,width=4,angle=0,space=1,alignment=t,font=1)
    x=X(3); s.text_setup(5,4,0,1,'f'); s.home(); s.keys('dtp'); s.xy(P(x+2,y+14),P(x+22,y+14)); time.sleep(.3); s.type('Fit\n'); s.home(); k.note('text fitted between two points','TEXT FIT',points=[[x+2,y+14],[x+22,y+14]],text='Fit',height=5,width=4,font=1)
    x=X(4); s.text_setup(5,4,30,1,'l'); s.say(x+3,y+9,'Turned'); k.note('text, turned','TEXT 30 DEG',at=[x+3,y+9],text='Turned',height=5,width=4,angle=30,font=1)
def row2b(k):
    s=k.s; k.on(3); y=Y(2); x=X(5); s.home(); s.keys('fifs'); time.sleep(.5); s.key('f'); time.sleep(.2); s.type('NFONT.FOT\n'); time.sleep(.2); s.key('o'); time.sleep(.7); s.home()
    s.fill('SOLID'); s.text_setup(5,5,0,1,'l','2'); s.say(x+2,y+14,'Solid'); k.fill='SOLID'; k.note('text in the second, fillable font (NFONT.FOT)','TEXT FONT 2',at=[x+2,y+14],text='Solid',height=5,width=5,angle=0,font=2); s.fill(None); k.fill='none'
    s.text_setup(3,2.4,0,1,'l','1')
def row2c(k):
    s=k.s; k.on(3); y=Y(2); x=X(6)
    k.do('db',P(x+4,y+8),P(x+16,y+22)); k.do('dl',P(x+10,y+8),P(x+10,y+22)); k.do('dl',P(x+4,y+15),P(x+16,y+15))
    k.note('three loose objects (box and two lines) that the symbol was made from','SYMBOL PARTS',box=[[x+4,y+8],[x+16,y+22]],line1=[[x+10,y+8],[x+10,y+22]],line2=[[x+4,y+15],[x+16,y+15]])
    s.keys('sm'); s.win(P(x+2,y+6),P(x+18,y+24)); time.sleep(.3); s.type('PANE\n'); time.sleep(.4); s.xy(P(x+4,y+8)); time.sleep(.5); s.home()
    for c,sc,an,px,py in((7,1,0,4,8),(8,1.5,30,11,6)):
        x=X(c); s.keys('su'); time.sleep(.5); s.key('s'); s.type(f'{sc}\n'); time.sleep(.2); s.key('a'); s.type(f'{an}\n'); time.sleep(.2); s.click(248,122); time.sleep(.4)
        s.xy(P(x+px,y+py)); time.sleep(.4); s.home(); k.note('placed symbol',f'SYMBOL X{sc}' if an else 'SYMBOL X1',symbol='PANE',at=[x+px,y+py],scale=sc,angle=an,symbol_reference='lower left corner of the box')
def row2d(k):
    s=k.s; k.on(3); y=Y(2); x=X(9); s.file('fix','HOUSE'); time.sleep(1); s.home()
    s.keys('em'); s.win(P(-3,14),P(3,30)); time.sleep(.3); print(text()[:1]); s.xy('0,0',P(x+1,y+7)); time.sleep(.5); s.home(); s.keys('iu'); s.home()
def row3(k):
    s=k.s; k.on(4); y=Y(3)
    for c,(a,n) in enumerate((('n','NOTCH'),('d','DELTA'),('w','WIRE'),('h','HALF'),('s','SLASH'),('m','MSG'))):
        x=X(c); s.dim_setup(a,'p'); k.do('mdp',P(x+2,y+14),P(x+22,y+14)); k.note(f'dimension, {n.capitalize()} ends, Parallel',f'DIM {n}',points=[[x+2,y+14],[x+22,y+14]],text_height=3,text_width=2.4)
    for c,(a,n) in zip((6,7),(('o','ORDINATE'),('r','HORIZON'))):
        x=X(c); s.dim_setup('n',a); k.do('mdp',P(x+(20 if a=='o' else 12),y+7),P(x+(20 if a=='o' else 12),y+21)); k.note(f'dimension, Notch ends, {n.capitalize()}, upright',f'DIM {n}',points=[[x+(20 if a=='o' else 12),y+7],[x+(20 if a=='o' else 12),y+21]],text_height=3,text_width=2.4)
    s.dim_setup('n','p')
def row3b(k):
    s=k.s; k.on(4); y=Y(3); x=X(8); k.do('db',P(x+4,y+8),P(x+16,y+16)); k.note('box measured by Boundary','BOUNDARY',corner=[x+4,y+8],opposite=[x+16,y+16])
    s.keys('mb'); time.sleep(.3); print(text()[:1]); s.win(P(x+2,y+6),P(x+18,y+18)); time.sleep(.5); print(text()[:1]); s.home(); k.note('two dimensions made by Boundary','BOUNDARY',window=[[x+2,y+6],[x+18,y+18]])
    x=X(9); k.do('mc',P(x+3,y+14)); k.note('coordinate label','COORDINATE',at=[x+3,y+14])
def row2e(k):
    s=k.s; k.layer=LAYERS[2]; y=Y(2); x=X(9); s.home(); s.keys('es'); s.win(P(x-2,y+20),P(x+3,y+36)); time.sleep(.3)
    for key in 'xy': s.key(key); time.sleep(.2); s.type('.7\n'); time.sleep(.2)
    print(text()[:5]); s.key('o'); time.sleep(.4); s.xy(P(x+1,y+7)); time.sleep(.5); s.home(); s.keys('iu'); s.home()
    k.note('scan-line picture (Import SPCX of a 64 x 48 dot, two-colour PCX), moved from 0,0 and scaled by 0.7 about its lower left corner','PICTURE',lower_left=[x+1,y+7],scale=.7,made_from='HOUSE.PCX')
def row4(k):
    s=k.s; k.on(5); y=Y(4)
    for c,(q,n) in enumerate((('l','LINE'),('s','SLANT'),('h','HORIZONTAL'),('v','VERTICAL'),('f','FLEX'))):
        x=X(c); k.do('l'+q,P(x+3,y+9),P(x+20,y+20)); k.note(f'leader, {n.lower()}',f'LEADER {n[:5]}',tip=[x+3,y+9],end=[x+20,y+20])
    x=X(5); s.home(); s.keys('lb'); time.sleep(.3); s.type('4\n'); time.sleep(.3); s.xy(P(x+3,y+9),P(x+17,y+18)); time.sleep(.3); s.home(); k.note('leader, balloon','BALLOON',radius=4,tip=[x+3,y+9],centre=[x+17,y+18])
def row4b(k):
    s=k.s; k.on(5); y=Y(4)
    x=X(6); s.home(); s.keys('mr'); time.sleep(.3); s.key('p'); s.key('y'); time.sleep(.3); print(text()[:1]); s.xy(P(x+4,y+10),P(x+20,y+18)); time.sleep(.3); s.home(); k.note('radius, Parallel','RADIUS',centre=[x+4,y+10],edge=[x+20,y+18])
    x=X(7); s.home(); s.keys('mi'); time.sleep(.3); s.key('p'); s.key('y'); time.sleep(.3); print(text()[:1]); s.xy(P(x+3,y+10),P(x+21,y+18)); time.sleep(.3); s.home(); k.note('diameter, Parallel','DIAMETER',points=[[x+3,y+10],[x+21,y+18]])
    x=X(8); k.do('ma',P(x+6,y+9),P(x+6,y+21),P(x+18,y+9)); k.note('angle','ANGLE',centre=[x+6,y+9],p1=[x+6,y+21],p2=[x+18,y+9])
    arrow_(k,9,4,'h','HALF')
def row5(k):
    s=k.s; k.on(6); y=Y(5)
    for i,n in enumerate(STYLES):
        c,r=divmod(i,3); x=X(c); yy=y+21-6.5*r; s.style(n); k.style=n; k.do('dl',P(x+1,yy),P(x+23,yy)); k.note('line',n,start=[x+1,yy],end=[x+23,yy])
def row5b(k):
    s=k.s; k.on(6); y=Y(5); s.style('SOLID'); k.style='SOLID'
    for c,(q,n) in zip((5,6,7,8),(('n','None'),('s','Slim'),('t','Thick'),('f','Fat'))):
        x=X(c); s.style(thick=q); k.width=n
        if n=='None': s.fill('BW50%'); k.fill='BW50%'
        k.do('db',P(x+3,y+8),P(x+20,y+21)); k.note('box','WIDTH '+n.upper(),corner=[x+3,y+8],opposite=[x+20,y+21])
        if n=='None': s.fill(None); k.fill='none'
    s.style(thick='s'); k.width='Slim'
    x=X(9); k.do('dl',P(x+2,y+8),P(x+21,y+22)); k.note('line under the see-through box','SEE THRU',start=[x+2,y+8],end=[x+21,y+22])
    s.fill('BW25%',seethru=True); k.fill='BW25% SeeThru'; k.do('db',P(x+4,y+9),P(x+19,y+21)); k.note('box, see-through fill over a line','SEE THRU',corner=[x+4,y+9],opposite=[x+19,y+21]); s.fill('SOLID',seethru=False); s.fill(None); k.fill='none'
def row6(k):
    s=k.s; k.on(7)
    for i,n in enumerate(HATCHES):
        x=round(4+13.2*i,2); s.hatch(n); k.fill='hatch '+n; k.do('db',P(x+1,8),P(x+12,24)); k.note('box',n.upper()[:7],corner=[round(x+1,2),8],opposite=[round(x+12,2),24])
def row6b(k):
    s=k.s; k.on(8)
    for i,n in enumerate(FILLS):
        x=round(4+13.2*(i+13),2); s.fill(n); k.fill=n+' Opaque'; k.do('db',P(x+1,8),P(x+12,24)); k.note('box',n,corner=[round(x+1,2),8],opposite=[round(x+12,2),24])
    s.fill(None); k.fill='none'
def row7(k):
    s=k.s; k.on(10); k.do('dl',P(X(4)+1,Y(5)+8),P(X(4)+23,Y(5)+8)); k.note('line on a layer that is then made invisible','HIDDEN LAYER',start=[X(4)+1,Y(5)+8],end=[X(4)+23,Y(5)+8],visible=False)
    k.on(11); k.do('db','266,186','269,189'); k.note('small box in the upper right corner, on a layer that is then protected','PROTECTED',corner=[266,186],opposite=[269,189],protected=True)
    s.layer(10,visible=False); s.layer(11,protect=True); s.layer(1)
def row5a(k):
    s=k.s; k.on(6); y=Y(5)
    for i in (11,12,13):
        n=STYLES[i]; c,r=divmod(i,3); x=X(c); yy=y+21-6.5*r; s.style(n); k.style=n; k.do('dl',P(x+1,yy),P(x+23,yy)); k.note('line',n,start=[x+1,yy],end=[x+23,yy])
    k.style='SOLID'
def scale(k,name=''):
    s=k.s; s.home(); s.keys('ia'); s.still(.3); s.home(); print('   Image All after',name,[t[0] for t in words(None,(470,450,640,470))])
def angle(k):
    y=Y(4); x=X(8); k.do('ma',P(x+6,y+9),P(x+6,y+21),P(x+18,y+9)); k.note('angle','ANGLE',centre=[x+6,y+9],p1=[x+6,y+21],p2=[x+18,y+9])
def radius(k):
    s=k.s; y=Y(4); x=X(6); s.home(); s.keys('mr'); time.sleep(.3); s.key('p'); s.key('y'); time.sleep(.3); s.xy(P(x+4,y+10),P(x+20,y+18)); time.sleep(.3); s.home(); k.note('radius, Parallel','RADIUS',centre=[x+4,y+10],edge=[x+20,y+18])
def diameter(k):
    s=k.s; y=Y(4); x=X(7); s.home(); s.keys('mi'); time.sleep(.3); s.key('p'); s.key('y'); time.sleep(.3); s.xy(P(x+3,y+10),P(x+21,y+18)); time.sleep(.3); s.home(); k.note('diameter, Parallel','DIAMETER',points=[[x+3,y+10],[x+21,y+18]])
def save(k):
    s=k.s; s.home(); s.keys('fs'); time.sleep(.5); s.key('o'); time.sleep(.6)
    if s.window(): s.key('y'); time.sleep(.8)
    s.home()
def angle2(k):
    y=Y(4); x=X(8); k.do('ma',P(x+6,y+9),P(x+4,y+21),P(x+20,y+13)); k.note('angle','ANGLE',centre=[x+6,y+9],p1=[x+4,y+21],p2=[x+20,y+13])
def balloon(k):
    s=k.s; k.on(5); y=Y(4); x=X(5); s.home(); s.keys('lb'); time.sleep(.3); s.type('4\n'); time.sleep(.3); s.xy(P(x+3,y+9),P(x+17,y+18)); time.sleep(.3); s.home(); k.note('leader, balloon (the program leaves it out when it saves)','BALLOON',radius=4,tip=[x+3,y+9],centre=[x+17,y+18])
def half(k): arrow_(k,9,4,'h','HALF')
def styles1(k):
    s=k.s; k.on(6); y=Y(5)
    for i,n in enumerate(STYLES[:11]):
        c,r=divmod(i,3); x=X(c); yy=y+21-6.5*r; s.style(n); k.style=n; k.do('dl',P(x+1,yy),P(x+23,yy)); k.note('line',n,start=[x+1,yy],end=[x+23,yy])
def tidy(k):
    'keeps the last note of each object in objects.jsonl (some were asked for twice), the first note of all is kept in objects-all.jsonl'
    import shutil; shutil.copy(D+'/objects.jsonl',D+'/objects-all.jsonl')
    d={}
    for l in open(D+'/objects.jsonl'):
        o=json.loads(l); d[o['label'],o['layer'],o['kind']]=o
    open(D+'/objects.jsonl','w').write(''.join(json.dumps(o)+'\n' for o in d.values())); print(len(d),'objects')
def label(k,x,y,t):
    s=k.s; x,y=round(x,2),round(y,2)
    if (x,y) in k.done: return
    s.home()
    for c in 'dtp': s.key(c); time.sleep(.22)
    s.type(f'{x},{y}\n'); time.sleep(.3); s.type(t+'\n'); time.sleep(.3); s.key('Escape'); time.sleep(.25); s.key('Escape'); time.sleep(.1); k.done.add((x,y)); k.note('label',f'label of {t}',at=[round(x,2),round(y,2)],text=t,height=k.size[0],width=k.size[1])
def labels(k,rows,names):
    s=k.s; k.on(9); k.size=(2.5,2); s.text_setup(2.5,2,0,1,'l','1')
    for r in rows:
        for c,n in enumerate(names[r]):
            if n: label(k,X(c)+1,Y(r)+1.5,n)
ROWN=[['LINE','BOX','CIRCLE RADIUS','CIRCLE DIAM','CIRCLE 3 PTS','ELLIPSE','ARC','ARC CALC','ARC TANGENT','POLYGON 6'],
 ['BEZIER','COMPLEX LINE','SPLINE','FREEHAND','TAPE','PARAM','MARK','ARROW NOTCH','ARROW DELTA','ARROW WIRE'],
 ['TEXT LEFT','TEXT CENTER','TEXT RIGHT','TEXT FIT','TEXT 30 DEG','TEXT FONT 2','SYMBOL PARTS','SYMBOL X1','SYMBOL X1.5','PICTURE'],
 ['DIM NOTCH','DIM DELTA','DIM WIRE','DIM HALF','DIM SLASH','DIM MSG','DIM ORDINATE','DIM HORIZON','BOUNDARY','COORDINATE'],
 ['LEADER LINE','LEADER SLANT','LEADER HORIZ','LEADER VERTI','LEADER FLEX','BALLOON','RADIUS','DIAMETER','ANGLE','ARROW HALF'],
 [None]*5+['WIDTH NONE','WIDTH SLIM','WIDTH THICK','WIDTH FAT','SEE THRU']]
def labA(k): labels(k,(0,1,2),ROWN)
def labB(k): labels(k,(3,4,5),ROWN)
def labC(k):
    s=k.s; k.on(9); k.size=(2,1.6); s.text_setup(2,1.6,0,1,'l','1'); y=Y(5)
    for i,n in enumerate(STYLES):
        c,r=divmod(i,3); label(k,X(c)+1,y+21-6.5*r+.8,n)
    label(k,X(4)+1,y+8.8,'HIDDEN LAYER'); label(k,246,186.5,'PROTECTED')
def labD(k):
    s=k.s; k.on(9); k.size=(2,1.6); s.text_setup(2,1.6,0,1,'l','1')
    for i,n in enumerate([h.upper()[:7] for h in HATCHES]+FILLS): label(k,4+13.2*i+1,4.8,n)
    s.layer(1); k.on(1)

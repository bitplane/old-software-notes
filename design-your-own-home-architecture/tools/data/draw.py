# The drawings. Positions are stored drawing pixels (h across, v down); screen x = 133+2h, y = 60+v.
def X(h): return 133+2*h
def Y(v): return 60+v
def P(h,v): return f"{X(h)} {Y(v)}"
TOOL = dict(arrow=44, line=56, wall=68, rect=80, rrect=92, oval=104, arc=116, poly=128, free=140, stud=152, dim=164, text=176)
PEN = {1:193, 2:197, 3:201, 4:207, 5:214}
COL = dict(zip('black dkgray brown purple blue dkgreen orange red pink yellow green cyan lilac peri ltgray white'.split(), range(16)))
def tool(n): return [f"c 63 {TOOL[n]}", "w 1"]
def pen(i): return [f"c 60 {PEN[i]}", "w 1"]
def col(n): return [f"c {322+18*COL[n]} 198", "w 2"]
def pat(i): return [f"c {322+18*i} 209", "w 2"]
def setup(t, p=1, c='white'): return tool('arrow') + pen(p) + col(c) + tool(t)
def drag(h1,v1,h2,v2): return [f"d {P(h1,v1)} {P(h2,v2)}", "w 3"]
def click(h,v): return [f"c {P(h,v)}", "w 2"]
def sel(h,v): return tool('arrow') + click(h,v)
def unsel(): return ['c 600 66', 'w 2']
EDIT = dict(undo=36,cut=48,copy=60,paste=72,clear=84,all=96,lock=108,unlock=120,group=132,ungroup=144,info=156)
ADJ = dict(top=36,bottom=48,align=60,rotl=72,rotr=84,fliph=96,flipv=108)
def menu(x,ix,y,wait=5): return [f"p {x} 23","w 2",f"r {ix} {y}",f"w {wait}"]
def edit(n): return menu(195,240,EDIT[n])
def adj(n): return menu(285,320,ADJ[n])
def opt(y,wait=8): return menu(605,450,y,wait)
def obj(k, cx, cy, more=False):
    n = dict(bath=1,doors=2,windows=3,stairs=4,elec=5,other=6)[k]
    return [f"oa {n}","w 12"] + (["c 170 178","w 8"] if more else []) + [f"c {[123,238,353,470,585][cx]} {[71,106,141][cy]}","w 10"]
def line(h1=20,v1=30,h2=100,v2=30,p=1): return setup('line',p)+drag(h1,v1,h2,v2)
def wall(h1=20,v1=30,h2=100,v2=30,p=3): return setup('wall',p)+drag(h1,v1,h2,v2)
def rect(h1=20,v1=30,h2=100,v2=70,p=1,c='white',t='rect'): return setup(t,p,c)+drag(h1,v1,h2,v2)
def text(s='room a',h=30,v=40,c='black'): return setup('text',1,c)+click(h,v)+[f"t {s}","w 4"]+tool('arrow')+["w 2"]
def fontbox(*clicks):
    s=["oa f","w 30"]
    for x,y in [(120,137),(180,92),(367,138),*clicks]: s+=[f"c {x} {y}","w 2"]
    return s+["c 542 187","w 12"]
def poly(pts):
    s=setup('poly')
    for p in pts[:-1]: s+=click(*p)
    return s+[f"dc {P(*pts[-1])}","w 4"]
def free(pts):
    s=setup('free')+[f"p {P(*pts[0])}","w 1"]
    for p in pts[1:]: s+=[f"m {P(*p)}","w 1"]
    return s+[f"r {P(*pts[-1])}","w 3"]
PENTA=[(20,40),(60,20),(110,35),(90,80),(30,75)]
D={}
D['LINE']=line()
D['LINE.MOVED']=line(20,50,100,50)
D['LINE.DIAG']=line(20,30,100,70)
D['LINE.W3']=line(p=3)
D['LINE.W5']=line(p=5)
D['LINE.RED']=line()+sel(60,30)+col('red')
D['WALL']=wall()
D['WALL.W5']=wall(p=5)
D['WALL.CORNER']=wall()+tool('wall')+drag(100,30,100,80)
D['RECT']=rect()
D['RECT.RED']=rect(c='red')
D['RECT.BRICK']=setup('rect')+pat(0)+tool('rect')+drag(20,30,100,70)
D['RECT.PAT4']=setup('rect')+pat(4)+tool('rect')+drag(20,30,100,70)
D['RECT.TRN']=rect()+sel(60,50)+['c 632 194','w 4']
D['RECT.W5']=rect(p=5)
D['RRECT']=rect(t='rrect')
D['OVAL']=rect(t='oval')
D['CIRCLE']=rect(20,30,60,64,t='oval')
D['ARC']=setup('arc')+drag(20,30,100,70)
D['ARC.REV']=setup('arc')+drag(100,70,20,30)
D['ARC.UP']=setup('arc')+drag(20,70,100,30)
D['ARC.DOWN']=setup('arc')+drag(100,30,20,70)
D['POLY']=poly(PENTA)
D['FREE']=free([(30,40),(50,25),(80,30),(100,55),(75,80),(45,70),(32,55)])
D['STUD']=setup('stud')+drag(20,40,100,40)
D['STUD.BLACK']=setup('stud',c='black')+drag(20,40,100,40)
D['DIM']=setup('dim',c='black')+drag(20,50,100,50)
D['DIM.LONG']=setup('dim',c='black')+drag(20,50,140,50)
D['DIM.V']=setup('dim',c='black')+drag(50,20,50,90)
D['DOOR']=obj('doors',0,2)
D['DOOR.FLIPH']=obj('doors',0,2)+adj('fliph')
D['DOOR.FLIPV']=obj('doors',0,2)+adj('flipv')
D['DOOR.ROTR']=obj('doors',0,2)+adj('rotr')
D['DOOR.ROTL']=obj('doors',0,2)+adj('rotl')
D['DOOR.RED']=obj('doors',0,2)+col('red')
D['DOOR.UNGRP']=obj('doors',0,2)+edit('ungroup')
D['WINDOW']=obj('windows',1,0)
D['STAIRS']=obj('stairs',0,0)
D['BATH']=obj('bath',0,1)
D['ELEC']=obj('elec',0,1)
D['OTHER']=obj('other',0,1)
D['OTHER.MORE']=obj('other',0,0,more=True)
TWO=rect(20,30,80,70,c='red')+tool('arrow')+unsel()+rect(60,50,120,90,c='blue')
D['TWO']=TWO
D['TWO.BACK']=TWO+sel(100,80)+adj('bottom')
D['TWO.GRP']=TWO+tool('arrow')+edit('all')+edit('group')
D['TWO.LOCK']=TWO+sel(30,40)+edit('lock')
D['TWO.CLEAR']=TWO+sel(100,80)+edit('clear')
D['TWO.PASTE']=TWO+sel(100,80)+edit('copy')+edit('paste')
D['TWO.SWAP']=TWO+tool('arrow')+unsel()+['c 238 206','w 2','d 448 198 394 198','w 6']
D['TEXT']=text()
D['TEXT.B']=text('room b')
D['TEXT.RED']=text()+col('red')
D['TEXT.LONG']=text('the quick brown fox jumps over the lazy dog 0123456789',h=5)
D['TEXT.TWO']=setup('text',1,'black')+click(30,40)+['t line one','w 3','k Return','w 2','t line two','w 4']+tool('arrow')
D['TEXT.BOLD']=text()+fontbox((120,148))
D['TEXT.ITAL']=text()+fontbox((120,159))
D['TEXT.UNDER']=text()+fontbox((120,170))
D['TEXT.16']=text()+fontbox((367,149))
D['TEXT.TIMES']=text()+fontbox((180,102))

def scale(*clicks):
    s=opt(108,14)
    for x,y in clicks: s+=[f"c {x} {y}","w 3"]
    return s+["c 157 179","w 14"]
BASE=rect()+tool('arrow')+unsel()
D['SCALE18']=BASE+scale((280,98))
D['SCALE1']=BASE+scale((474,108))
D['METRIC']=BASE+scale((417,63))
D['SCALE18.R']=BASE+scale((237,155),(280,98))
def grid(*clicks):
    s=opt(120,14)
    for x,y in clicks: s+=[f"c {x} {y}","w 3"]
    return s+["c 215 174","w 12"]
D['GRID']=rect()+grid((208,94),(257,133))
D['GRID2']=rect()+grid((398,84),(257,133))
def size(w,h): return opt(132,14)+["k Backspace / Delete",f"t {w}","w 1","k Tab","w 1",f"t {h}","w 1","s sizebox","c 258 140","w 14"]
D['PAGES']=rect()+size(3,2)
D['FAR']=size(8,8)+["d 170 176 640 176","w 10","d 649 64 649 162","w 10","s far0"]+setup('rect')+["d 178 90 338 130","w 4"]
D['ROTR.EDGE']=line(2,4,62,4)+tool('arrow')+adj('rotr')
D['KEY.A']=["t a","w 10"]
def put(sym,h,v): return sym+["d 389 119 %d %d"%(X(h),Y(v)),"w 5"]+unsel()
H=wall(30,15,210,15,4)+tool('wall')+drag(210,15,210,95)+drag(210,95,30,95)+drag(30,95,30,15)+drag(130,15,130,95)+tool('arrow')+unsel()
H+=put(obj('doors',0,2),80,83)+put(obj('windows',1,0),80,15)+put(obj('bath',0,1),170,30)+put(obj('stairs',0,0),170,78)
H+=setup('dim',c='black')+drag(30,106,210,106)+tool('arrow')+unsel()+text('kitchen',50,45)+unsel()+text('bath',150,55)+unsel()
H+=rect(45,55,75,70,c='white',t='oval')+tool('arrow')+unsel()+setup('rect')+pat(0)+tool('rect')+drag(100,62,122,88)+tool('arrow')+unsel()
D['HOUSE']=H
M=setup('rect')
for j in range(13):
    for i in range(16): M+=[f"d {P(10+15*i,5+8*j)} {P(20+15*i,11+8*j)}","w 1"]
D['MANY']=M+["w 20"]
AFTER={'MANY':['w 60']}

D['DOOR.TWICE']=put(obj('doors',0,2),50,59)+obj('doors',0,2)
D['STUD.16']=opt(144,14)+["c 124 84","w 3","c 195 193","w 12"]+D['STUD']
D['TEXT.ACCENT']=setup('text',1,'black')+click(30,40)+['t caf',"w 2","kd Option / Solid Apple","k e  E","ku Option / Solid Apple","w 2","k e  E","w 4"]+tool('arrow')+["w 2"]
D['DIM.CM']=scale((417,63))+setup('dim',c='black')+drag(20,50,100,50)

D['GRID2']=rect()+grid((398,84),(257,133))

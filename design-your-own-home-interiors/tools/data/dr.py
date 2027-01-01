# dr.py NAME... : print the steps that make and save those drawings. Coordinates are pixels of the 704x231 snapshot.
import sys
def menu(x,y,ix): return [f"p {x} 23","w 2",f"r {ix} {y}","w 4"]
def fm(y): return menu(120,y,150)
def em(y): return menu(195,y,200)
def am(y): return menu(285,y,330)
def om(y): return menu(605,y,520)
def tm(y): return menu(383,y,420)
CMD="Command / Open Apple"
def new(w=15,d=12,h=7,wi=0,di=0,hi=0,ok=True):
    s=["oa n","w 8","c 360 137","w 8"]
    if True:   # the boxes start with the last room's figures: always type them
        v=[w,wi,d,di,h,hi]
        for i,x in enumerate(v):
            s+=[f"t {x}"]+(["k Tab"] if i<5 else [])
    return s+["k Return","w 8"]
def save(n): return fm(84)+["w 8",f"t {n}","w 1","k Return","w 14",f"s {n}"]
UNSEL=["c 140 180","w 3"]
CEN=(366,124)
def key(c): return [f"t {c}","w 8"]
def drag(x1,y1,x2,y2,w=5): return [f"d {x1} {y1} {x2} {y2}",f"w {w}"]
def at(x,y): return drag(366,124,x,y)
def pal(room,page,i):
    s=[f"oa {room}","w 14"]+["c 200 179","w 16"]*page
    return s+[f"c {122+116*(i%5)} {70+35*(i//5)}","w 8"]
G=[(170,75),(290,75),(450,75),(560,75),(170,160),(290,160),(450,160),(560,160)]
D={}
def add(n,steps,desc,pair="-"): D[n]=(steps,desc,pair)

# rooms
add('BASE',new(),'default room 15 x 12 x 7 ft, nothing else (the base of the pairs below; like ROOM1)')
add('ROOM.D13',new(d=13),'room 15 x 13 x 7 ft','BASE: depth')
add('ROOM.H8',new(h=8),'room 15 x 12 x 8 ft','BASE: height')
add('ROOM.W15IN6',new(wi=6),'room 15 ft 6 in x 12 x 7 ft','BASE: width by 6 inches')
add('ROOM.MAX',new(32,22,10),'largest room, 32 x 22 x 10 ft','BASE: size')
add('ROOM.MIN',new(4,4,4),'smallest room, 4 x 4 x 4 ft','BASE: size')
add('ROOM.TRI',["oa n","w 8","c 360 137","w 8","c 355 178","w 14","c 49 56","w 2","d 200 100 400 100","w 3","d 400 100 300 170","w 3","d 300 170 200 100","w 3","c 122 43","w 10","t 7","w 2","k Return","w 10"],'custom room, a triangle of three walls')

# one piece and pairs that differ in one thing
A=new()+key('a')
add('CHAIR',A+UNSEL,'one armchair (key A) where the program puts it, the middle','BASE: one piece')
add('CHAIR.RIGHT',A+at(446,124)+UNSEL,'the chair dragged 80 picture pixels (40 sheet pixels) right','CHAIR: x')
add('CHAIR.DOWN',A+at(366,154)+UNSEL,'the chair dragged 30 pixels down','CHAIR: y')
add('CHAIR.ROTL',A+am(60)+["w 4"]+UNSEL,'Adjust > Rotate Left','CHAIR: rotation')
add('CHAIR.ROTR',A+am(72)+["w 4"]+UNSEL,'Adjust > Rotate Right','CHAIR: rotation')
add('CHAIR.FLIPH',A+am(84)+["w 4"]+UNSEL,'Adjust > Flip Horizontal','CHAIR: mirrored')
add('CHAIR.FLIPV',A+am(96)+["w 4"]+UNSEL,'Adjust > Flip Vertical','CHAIR: mirrored')
add('CHAIR.UP12',A+["c 63 78","w 2"]*12+UNSEL,'Hgt up arrow 12 times: 12 inches off the floor','CHAIR: height above floor')
add('CHAIR.LOCK',A+em(108)+["w 4"]+UNSEL,'Edit > Lock','CHAIR: locked')
add('CHAIR.45',new()+pal(1,0,1)+UNSEL,'Objects > Living, page 1, second picture: the armchair drawn at 45 degrees','CHAIR: the 45 degree piece')
TWO=new()+key('a')+at(230,124)+key('a')+at(500,124)
add('CHAIR.TWO',TWO+UNSEL,'two armchairs, left and right; the right one placed last','CHAIR: a second piece')
add('CHAIR.CUT',TWO+["c 500 124","w 3"]+em(48)+["w 4"]+UNSEL,'two armchairs, then the right one cut','CHAIR.TWO: one deleted')
add('CHAIR.PASTE',new()+key('a')+at(230,75)+em(60)+["w 3"]+em(72)+["w 6"]+UNSEL,'one armchair moved up left, Edit > Copy, Edit > Paste','CHAIR.TWO: made by copy')
TAB=new()+key('a')+at(230,124)+key('e')+at(500,124)
add('CHAIR.TABLE',TAB+UNSEL,'armchair (left) and end table (key E, right)','CHAIR.TWO: another piece')
add('F.TABLE',TAB+om(48)+["w 14","c 130 160","w 3"],'CHAIR.TABLE with the finishing tools on, nothing selected','CHAIR.TABLE: finished mode')
add('F.GROUP',TAB+om(48)+["w 14"]+em(96)+["w 4"]+em(132)+["w 6","c 130 160","w 3"],'the same, Select All then Group (only offered with the finishing tools)','F.TABLE: grouped')
OV=new()+key('a')+at(340,124)+key('t')+at(390,134)
add('OVER',OV+UNSEL,'armchair, then a dining table (key T) overlapping it, table in front','-')
add('OVER.TOP',OV+["c 318 118","w 3"]+am(36)+["w 4"]+UNSEL,'the same, chair selected and Move To Top','OVER: stacking order')
add('OVER.BOTTOM',OV+am(48)+["w 4"]+UNSEL,'the same as OVER with the table (selected) sent to the bottom','OVER: stacking order')

# every letter key, in alphabetical order, several to a file
for nm,ks in (('AG','abcdefg'),('HN','hijklmn'),('OT','opqrst'),('UZ','uvwxyz')):
    s=new()
    # the thin pieces have to be taken hold of on a drawn pixel, not at (366,124)
    grab={'d':(366,126),'m':(366,126),'n':(366,122),'p':(366,126),'q':(366,126),'w':(366,126),'x':(366,126)}
    for k,(x,y) in zip(ks,G):
        gx,gy=grab.get(k,CEN); s+=key(k)+drag(gx,gy,x+gx-366,y+gy-124)
    add('KEYS.'+nm,s+UNSEL,f'letter keys {ks[0].upper()} to {ks[-1].upper()}, placed in that order in two rows left to right (last placed is front-most)')
# palette pieces (page and position counted from 1 in the README)
def pals(n,room,roomname,picks,what):
    s=new()
    for (pg,i),(x,y) in zip(picks,G): s+=pal(room,pg,i)+at(x,y)
    where=', '.join(f'page {p+1} no. {i+1}' for p,i in picks)
    add(n,s+UNSEL,f'Objects > {roomname}: {where} ({what}), placed in that order')
pals('PAL.LIVING',1,'Living',[(0,10),(0,11),(0,14),(0,6),(1,5),(1,2)],'two pianos, long sofa, round piece, box with a disc, blue unit')
pals('PAL.DINING',2,'Dining',[(0,0),(0,8),(0,12),(0,14),(1,0),(0,10)],'sideboard, flowers, round table, long oval table, oval at 45 degrees, cabinet')
pals('PAL.BATH',3,'Bath',[(0,0),(0,4),(1,5),(1,6),(0,14),(0,7)],'tub, shower, two toilets, vanity basin, towel rail')
pals('PAL.KITCHEN',4,'Kitchen',[(1,5),(1,6),(1,3),(0,10),(0,0),(1,0)],'two hobs, sink unit, counters')
pals('PAL.BEDROOM',5,'Bedroom',[(0,0),(0,1),(0,2),(1,0),(0,12)],'beds, one at 45 degrees, chest')
pals('PAL.OTHER',6,'Other',[(0,0),(0,14),(1,0),(1,1),(1,13),(2,4),(3,0)],'trolley, ring, plants, rails')

# the four side views, saved while showing them
V=new()+key('f')+at(366,88)+key('a')+at(262,124)+key('w')+drag(366,126,460,142)+UNSEL
def view(x,y): return [f"c {x} {y}","w 12"]
FRONT=view(64,211)
add('V.PLAN',V,'fireplace (F) by the top wall, armchair left, window (W) right of the middle; plan view')
add('V.FRONT',V+FRONT,'the same saved while showing the view from the bottom edge (bottom triangle)','V.PLAN: view')
add('V.BACK',V+view(64,196),'saved in the view from the top edge (top triangle)','V.FRONT: view')
add('V.LEFT',V+view(49,204),'saved in the view from the left edge','V.FRONT: view')
add('V.RIGHT',V+view(79,204),'saved in the view from the right edge','V.FRONT: view')

# scale: the program starts at 1/4" = 1'
def scale(rescale): return om(84)+["w 10","c 186 86","w 3"]+(["c 219 136","w 3"] if rescale else [])+["s _scale","c 247 158","w 12"]
add('SCALE18',A+UNSEL+scale(False),'CHAIR, then Options > Scale 1/8" = 1\', Rescale Objects off','CHAIR: scale only')
add('SCALE18.RESCALE',A+UNSEL+scale(True),'the same with Rescale Objects on','SCALE18: rescaled')
# finishing tools
TY={n:47+12*i for i,n in enumerate(['arrow','line','dline','rect','rrect','oval','arc','poly','free','text'])}
def tool(n): return [f"c 63 {TY[n]}","w 2"]
def colour(i): return [f"c {322+18*i} 194","w 2"]
def pattern(i): return [f"c {322+18*i} 209","w 2"]
def width(i): return [f"c 58 {[194,198,203,208,213][i]}","w 2"]
def ink(i): return [f"kd {CMD}"]+colour(i)+[f"ku {CMD}"]
RESET=tool('arrow')+width(0)+ink(0)+colour(15)
def fin(*p,then=[],pre=[]):
    s=new()+pre+om(48)+["w 14"]+RESET
    for q in p: s+=q
    return s+tool('arrow')+["w 2"]+then+["c 130 160","w 3"]
L=(150,60,350,80); R=(150,55,270,80)
add('F.BASE',fin(),'finishing tools on the default room, nothing added','BASE: finished mode')
add('F.LINE',fin(tool('line'),drag(*L)),'one thin black line, 150,60 to 350,80 on the screen','F.BASE: a line')
add('F.LINE.W5',fin(width(4),tool('line'),drag(*L)),'widest line width','F.LINE: width')
add('F.LINE.W3',fin(width(2),tool('line'),drag(*L)),'third line width','F.LINE: width')
add('F.LINE.RED',fin(ink(7),tool('line'),drag(*L)),'Open-Apple-click on red before drawing: the pen colour','F.LINE: pen colour')
add('F.DLINE',fin(tool('dline'),drag(*L)),'wall (double line) tool, thinnest','F.LINE: double line')
add('F.DLINE.W5',fin(width(4),tool('dline'),drag(*L)),'double line, widest','F.DLINE: width')
add('F.RECT',fin(tool('rect'),drag(*R)),'rectangle, black frame, white fill, 150,55 to 270,80','F.BASE: a rectangle')
add('F.RECT.BLUE',fin(colour(4),tool('rect'),drag(*R)),'blue fill','F.RECT: fill colour')
add('F.RECT.PAT3',fin(pattern(2),tool('rect'),drag(*R)),'third pattern of the lower row','F.RECT: pattern')
add('F.RECT.PAT10',fin(pattern(9),tool('rect'),drag(*R)),'tenth pattern of the lower row','F.RECT.PAT3: pattern')
add('F.RECT.W5',fin(width(4),tool('rect'),drag(*R)),'widest frame','F.RECT: width')
add('F.RECT.TRN',fin(["c 632 194","w 2"],tool('rect'),drag(*R)),'Trn chosen first: outline only','F.RECT: no fill')
add('F.RRECT',fin(tool('rrect'),drag(*R)),'rounded rectangle on the same corners','F.RECT: shape')
add('F.OVAL',fin(tool('oval'),drag(*R)),'oval on the same corners','F.RECT: shape')
add('F.ARC',fin(tool('arc'),drag(150,55,270,80)),'arc dragged from top left to bottom right','F.RECT: shape')
add('F.ARC.REV',fin(tool('arc'),drag(270,80,150,55)),'the arc dragged the other way, same two corners','F.ARC: direction')
add('F.ARC.UP',fin(tool('arc'),drag(150,80,270,55)),'arc dragged from bottom left to top right','F.ARC: direction')
def clicks(*pts):
    s=[]
    for x,y in pts[:-1]: s+=[f"c {x} {y}","w 4"]
    x,y=pts[-1]; return s+[f"dq {x} {y}","w 8"]
P5=[tool('poly'),clicks((150,60),(230,55),(270,70),(220,82),(160,77))]
add('F.POLY3',fin(tool('poly'),clicks((150,60),(270,60),(200,82))),'polygon of three corners, the program closes it','F.BASE: polygon')
add('F.POLY5',fin(*P5),'polygon of five corners','F.POLY3: two more corners')
add('F.FREE',fin(tool('free'),["p 150 60","w 0.3","m 200 55","m 260 70","m 230 82","m 170 78","r 155 64","w 6"]),'freehand shape through five points, closed by the program','F.POLY5: freehand')
add('F.POLY5.ROTR',fin(*P5,then=am(72)+["w 4"]),'F.POLY5 then Rotate Right','F.POLY5: rotated')
add('F.POLY5.FLIPH',fin(*P5,then=am(84)+["w 4"]),'F.POLY5 then Flip Horizontal','F.POLY5: mirrored')
TW=[colour(7),tool('rect'),drag(150,55,240,75),colour(4),tool('rect'),drag(200,65,300,85)]
add('F.TWO',fin(*TW),'red rectangle, then a blue one over its corner','F.RECT: two shapes')
add('F.TWO.TOP',fin(*TW,then=["c 130 160","w 3","c 170 60","w 3"]+am(36)+["w 4"]),'the red one selected and moved to the top','F.TWO: order')
add('F.TWO.GROUP',fin(*TW,then=em(96)+["w 4"]+em(132)+["w 4"]),'Select All, Group','F.TWO: grouped')
def text(t,x=150,y=65,col=0): return colour(col)+tool('text')+[f"c {x} {y}","w 4",f"t {t}","w 3"]
add('F.TEXT',fin(text('ABC')),'text ABC in black at 150,65, the font the program starts with','F.BASE: text')
add('F.TEXT.RED',fin(text('ABC',col=7)),'the same in red','F.TEXT: colour')
add('F.TEXT.MOVED',fin(text('ABC',x=250)),'the same 100 picture pixels to the right','F.TEXT: position')
add('F.TEXT.LONG',fin(text('THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789',130,60)),'55 characters in one line','F.TEXT: length')
add('F.TEXT.2LINES',fin(text('FIRST'),["k Return","w 2","t second","w 3"]),'FIRST, Return, second','F.TEXT: two lines')
add('F.TEXT.PUNCT',fin(text("abc !?&%$ 'q' (x)",130,65)),"abc !?&%$ 'q' (x)",'F.TEXT: punctuation')
# fonts: Text > Choose Font
FY={'Courier':62,'Geneva':72,'Helvetica':82,'Shaston':92,'Times':102,'Venice':112}
SY={'plain':136,'bold':147,'italic':158,'underline':169,'outline':183,'shadow':193}

def font(name,size=0,*styles):
    out=tm(36)+["w 8",f"c 220 {FY[name]}","w 3",f"c 363 {137 if size==0 else 148}","w 3","c 119 136","w 2"]
    for st in styles: out+=[f"c 119 {SY[st]}","w 2"]
    return out+["w 3",f"s _font{name}{size}{len(styles)}","c 543 188","w 10"]
def styled(n,d,name,size=0,*styles): add(n,fin(font(name,size,*styles),text('ABC')),'ABC, '+d,'F.TEXT: '+('font' if not styles else 'style'))
styled('F.TEXT.TIMES','Times 8','Times')
styled('F.TEXT.HELV','Helvetica, second size in the list','Helvetica',1)
styled('F.TEXT.SHAS16','Shaston 16','Shaston',1)
styled('F.TEXT.BOLD','Shaston 8 bold','Shaston',0,'bold')
styled('F.TEXT.ITALIC','Shaston 8 italic','Shaston',0,'italic')
styled('F.TEXT.UNDERL','Shaston 8 underline','Shaston',0,'underline')
styled('F.TEXT.OUTLINE','Shaston 16 outline','Shaston',1,'outline')
styled('F.TEXT.SHADOW','Shaston 16 shadow','Shaston',1,'shadow')
# many pieces
M=new()+key('a')+at(230,75)+key('e')+at(500,75)+key('t')+at(230,160)+key('s')+at(500,160)
PA=em(96)+["w 4"]+em(60)+["w 4"]+em(72)+["w 25"]
add('MANY4',M+UNSEL,'armchair, end table, dining table, sofa in four places')
add('MANY64',M+PA*4+["w 20"]+UNSEL,'MANY4, then Select All, Copy, Paste four times: 64 pieces','MANY4: repeated')
if __name__=='__main__':
    out=[]; args=sys.argv[1:]; repl=args[:1]==['-r']; args=args[repl:]
    for n in args:
        s=save(n)
        if repl: s=s[:-2]+['c 283 132','w 14']+s[-1:]
        out+=D[n][0]+s
    print('\n'.join(out))

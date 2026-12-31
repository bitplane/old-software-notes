from mk import *
D={}
# house
D['BASE']=new()
D['HOUSE.W61']=new(w=61)
D['HOUSE.W60IN6']=new(wi=6)
D['HOUSE.D41']=new(d=41)
D['HOUSE.H20']=new(h=20)
D['HOUSE.MAX']=new(128,0,88,0,30,0)
D['HOUSE.MIN']=new(4,0,4,0,4,0)
# one apple and pairs
A=new()+put('Apple')
D['APPLE']=A+unsel()
D['APPLE.RIGHT']=new()+put('Apple',466,124)+unsel()
D['APPLE.DOWN']=new()+put('Apple',366,164)+unsel()
D['APPLE.AGE16']=A+["c 64 77","w 6"]+unsel()
D['APPLE.AGE0']=A+["d 64 145 64 162","w 6"]+unsel()
D['APPLE.AGE100']=A+["d 64 145 64 84","w 6"]+unsel()
D['APPLE.TWO']=new()+put('Apple',200,124)+put('Apple',530,124)+unsel()
D['APPLE.CUT']=new()+put('Apple',200,124)+put('Spirea',530,124)+["c 200 124","w 3"]+em(47)+unsel()
D['APPLE.PASTE']=new()+put('Apple',200,70)+em(59)+em(71)+unsel()
D['APPLE.LOCK']=A+em(119)+unsel()
D['APPLE.GROUP']=new()+put('Apple',200,124)+put('Spirea',530,124)+em(95)+em(143)+unsel()
D['APPLE.PAIR']=new()+put('Apple',200,124)+put('Spirea',530,124)+unsel()
D['OVER']=new()+put('Apple',340,124)+put('Holly',390,134)+unsel()
D['OVER.TOP']=new()+put('Apple',340,124)+put('Holly',390,134)+["c 310 118","w 3"]+am(35)+unsel()
# turn and mirror
J=new()+put('JapMaple')
D['MAPLE']=J+unsel()
D['MAPLE.FLIPH']=J+am(83)+unsel()
D['MAPLE.FLIPV']=J+am(95)+unsel()
D['MAPLE.ROTL']=J+am(59)+unsel()
D['MAPLE.ROTR']=J+am(71)+unsel()
P=new()+put('Porch',366,180)
D['PORCH.BASE']=P+unsel()
D['PORCH.ROTR']=P+am(71)+unsel()
# every object, palette by palette
G=[(150+110*c,66+52*r) for r in range(3) for c in range(5)]
for p,nm in enumerate(['YARD','SMALLTREES','LARGETREES','SMALLSHRUBS','LARGESHRUBS'],1):
    s=new()
    for n,(pp,i) in PAL.items():
        if pp==p: s+=put(n,*G[i])
    D['ALL.'+nm]=s+unsel()

# side views
def view(x,y): return [f"c {x} {y}","w 10"]
FRONT=view(64,211); BACK=view(64,196); LEFT=view(49,204); RIGHT=view(79,204)
V=new()+put('Apple',170,124)+unsel()
D['V.FRONT']=V+FRONT
D['V.BACK']=V+BACK
D['V.LEFT']=V+LEFT
D['V.RIGHT']=V+RIGHT
def slope(a,right): return om(95)+["w 3",f"t {a}","w 1"]+(["c 247 115","w 2"] if right else [])+["c 248 138","w 8"]
D['V.SLOPEL10']=V+FRONT+slope(10,False)
D['V.SLOPER10']=V+FRONT+slope(10,True)
D['V.SLOPEL30']=V+FRONT+slope(30,False)
D['V.NOSKY']=V+FRONT+om(83)+["w 8"]
D['V.DOOR']=V+FRONT+["k Esc"]+put('Door')+["d 366 124 390 194","w 5"]+unsel()
D['V.WINDOW']=V+FRONT+put('Window')+["d 366 124 390 194","w 5"]+unsel()

# scale, rulers
def scale(rescale): return om(107)+["w 10","c 184 84","w 2"]+(["c 217 135","w 3"] if rescale else [])+["w 3",f"s _sc{int(rescale)}","c 244 157","w 10"]
S=new()+put('Apple',170,124)+unsel()
D['SCALE32']=S+scale(False)
D['SCALE32.RESCALE']=S+scale(True)
D['RULERS']=S+om(59)+["w 8"]

# finishing tools
FT=new()+om(47)+["w 12"]
TOOL={n:(63,45+12*i) for i,n in enumerate(['arrow','line','dline','rect','rrect','oval','arc','poly','scissors','text'])}
def tool(n): return [f"c {TOOL[n][0]} {TOOL[n][1]+2}","w 2"]
def colour(i): return [f"c {322+18*i} 195","w 2"]
def pattern(i): return [f"c {322+18*i} 206","w 2"]
def width(i): return [f"c 58 {[194,198,203,208,213][i]}","w 2"]
def drag(x1,y1,x2,y2): return [f"d {x1} {y1} {x2} {y2}","w 5"]
CMD="Command / Open Apple"
def ink(i): return [f"kd {CMD}"]+colour(i)+[f"ku {CMD}"]
BOX=["c 297 201","w 2"]
RESET=width(0)+ink(0)+colour(15)
def fin(*p):
    s=list(FT)+RESET
    for q in p: s+=q
    return s+tool('arrow')+["w 3"]
L=(150,60,350,80)
D['F.BASE']=fin()
D['F.LINE']=fin(tool('line'),drag(*L))
D['F.LINE.W3']=fin(width(2),tool('line'),drag(*L))
D['F.LINE.W5']=fin(width(4),tool('line'),drag(*L))
D['F.LINE.RED']=fin(ink(4),tool('line'),drag(*L))
D['F.DLINE']=fin(tool('dline'),drag(*L))
R=(150,55,290,87)
D['F.RECT']=fin(tool('rect'),drag(*R))
D['F.RECT.RED']=fin(colour(4),tool('rect'),drag(*R))
D['F.RECT.PAT']=fin(pattern(2),tool('rect'),drag(*R))
D['F.RECT.PAT2']=fin(pattern(9),tool('rect'),drag(*R))
D['F.RECT.BLUEINK']=fin(ink(6),tool('rect'),drag(*R))
D['F.RECT.W5']=fin(width(4),tool('rect'),drag(*R))
D['F.RRECT']=fin(tool('rrect'),drag(*R))
D['F.OVAL']=fin(tool('oval'),drag(*R))
D['F.RECT.PAGE2']=fin(BOX,pattern(2),tool('rect'),drag(*R))+BOX
D['F.ARC']=fin(tool('arc'),drag(150,55,290,87))
D['F.ARC.REV']=fin(tool('arc'),drag(290,87,150,55))
D['F.ARC.UP']=fin(tool('arc'),drag(150,87,290,55))
def clicks(*pts):
    s=[]
    for x,y in pts[:-1]: s+=[f"c {x} {y}","w 4"]
    x,y=pts[-1]; return s+[f"dq {x} {y}","w 8"]
D['F.POLY']=fin(tool('poly'),clicks((250,110),(400,110),(320,150)))
D['F.POLY.RED']=fin(colour(4),tool('poly'),clicks((250,110),(400,110),(320,150)))
D['F.POLY.5']=fin(tool('poly'),clicks((250,110),(330,105),(420,125),(380,150),(270,145)))
def text(t,x=150,y=70): return colour(0)+tool('text')+[f"c {x} {y}","w 4",f"t {t}","w 3"]
D['F.TEXT']=fin(text('ABC'))
D['F.TEXT.MOVED']=fin(text('ABC',250,70))
D['F.TEXT.RED']=fin(colour(4)+tool('text')+["c 150 70","w 4","t ABC","w 3"])
D['F.TEXT.LONG']=fin(text('THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789',130,60))
D['F.TEXT.2LINES']=fin(text('FIRST',150,60),["k Return","w 2","t second","w 3"])
D['F.TEXT.PUNCT']=fin(text('abc !?&%$ \'quoted\' (x)',130,65))
D['F.TEXT.EMPTY']=fin(colour(0)+tool('text')+["c 150 70","w 4"])
D['F.DLINE.W5']=fin(width(4),tool('dline'),drag(*L))
D['F.RECT.SIDING']=fin(BOX,pattern(2),tool('rect'),drag(*R))+BOX+BOX

# fonts: Text > Choose Font
FY={'Courier':62,'Geneva':72,'Helvetica':82,'Shaston':92,'Times':102}
SY={'plain':136,'bold':147,'italic':158,'underline':169,'outline':183,'shadow':193}
def font(name,size=0,*styles):
    s=tm(35)+["w 8",f"c 220 {FY[name]}","w 2",f"c 375 {137 if size==0 else 148}","w 2",f"c 118 {SY['plain']}","w 2"]
    for st in styles: s+=[f"c 118 {SY[st]}","w 2"]
    return s+["w 3",f"s _font{name}{size}{len(styles)}","c 545 189","w 10"]
def styled(name,size=0,*styles): return fin(font(name,size,*styles),text('ABC'))
D['F.TEXT.TIMES']=styled('Times')
D['F.TEXT.SHAS16']=styled('Shaston',1)
D['F.TEXT.HELV12']=styled('Helvetica',1)
D['F.TEXT.BOLD']=styled('Shaston',0,'bold')
D['F.TEXT.ITALIC']=styled('Shaston',0,'italic')
D['F.TEXT.UNDERL']=styled('Shaston',0,'underline')
D['F.TEXT.OUTLINE']=styled('Shaston',1,'outline')
D['F.TEXT.SHADOW']=styled('Shaston',1,'shadow')

# finishing operations
P5=[tool('poly'),clicks((250,110),(330,105),(420,125),(380,150),(270,145))]
def op(*p,then=[]): return fin(*p)+then+["w 3"]
D['F.POLY5.ROTL']=op(*P5,then=am(59))
D['F.POLY5.ROTR']=op(*P5,then=am(71))
D['F.POLY5.FLIPH']=op(*P5,then=am(83))
D['F.POLY5.FLIPV']=op(*P5,then=am(95))
TWO=[colour(4),tool('rect'),drag(150,100,300,140),colour(6),tool('rect'),drag(250,120,420,160)]
D['F.TWO']=op(*TWO)
D['F.TWO.GROUP']=op(*TWO,then=em(95)+em(143))
D['F.TWO.TOP']=op(*TWO,then=['c 120 180','w 3','c 170 110','w 3']+am(35))
D['F.RECT.DUPE']=fin(colour(4),tool('rect'),drag(*R))+['c 230 196','w 6','d 220 70 320 110','w 8','s _dupe','c 230 196','w 6']
D['F.RECT.CUT']=fin(colour(4),tool('rect'),drag(*R))+em(47)+['w 4']
D['F.RECT.LOCK']=fin(colour(4),tool('rect'),drag(*R))+em(119)+['w 4']
D['F.RECT.TRN']=fin(colour(4),tool('rect'),drag(*R))+['c 632 196','w 6']
AP=new()+put('Apple',250,130)
D['F.APPLE']=AP+om(47)+['w 12']+RESET[:0]
D['F.APPLE.RED']=AP+om(47)+['w 12','c 253 124','w 5']+colour(4)+['w 5']

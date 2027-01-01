"""gen.py NAME... : print a bash script that draws each named plan with drv.sh and saves NAME.PLN"""
import sys, shlex
def k(s):
    out=[]
    D={'R':'KP_6','L':'KP_4','U':'KP_8','D':'KP_2'}
    for t in s.split():
        if t[0] in D and t[1:].isdigit(): out += ['k:'+D[t[0]]]*int(t[1:])
        elif t[0] in 'rlud' and t[1:].isdigit(): out += ['k:'+{'r':'Right','l':'Left','u':'Up','d':'Down'}[t[0]]]*int(t[1:])
        elif t=='E': out.append('k:Return')
        elif t=='C': out.append('k:KP_Multiply')
        elif t=='.': out.append('s:0.8')
        else: out.append('k:'+t)
    return out
def NEW(size=0): return k('alt+n . a . ')+['k:plus']*size+k('E . C')
def SAVE(n): return ['k:KP_Multiply','s:0.6','shot:d_'+n,'k:alt+s','s:0.8','del:x','t:'+n.upper(),'s:1.2']
def MENU(y): return ['k:alt+t','s:0.4','m:567,434','c','s:0.5','m:567,%d'%y,'c','s:0.8']
REVH,REVV,MOVE,GROUP,ELEM,VIEW=216,237,259,279,300,321
HIDE=k('alt+h .')
def line(dx='R8'): return k('E '+dx+' E .')
def rect(m='R8 D4',end='E'): return k('alt+r E '+m+' '+end+' .')
def circle(m='R3 D3'): return k('alt+c E . '+m+' E . E .')
def arc(key,m='R8',rim='U3'): return k(key+' E . '+m+' E . '+rim+' E .')
ARCP,ARCM='alt+shift+0','alt+shift+9'
def walls(path,plus=0): return k('alt+w .')+['k:plus']*plus+k('E . E . '+path+' Escape .')
def door(m,way): return k('backslash . E . '+m+' E . '+way+' .')
def dim(m): return k('alt+d . E . '+m+' E .')
def text(s): return k('Insert . E .')+['t:'+s,'s:0.8']
def at(x,y): return ['m:%d,%d'%(x,y),'s:0.3']
def fig(i): return k('alt+f .')+at(70+100*(i%6),72+100*(i//6))+['c','s:0.8']
def putfig(i,x=319,y=234,keys=''): return fig(i)+at(x,y)+k(keys+' E .')
def sty(n,body): return ['k:space']*n+body+['k:space']*(3-n)
SC=['h:shift+Return','s:0.8']; CC=['h:ctrl+Return','s:0.8']
def pick(dx='R2'): return MENU(ELEM)+k('C '+dx+' E .')
def two(): return line('R8')+k('C D4')+line('R4')
def group(corner='C U2 L2',span='R14 D10'): return MENU(GROUP)+k(corner+' E . '+span+' E .')
P={}
P['linediag']=line('R8 U6'); P['linerev']=line('L8'); P['line1in']=line('r1'); P['lineodd']=k('r7 d5')+line('R3 r1')
P['rectthk']=sty(1,rect()); P['rectdot']=sty(2,rect()); P['circdot']=sty(2,circle()); P['arcthk']=sty(1,arc(ARCP))
P['rectrev']=rect('L8 U4'); P['studwall']=rect('R8 d6','f'); P['rectt8']=k('alt+r E R8 D4 equal .')+['k:plus']*4+k('E .')
P['circt8']=k('alt+c E . R3 D3 E . equal .')+['k:plus']*4+k('E .')
P['arcparen']=arc(ARCP); P['arcpopen']=arc(ARCM); P['arcvert']=k('U3')+arc(ARCP,'D6','R3'); P['arcdeep']=arc(ARCP,'R8','U8')
P['wallbox']=walls('R8 E D6 E L8 E U6 E'); P['walls8']=walls('R8 E D6 E',4); P['wallccw']=walls('R8 E U6 E')
P['doorlu']=door('L3','Up'); P['doorld']=door('L3','Down'); P['doorur']=door('U3','Right'); P['doorul']=door('U3','Left')
P['doordr']=door('D3','Right'); P['doordl']=door('D3','Left')
P['dimvert']=dim('D6'); P['dimodd']=dim('R7 r5'); P['dimrev']=dim('L8')
P['textlong']=k('L18')+text('ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789 abcdefghijklmnopqrstuvwxyz ++++++')
P['textsym']=text("#1 (A/B) 50% & 'x' = 2+3; @*?! [ok]")
P['textacc']=k('Insert . E .')+['a:130','a:132','a:135','a:148','a:164','a:248','a:241','s:0.5','k:Return','s:0.8']
P['textnone']=line('R8')+k('C D3 Insert . E . E .')
P['text2']=text('FIRST LINE')+k('C D2')+text('SECOND LINE')
for i,n in enumerate(['sofa','love','dining','chair','coffee','tv','stove','bath','shower','commode','sink','washdry','desk','dresser','king','queen','full','twin','ksink','cooktop','fridge']):
    P.setdefault('figall',[]); P['figall']+=putfig(i,319+84*(i%7-3),234+120*(i//7-1))
P['figturn2']=putfig(0,keys='Tab Tab'); P['figturn3']=putfig(0,keys='Tab Tab Tab'); P['chairt1']=putfig(3,keys='Tab')
P['figbig']=putfig(3,keys='plus plus plus plus plus'); P['figsmall']=putfig(3,keys='minus minus minus')
P['figcopy']=putfig(7)+k('shift+alt+f . C E . D5')+CC
P['figmove']=putfig(7)+k('shift+alt+f . C E . D5')+SC
P['moveel']=line()+pick()+k('D3')+SC+HIDE
P['copyel']=line()+pick()+k('D3')+CC+HIDE
P['delel']=two()+pick()+k('Delete .')+HIDE
P['sizeel']=circle()+pick('')+k('plus plus plus')+SC+HIDE
P['sizefig']=putfig(3)+pick('')+k('plus plus plus')+SC+HIDE
P['movepl']=two()+MENU(MOVE)+k('R5 D5 E . Escape .')+HIDE
P['moveneg']=rect()+MENU(MOVE)+k('L30 U22 E . Escape .')+HIDE
P['grpmove']=two()+rect('R2 D2')+group()+k('R6 D6')+SC+HIDE
P['grpcopy']=two()+group()+k('D9')+CC+HIDE
P['grpdel']=two()+k('C D12')+line('R6')+group()+k('Delete .')+HIDE
P['purge']=two()+MENU(VIEW)+['k:Home','s:0.8','k:Delete','s:0.8','k:Escape','s:0.8']+HIDE
P['undo']=two()+k('alt+u .'); P['redo']=two()+k('alt+u . shift+alt+u .')
P['revhmix']=door('R3','Up')+k('C D3')+text('ABC')+k('C U5')+putfig(0,319+84,174,'Tab')+MENU(REVH)+HIDE
P['revvmix']=door('R3','Up')+k('C D3')+text('ABC')+k('C U5')+putfig(0,319+84,174,'Tab')+MENU(REVV)+HIDE
P['wallrevh']=walls('R8 E D6 E')+MENU(REVH)+HIDE
P['clonefig']=putfig(3)+k('equal . R5 E .')+k('equal . R5 E .')
P['clonearc']=arc(ARCP)+k('equal . D5 E .')
many=line('R1')
for col in range(8):
    if col: many+=k('equal R3 U24 E')
    many+=k('equal D1 E')*24
P['many']=k('L20 U12')+many
P['size13']=line(); P['sizemax']=line()
P['all']=(k('L20 U14')+walls('R30 E D22 E L30 E U22 E')+at(175,330)+door('R3','Up')+at(120,290)+rect('R8 D4')+at(400,120)+circle('R2 D2')
  +at(250,120)+putfig(0,250,120)+putfig(7,430,200)+at(200,200)+text('LIVING ROOM')+at(139,66)+dim('R30')+at(330,260)+arc(ARCP,'R6','U2')
  +['k:space']+at(250,300)+line('R6')+['k:space','k:space'])
SIZE={'size13':2,'sizemax':30}
P['arcneg']=k('U18')+arc(ARCP,'R8','d3')
for _n,_y in (('revhfig',REVH),('revvfig',REVV)): P[_n]=putfig(3,403,174)+putfig(3,403,294,'Tab')+MENU(_y)+HIDE
P['mline']=line(); P['mrect']=k('alt+r E R8 D4 equal . E .'); P['mfig']=putfig(0); P['mdoor']=door('R4','Up'); P['msize13']=line(); SIZE['msize13']=2
if __name__=='__main__':
    D='~/work/home-plan-dos/scr/drv.sh'
    a=[]
    for n in sys.argv[1:]:
        a+=NEW(SIZE.get(n,0))+P[n]+SAVE(n)
    print('bash %s %s'%(D,' '.join(shlex.quote(x) for x in a)))

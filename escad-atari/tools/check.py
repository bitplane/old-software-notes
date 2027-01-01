"""check.py MODDIR : the reader (readmod.py) over the set, compared with the numbers that were typed."""
import sys,math
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from readmod import read
def L(a,b,c,d,**k): return ('L',(a,b,c,d),k)
def C(x,y,r,**k): return ('C',(x,y,r),k)
def A(s,e,c=(20,15),r=5,**k): return ('A',c+(r,)+s+e,k)
def P(x,y,**k): return ('P',(x,y),k)
def T(x,y,t,a=0,s=2.5): return ('T',(x,y,a,s),{'text':t})
def F(x,y): return ('F',(x,y),{})
base=L(0,0,40,30); other=L(0,30,40,0); third=L(-30,-20,-30,20)
sq=[L(0,0,20,0),L(20,0,20,20),L(20,20,0,20),L(0,20,0,0)]
ch=[L(0,0,30,5),L(30,5,40,25),L(40,25,10,30)]
dot=P(20,15); ccw=A((25,15),(20,10)); big=A((20,10),(25,15))
E={'BASE':[base],'DASHED':[L(0,0,40,30,style=2)],'DOTTED':[L(0,0,40,30,style=3)],'CENTRE':[L(0,0,40,30,style=4)],
'COLRED':[L(0,0,40,30,colour=3)],'CHAIN':ch,'CLOSED':ch+[L(10,30,0,0)],'SLOPEH':[L(0,0,40,0),L(0,10,40,10.5)],
'NEGATIVE':[L(-40,-30,-5,-12)],'LARGE':[L(0,0,100000,75000)],'SMALL':[L(0,0,.004,.003)],'DECIMAL':[L(1.234567,2.345678,45.678912,33.000001)],
'POINT':[P(10,5)],'POINTS':[P(0,0),P(10,5),P(-20,15.5)],'CIRCLE':[C(20,15,5)],'CIRC20':[C(20,15,10)],'CIRCNEG':[C(-20,-15,5)],'CIRCBIG':[C(20,15,1000)],
'ARCPT':[C(20,15,5),dot],'ARCS':[ccw,dot,big],'ARC90':[ccw,dot],'ARC270':[dot,big],'ARCSWAP':[big,dot],
'ARCCROSS':[A((23.5355,18.5355),(23.5355,11.4645)),dot],'ARCMIRR':[A((20,-10),(25,-15),c=(20,-15)),dot],
'ARCOFFS':[ccw,dot,C(20,15,6.5,style=3)],
'TEXT':[T(5,5,'ESCAD 123')],'TEXTBIG':[T(5,5,'ESCAD 123',s=10)],'TEXTSM':[T(5,5,'ESCAD 123',s=.5)],'TEXTVER':[T(5,5,'ESCAD 123',a=90)],
'TEXTCOMA':[T(5,5,'A,B;C "D" 1,5')],'TEXTPUNC':[T(5,5,'!$%&/()=?#*+-_<>:.\'')],'TEXTLONG':[T(5,5,'THE QUICK BROWN FOX JUMPS OVER THE LZ')],
'TEXTNEG':[T(-30,-20,'NEGATIVE')],'TEXTEMPT':[base],
'DIMH':[L(30,9,30,21),T(30,20,'30.000',a=90)],'DIMV':[L(11,15,24,15),T(25,15,'-15.000')],'DIMNEG':[L(-12.5,9,-12.5,21),T(-12.5,20,'-12.500',a=90)],
'SQUARE':sq,'FILL':sq+[F(10,10)],'MOVED':[L(5,-3,45,27)],'COPYMOVE':[base,L(5,-3,45,27)],'ROTA90':[L(0,-20,30,-60)],
'ROTA30':[L(3.660254,-6.339746,53.30127,-.358984)],'ROTACOPY':[base,L(0,-20,30,-60)],'SCAL2':[L(10,10,90,70)],'SCALHALF':[L(-5,-5,15,10)],
'MIRRORED':[L(0,0,40,-30)],'MIRRCOPY':[base,L(0,0,40,-30)],'CIRCSCAL':[C(35,27.5,7.5)],'TEXTMOVE':[T(10,2,'ESCAD 123')],
'TEXTROTA':[T(5,-25,'ESCAD 123')],'TEXTR45':[T(0,0,'ESCAD 123')],'TEXTSCAL':[T(20,20,'ESCAD 123',s=5)],'TEXTMIRR':[T(5,-5,'ESCAD 123')],
'TEXTEDIT':[T(5,5,'CHANGED')],'TWO':[base,other],'ORDER':[other,base],'THREE':[base,other,third],'DELETED':[other,third],'UNDELETE':[base,other,third],
'MASKALL':[L(0,0,40,30,masked=True),L(0,30,40,0,masked=True)],'MASKPIC':[L(0,0,40,30,masked=True),other],
'HOTALL':[L(0,0,40,30,hot=1),L(0,30,40,0,hot=1)],'HOTPIC':[L(0,0,40,30,hot=1),other],
'CHDBCOL':[L(0,0,40,30,colour=3),L(0,30,40,0,colour=3)],'CHDBSTY':[L(0,0,40,30,style=2),other],
'BREAK':[L(0,0,20,15),L(20,15,40,30)],'OFFSLINE':[base,L(27.2,25.4,8,11,style=3)],
'WINK30':[L(-10.3923,6,10.3923,-6,style=3)],'WINK135':[L(-3.4853,-3.4853,13.4853,13.4853,style=3)],'HELPHV':[L(-12,0,12,0,style=3),L(0,-12,0,12,style=3)],
'CROSS':[L(0,0,40,0),L(30,-20,30,20)],'TRIMMED':[L(0,0,30,0),L(30,-20,30,20)],'INTSPT':[base,other,P(20,15)],
'MIXED':[L(0,0,40,0),L(40,0,40,30),C(20,15,5),P(5,25),T(5,35,'TEST 1')],
'MANY':[L(i%20*5,i//20*5,i%20*5+3,i//20*5+2) for i in range(300)]}
TG={'TANGENT1':None,'TANGENT2':None}
def got(e):
    t=e['type']
    if t in (1,3): return 'L',e['start']+e['end']
    if t==2: return ('C',e['centre']+(e['radius'],)) if e['start']==e['end'] else ('A',e['centre']+(e['radius'],)+e['start']+e['end'])
    if t==4: return 'P',e['at']
    if t==8: return 'F',e['at']
    return 'T',(e['x'],e['y'],e['angle'],e['size'])
def near(a,b,tol): return len(a)==len(b) and all(abs(x-y)<=tol for x,y in zip(a,b))
bad=0; n=0
for name in open(sys.argv[1]+'/../../../names.txt').read().split() if len(sys.argv)<3 else open(sys.argv[2]).read().split():
    els=read(f'{sys.argv[1]}/{name}.MOD')['elements']; n+=1
    if name.startswith('TANGENT'):
        cs=[e for e in els if e['type']==2]; ls=[e for e in els if e['type']==1]; l=ls[0]
        (x1,y1),(x2,y2)=l['start'],l['end']
        for c in cs:
            cx,cy=c['centre']; d=abs((x2-x1)*(y1-cy)-(x1-cx)*(y2-y1))/math.hypot(x2-x1,y2-y1)
            if abs(d-c['radius'])>.01: print(name,'line does not touch circle',c['centre'],d,c['radius']); bad+=1
        continue
    exp=E[name]
    if len(exp)!=len(els): print(name,'count',len(els),'expected',len(exp)); bad+=1; continue
    for x,e in zip(exp,els):
        k,v=got(e); kw=dict({'colour':1,'style':1,'hot':0,'masked':False},**x[2])
        ok= k==x[0] and near(v,x[1],.25 if k=='F' else .001 if name!='ARCCROSS' else .01) and all(e.get(a)==b for a,b in kw.items() if not (a=='style' and k=='T'))
        if not ok: print(name,'got',k,v,{a:e.get(a) for a in ('colour','style','hot','masked','text') if a in e},'expected',x); bad+=1
print(n,'drawings,',bad,'differences')

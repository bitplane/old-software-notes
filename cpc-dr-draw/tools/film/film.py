#!/usr/bin/env python3
# film.py OUT: the whole drawing session as a MAME step list. "M name" lines are the cues for the edit.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from go import moves
out=[]; pos=[387,132]
def M(n):
    sys.stderr.write('%s %d %d\n'%(n,pos[0],pos[1]))
    if pos: out.append('S before_'+n)
    out.append('M '+n)
def g(x,y): out.extend(moves(pos[0],pos[1],x,y)); pos[:]=[x,y]
def p(x,y,q=2): g(x,y); out.extend(['W 0.3','K Space','Q %s'%(q+4)])
def dn(q=3): out.extend(['W 0.4','K Return','Q %s'%(q+5)])
def t(s,q=4): out.extend(['W 1','T '+s,'W 1','K Return','Q %s'%(q+8)])
def home(): pos[:]=[387,132]
def S(n): out.append('S '+n)
# menu words
MAIN=dict(cre=97,rec=188,edit=280,save=370,dir=464,outp=560,exit=650)
def main(w,q=4): p(MAIN[w],42,q)
EDIT=dict(add=97,chng=203,sel=280,move=370,copy=464,undl=560,del_=650)
def edit(w,q=2): p(EDIT[w],42,q)
ADD=dict(text=112,poly=203,circ=295,arc=386,line=470,mrkr=560,bar=650)
def add(w): edit('add'); p(ADD[w],51)
CH=dict(styl=112,view=203,scal=295,lout=386,colr=470,grid=560,rdrw=650)
def chng(w,q=3): edit('chng'); p(CH[w],51,q)
PAT=dict(empty=89,solid=134,vert=180,horiz=226,diag=272,diag2=318,grid=364,dgrid=410,dot1=455,dot2=500,dot3=546,dot4=592,dot5=638,dot6=683)
def style(n): chng('styl'); p(PAT[n],52,4)
def colour(n): chng('colr'); p(103+80*n,52,4)
def arc(c,s,e,kind):
    add('arc'); p(*c,q=1); p(*s,q=1); p(*e,q=2); p(dict(open=112,fill=205)[kind],51,5)
C=(383,152); R=(511,152); T=(383,92); L=(255,152); B=(383,211)
def quarter(name,s,e,pat,col):
    M(name); arc(C,s,e,'fill'); M(name+'_style'); style(pat); colour(col)
# after typing, the program leaves the pointer one text line below the start
def text(name,word,at,line=26):
    M(name); add('text'); g(*at); out.extend(['W 0.3','K Space','Q 6']); t(word); pos[1]=at[1]+line; out.append('S typed_'+name); dn(5); out.append('S done_'+name)
# -------- the session
out.extend(['W 4','T |cpm','W 1','K Return','W 14','T b:','W 1','K Return','W 4','T a:draw','W 1','K Return','W 40','Q 6'])
M('create'); main('cre',3); out.append('W 8'); t('rota',20); home(); S('s0')
quarter('peas_q',T,L,'diag',3)
quarter('corn_q',R,T,'vert',1)
quarter('squash_q',B,R,'solid',2)
quarter('roots_q',L,B,'dot1',1)
S('s1')
text('peas','PEAS',(74,117),9)
M('peas_style'); chng('styl'); p(295,51,6)          # Complex
M('peas_scale'); chng('scal'); p(74,100,1); p(202,117,2); dn(6)
colour(3)
text('corn','CORN',(546,117)); M('corn_col'); colour(1)
text('squash','SQUASH',(492,203)); M('squash_col'); colour(2)
text('roots','ROOTS',(74,203)); M('roots_col'); colour(1)
S('s2')
M('line'); add('line'); p(74,126,1); p(202,126,1); dn(4)
M('copy'); edit('copy'); p(74,126,1); p(546,126,4); p(528,220,4); p(74,220,4); dn(5)
S('s3')
text('title','CROP ROTATION',(200,83))
S('s4')
M('arrow_r'); arc(C,(528,169),(528,126),'open')
M('head_r'); add('poly'); p(510,169,1); p(546,169,1); p(528,186,1); dn(5)
M('arrow_l'); arc(C,(238,134),(238,177),'open')
M('head_l'); add('poly'); p(220,134,1); p(256,134,1); p(238,117,1); dn(5)
S('s5')
M('gridoff'); chng('grid'); p(112,51,6); dn(5); dn(5); S('s6')
M('save'); main('save',3); dn(8)
M('output'); main('outp',3); p(295,51,3); t('rota',12); S('s7'); out.append('W 6')
M('outdone'); dn(5); S('s8')
M('done')
open(sys.argv[1],'w').write('\n'.join(out)+'\n')

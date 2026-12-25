# rail.py - practice piece 2: a peg as a symbol, a rail with five of them, then the rail made longer
import sys,os; sys.path.insert(0,os.path.expanduser('~/tmp/megacad-learn/tools')); from mc import *
def g(*ps):                                            # clicks on the grid instead of typed positions
    move(500,300); key('g')
    for p in ps: click(px(*p)[0]+1,px(*p)[1]-1); nap(.3)
def must(w):
    if not boxopen(): shot('lost'); raise SystemExit('no box: '+w)
part=sys.argv[1]
home(); txtset(h=3.5)
if part=='peg':
    men('mak','new'); nap(.6); shot('q0'); 
    if boxopen(): click(*NO) if 'NO' in globals() else key('Return')
    home(); hand(click_=.8)
    tool(R[9]); g((50,50),(55,50)); home(); tool(R[9]); g((50,50),(60,50)); home(); lap('peg: two circles')
    men('mak','rpnt'); nap(.5); shot('p0'); g((50,50)); nap(.5); home(); lap('handle')
    men('mak','dbinfo'); nap(.6); must('texts'); shot('q1')
else:
    new(); hand(click_=.8)
    tool(R[1]); g((30,60),(190,90)); home(); lap('board')
    insmac('PEG.MAC',[(X,75,0,1) for X in (50,80,110,140,170)]); lap('five pegs'); shot('p1')
    dim('H'); g((30,60),(190,60),(30,45)); home(); lap('dimension'); shot('p2')
    saveas('RAIL1.PRT')
    edit(R[5]); click(*px(150,95)); nap(.4); click(*px(200,40)); nap(.4); g((190,60),(220,60)); nap(.5); shot('p3'); home(); lap('stretched'); key('r'); nap(.6); shot('p4')
    saveas('RAIL2.PRT')

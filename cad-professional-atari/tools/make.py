#!/usr/bin/env python3
"""make.py NAME... - draws our test drawings and saves each with SICHERN ALS as NAME.CAD (see new/testdata/README.md).
Start from the drawing screen (sheet A4 Quer, mm, 1:1) with a file open in quadrant 1. tools/box python3 -I make.py LINE1 ..."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import drive
def do(s):
    for c in s.split(): drive.do(c)
TOP={'point':78,'line':100,'poly':123,'auto':145,'free':167,'circle':189,'arc3':211,'ngon':255,'round':277,'rect':299,'fillet':321,
     'copy':342,'all':364,'delete':496,'undelete':518,'front':540,'back':562,'group':584,'ungroup':606,'pointer':628}
def tool(n,b=1): do(f'c:{TOP[n]},9,{b} w:1.5')
def clear(): do('c:364,9 w:1.5 c:496,9 w:2')
def fields(*v):
    for i,a in enumerate(v):
        if i: do('k:Down')
        do('k:Escape'); drive.typ(str(a))
def dialog(n,*v): tool(n,3); do('w:2'); fields(*v); do('k:Return w:2.5')
def line(*v): dialog('line',*v)
def saveas(n):
    do(f'w:1 s:t-{n} c:11,263 w:4 c:415,320 w:1 k:Escape'); drive.typ(n); do('w:0.5 c:285,313 w:4 k:Return w:4 c:85,355 w:3')
D={
 'LINE1':lambda: line(20,30,80,30),
 'LINE2':lambda: line(20,30,80,60),
 'RECT1':lambda: dialog('rect',20,30,80,60),
 'CIRCLE1':lambda: dialog('circle',50,50,40,0,360),
 'CIRCLE2':lambda: dialog('circle',50,50,60,0,360),
 'ARC1':lambda: dialog('circle',50,50,40,0,90),
 'ARC3':lambda: dialog('arc3',20,50,80,50,20,50),   # field order: P1X P2X P3X P1Y P2Y P3Y

 'NGON6':lambda: dialog('ngon',6,50,50,40,0),
 'NGON5':lambda: dialog('ngon',5,50,50,40,0),
 'POINT1':lambda: dialog('point',50,50),
}
def icon(x): do(f'c:{x},391 w:1')
def styled(x,back): icon(x); line(20,30,80,30); icon(back)
def two(): line(20,30,80,30); line(20,50,80,50)
def mouse(t,s): tool(t); do(s); do('w:3')
D.update({
 'LINEDOT':lambda: styled(541,497),     # third of the line type icons
 'LINEDASH':lambda: styled(519,497),    # second
 'LINEARR':lambda: styled(453,453),     # arrow icon on, off again
 'RECTFILL':lambda: (dialog('rect',20,30,80,60), icon(364)),
 'ROUND1':lambda: mouse('round','g:100,100,200,160'),
 'POLY1':lambda: mouse('poly','c:60,60 w:1 c:160,60 w:1 c:160,140 w:1 c:100,180,3'),
 'AUTO1':lambda: mouse('auto','c:60,100 w:1 c:100,60 w:1 c:150,140 w:1 c:200,100,3'),
 'FREE1':lambda: mouse('free','m:60,100 down m:100,60 m:150,140 m:200,100 up'),
 'GROUP1':lambda: (two(), tool('all'), tool('group')),
 'PAIR1':lambda: two(),                 # the same two lines, not grouped
 'MARKER1':lambda: (do('c:57,9 w:1'), do('c:100,100 w:2')),
})
if __name__=='__main__':
    for n in sys.argv[1:]:
        clear(); D[n](); saveas(n)

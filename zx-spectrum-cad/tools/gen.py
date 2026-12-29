# gen.py OUTFILE : writes a d.sh command file that draws each test drawing and saves it to its own tape
import sys
S=(25,20,140)          # cursor (right, up, deep) when the program starts
def moves(a,b):
    o=[]
    for i,(plus,minus) in enumerate((('k:8','k:Right'),('k:7','k:Up'),('k:6','k:Down'))):
        n=(b[i]-a[i])//5; o+=[plus if n>0 else minus,'s:0.35']*abs(n)
    return o
def draw(lines,extra=()):
    o=['s:2','c:Shift_L+0','s:2','c:Shift_L+0','s:2']; cur=S
    for pl in lines:
        for v in pl: o+=moves(cur,v)+['s:0.3','k:p','s:1']; cur=v
        o+=['k:o','s:0.5']
    return o+list(extra),cur
A,B,C,D=(40,40,40),(120,40,40),(120,120,40),(40,120,40)
E,F,G,H=(40,40,120),(120,40,120),(120,120,120),(40,120,120)
cube=[[A,B,C,D,A,E,F,G,H,E],[B,F],[C,G],[D,H]]
sq=[[A,B,C,D,A]]
L={'empty':draw([]),'point':draw([[A]]),'dot':draw([[A,A]]),
 'line-x':draw([[A,B]]),'line-up':draw([[A,D]]),'line-deep':draw([[A,E]]),
 'square':draw(sq),'square-3':draw([[A,B,C,D]]),'cube':draw(cube),
 'cube-moved':draw(cube,['k:h','s:1','k:j','s:1','k:8','s:6','k:h','s:1']),
 'sq-turned':draw(sq,['k:w','s:6'])}
# square, then the two lines at corner D rubbed out: D stays as a lone point
o,cur=draw(sq)
for a,b in ((C,D),(D,A)):
    o+=moves(cur,a)+['k:p','s:1']+moves(a,b)+['k:p','s:3','k:0','s:1','k:0','s:3','k:o','s:1']; cur=b
L['sq-erased']=(o,cur)
names=sys.argv[2:] or list(L)
for n in names:
    k=L[n][0]
    o=['r:']+k+['s:2',f'p:d_{n}','k:F1','k:e','k:t','k:c','s:1','c:Shift_L+z','s:2','k:s','k:Return','s:1',f't:{n}','k:Return','k:k','k:Return','s:2','k:x','s:5','k:F6','s:1','k:Tab','s:0.5',f't:{n}.tzx','k:Return','s:2']
    open(f'{sys.argv[1]}.{n}','w').write('\n'.join(o))

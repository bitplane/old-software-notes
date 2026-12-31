# check.py FINE_DIR : compare what the reader finds with the numbers that were typed. Points are (right, up, deep).
import sys, os, glob
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spectrum_cad as sc
def E(s): return [tuple(map(int, e.split('-'))) for e in s.split()]
A,B,C,D=(40,40,40),(120,40,40),(120,120,40),(40,120,40)
Eb,F,G,H=(40,40,120),(120,40,120),(120,120,120),(40,120,120)
cube=[A,B,C,D,Eb,F,G,H]; CE=E('1-2 2-3 3-4 1-4 1-5 5-6 6-7 7-8 5-8 2-6 3-7 4-8')
O,X,Y,Z=A,B,(40,100,40),(40,40,80); AE=E('1-2 1-3 1-4'); ax=[O,X,Y,Z]
def shift(pts, v): return [tuple((a+b)%256 for a,b in zip(p,v)) for p in pts]
ab=([A,B],E('1-2'))
grid=[(40+10*i,40+10*j,40) for j in range(10) for i in (range(10) if j%2==0 else range(9,-1,-1))]
def gridlines():
    ix={p:n for n,p in enumerate(grid,1)}; out=[]
    for j in range(10): out+=[tuple(sorted((10*j+k, 10*j+k+1))) for k in range(1,10)]
    for i in range(10):
        col=[ix[(40+10*i,40+10*j,40)] for j in (range(10) if i%2 else range(9,-1,-1))]
        out+=[tuple(sorted(s)) for s in zip(col,col[1:])]
    return out
EXP={
 'line-reversed':([B,A],E('1-2')), 'line-plus1':([(41,41,41),(121,41,41)],E('1-2')),
 'line-diagonal':([(11,22,33),(201,152,103)],E('1-2')), 'line-extremes':([(0,0,0),(255,255,255)],E('1-2')),
 'line-wrapped':([(245,40,40),(9,40,40)],E('1-2')), 'points-lone':([A,B,C],[]),
 'redrawn-kept':ab, 'redrawn-erased':([A,B],[]), 'redrawn-backwards-erased':([A,B],[]),
 'sq-erased-first':([A,B,C,D],E('2-3 3-4 1-4')), 'sq-other-way':([A,D,C,B],E('1-2 2-3 3-4 1-4')),
 'line-to-earlier':([A,B,C],E('1-2 1-3')), 'pick-join':([A,B,C],E('1-3')),
 'fan':([(80,80,80),(40,40,80),(120,40,80),(120,120,80),(40,120,80)],E('1-2 1-3 1-4 1-5')),
 'axes':(ax,AE), 'axes-view-changed':(ax,AE),
 'axes-turn-w':([(180-d,y,x) for x,y,d in ax],AE), 'axes-turn-e':([(180-y,x,d) for x,y,d in ax],AE),
 'axes-turn-q':([(x,180-d,y) for x,y,d in ax],AE), 'axes-centred':(shift(ax,(10,20,30)),AE),
 'odd-line':([A,(45,47,51)],E('1-2')), 'odd-centred':([(88,87,85),(93,94,96)],E('1-2')),
 'axes-moved-all':(shift(ax,(15,5,10)),AE), 'axes-moved-wrap':(shift(ax,(-50,0,0)),AE),
 'cube-corner-moved':([(130,120,120) if p==G else p for p in cube],CE),
 'cube-top-raised':([(p[0],130,p[2]) if p[1]==120 else p for p in cube],CE),
 'line-after-dots':ab, 'name-long':ab, 'name-empty':ab,
 'mixed':([A,B,C,D,(80,160,40),(160,80,40)],E('1-2 3-4 1-4 1-3 6-6 4-5 3-5')),
 'grid':(grid,gridlines()),
}
NAMES={'name-long':'abcdefghij','name-empty':'CAD-FILE'}
files=sorted(glob.glob(sys.argv[1]+'/*.tzx')); bad=0
for path in files:
    n=os.path.basename(path)[:-4]
    (name,start,data),=[f for f in sc.files(open(path,'rb').read()) if f[1]==sc.START]
    pts,edges,other=sc.drawing(data)
    errs=[]
    if (pts,edges)!=EXP[n]: errs.append('geometry')
    if name!=NAMES.get(n,n[:10]): errs.append('name '+name)
    if len(data)!=24+1+4*len(edges)+1+3*len(pts)+1+4: errs.append('size')
    want3='01' if n=='line-after-dots' else '02'
    if (other[0],other[3],other[4],other[5],other[6])!=('00',want3,'00','02','00'): errs.append(f'sections {other}')
    if errs: bad+=1; print(n,errs)
print(len(files),'files,',bad,'differ; missing:',[n for n in EXP if not os.path.exists(sys.argv[1]+'/'+n+'.tzx')])

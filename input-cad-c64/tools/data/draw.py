import sys,os; sys.path.insert(0,os.path.expanduser('~/work/input-cad-c64/scripts'))
from lib import *
A=(40,40,200,40)
def line(*seg,**a): return lambda: lines([seg],**a)
def seq(*f): return lambda: [g() for g in f]
def L(segs,**a): return lambda: lines(segs,**a)
def C(*a,**kw): return lambda: circle(*a,**kw)
def T(x,y,s,**kw): return lambda: text(x,y,s,**kw)
def R(*a,**kw): return lambda: rect(*a,**kw)
def OD(n,*keys): return lambda: objdef(n,keys)
def P(x,y,n=1): return lambda: place(x,y,n)
SQUARE=('PLUS','d','RIGHT*8','DOWN*8','LEFT*8','UP*8')
ELL=('PLUS','d','DOWN*16','RIGHT*10')
shapes=seq(R(40,40,120,100),L([(40,130,200,130)]),C(200,80,r=40),T(48,150,'TEST 1'))
D={
 'empty': lambda: None,
 'line-base': line(*A),
 'line-type1': line(*A,type=1), 'line-type3': line(*A,type=3), 'line-type4': line(*A,type=4),
 'line-type5': line(*A,type=5), 'line-type6': line(*A,type=6), 'line-type7': line(*A,type=7),
 'line-thick-t5': line(*A,thick=True,type=5),
 'line-reversed': line(200,40,40,40),
 'line-vertical': line(40,40,40,160),
 'line-diagonal': line(40,40,200,160),
 'line-diag-rev': line(200,40,40,160),
 'line-zero': line(100,60,100,60),
 'line-max': line(0,0,1023,1023),
 'line-low': seq(L([(40,300,300,440)]), lambda: window(0,256)),
 'window-moved': seq(lambda: window(160,96), L([(200,130,360,240)])),
 'polyline-open': L([(40,120,80,40),(80,40,120,120),(120,120,160,40),(160,40,200,120)]),
 'triangle': L([(40,120,200,120),(200,120,120,32),(120,32,40,120)]),
 'rect-thick-t3': R(40,40,200,120,thick=True,type=3),
 'rect-reversed': R(200,120,40,40),
 'circle-plain': C(160,96,r=60),
 'circle-mark': C(160,96,r=60,mark=True),
 'circle-thick': C(160,96,r=60,thick=True),
 'circle-type1': C(160,96,r=60,type=1),
 'circle-r127': C(160,128,r=127),
 'circle-r2': C(160,96,r=2),
 'circle-corner': C(16,16,r=60),
 'circle-far': seq(C(600,400,r=60), lambda: window(440,304)),
 'arc-over-zero': C(160,96,r=60,sw=768,ew=255),
 'arc-long': C(160,96,r=60,sw=255,ew=0),
 'arc-equal': C(160,96,r=60,sw=256,ew=256),
 'arc-1-degree': C(160,96,r=127,sw=256,ew=259),
 'text-base': T(40,40,'ABC'),
 'text-wide': T(40,40,'ABC',wide=True),
 'text-tall': T(40,40,'ABC',tall=True),
 'text-wide-tall': T(40,40,'ABC',wide=True,tall=True),
 'text-90': T(160,96,'ABC',turn=90),
 'text-180': T(160,96,'ABC',turn=180),
 'text-270': T(160,96,'ABC',turn=270),
 'text-digits': T(40,40,'0123456789 +-*/=.,:;()?!%&'),
 'text-graphic': T(40,40,'',codes=[0xc1,0xd3,0xda,0xa1,0xb0,0xdb,0x20,0x5c,0x40,0x5e]),
 'text-reverse': T(40,40,'',codes=[65,66,0x12,67,68,0x92,69,70]),
 'text-long': T(0,40,'ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOP'),
 'text-three': seq(T(40,40,'FIRST'),T(40,56,'SECOND'),T(40,72,'THIRD')),
 'text-far': seq(T(700,300,'FAR'), lambda: window(544,208)),
 'obj-unplaced': OD(1,*SQUARE),
 'obj-twice': seq(OD(1,*SQUARE),P(40,40),P(120,80)),
 'obj-ell': seq(OD(1,*ELL),P(40,40)),
 'obj-ell-mirx': seq(OD(1,*ELL,'x'),P(40,40)),
 'obj-ell-miry': seq(OD(1,*ELL,'y'),P(40,40)),
 'obj-filled': seq(OD(1,*SQUARE,'d','RIGHT','DOWN','f'),P(40,40)),
 'obj-two-defs': seq(OD(1,*SQUARE), lambda: copyobj(200,96,('PLUS','DOWN*16','RIGHT*10'),n=2),P(40,40,1),P(100,40,2)),
 'obj-copy': seq(R(200,96,240,128), lambda: copyobj(192,88), P(40,40)),
 'obj-copy-tall': seq(R(200,96,224,160), lambda: copyobj(192,88,tall=True), P(40,40)),
 'obj-wide': seq(OD(1,'PLUS','d','RIGHT*90','DOWN*20'),P(40,40)),
 'obj-tall': seq(OD(1,'PLUS','d','DOWN*80','RIGHT*20'),P(40,40)),
 'two-lines': L([(40,40,200,40),(40,80,200,80)]),
 'line-deleted': seq(L([(40,40,200,40),(40,80,200,80)]), lambda: delete(100,40)),
 'all-deleted': seq(L([(40,40,200,40)]), lambda: (k('F2'), w(1))),
 'text-deleted': seq(T(40,40,'KEEP'),T(40,80,'DELETE'), lambda: (k('F6'), w(1))),
 'obj-deleted': seq(OD(1,*SQUARE),P(40,40),P(120,80), lambda: (k('F4'), w(1))),
 'shapes-base': shapes,
 'shapes-moved': seq(shapes, lambda: move(40,24)),
 'shapes-wrapped': seq(shapes, lambda: move(920,0)),
 'positions': lambda: positions([(10,20),(30,40),(50,60),(300,70),(80,500),(600,700),(1023,1023),(1,1),(256,256)]),
}
def everything():
    rect(8,8,312,184); lines([(20,20,100,20)]); lines([(20,30,100,30)],thick=True); lines([(20,40,100,40)],type=1); lines([(20,50,100,50)],type=5,thick=True)
    lines([(20,160,60,120),(60,120,100,160),(100,160,20,160)])
    circle(160,60,r=30,mark=True); circle(160,130,r=30,sw=256,ew=767,mark=False)
    text(200,20,'TITLE',wide=True,tall=True); text(200,48,'SMALL TEXT'); text(296,60,'UP',turn=90)
    objdef(1,SQUARE); place(220,100); place(250,100); positions([(8,8),(312,184)])
def many():
    segs=[(8+16*i,8+8*j,8+16*i+12,8+8*j+6) for j in range(20) for i in range(10)]
    k('F1')
    for n,(x1,y1,x2,y2) in enumerate(segs):
        pt(x1,y1); pt(x2,y2); k('RET',pause=.05)
    k('STOP'); w(.3)
D['everything']=everything
D['many-200-lines']=many
D['linetype-edit']=lambda: (menu(), k('l'), w(1), shot('lt1'), k('RIGHT*4','RET','RIGHT','RET'), w(1), shot('lt2'), k('SPACE'), waitfor('FREIER'), draw(), lines([A],type=1))
D['lines-gap']=seq(L([(40,40,200,40)]), lambda: None)
del D['lines-gap']
ALL=('g','l','o','t','i','k','p')
if __name__=='__main__':
    for n in sys.argv[1:]:
        t0=time.time()
        try:
            kd=ALL if n=='everything' else ('g','p') if n=='positions' else ('g',)
            begin(); D[n](); w(.5); shot(n); tomain(); save(n,kd); print(n,extract(n,kd),int(time.time()-t0),flush=True)
        except Exception as e:
            print(n,'FAILED',str(e)[:300],flush=True)
    sheet([n for n in sys.argv[1:] if os.path.exists('shots/%s.png'%n)],geo='256x181+3+3')

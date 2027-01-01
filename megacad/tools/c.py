import sys,os; sys.path.insert(0,os.path.expanduser('~/work/megacad/fine')); from mc import *
def done(n): home(); saveas(n+'.PRT'); shot(n); print(n,flush=True)
CUR=[0]
def sq(x,y,s=25,h=None): pts(R[1],(x,y),(x+s,y+(h or s)))
def job(n):
    new(); attr('#','#','#','#','#')
    if n=='text-base': txtset(h=3.5); text('Text ABC 123',(20,40))
    elif n=='text-polish': text('Zażółć gęślą jaźń - ĄĆĘŁŃÓŚŹŻ',(20,40))
    elif n=='text-signs': text('12° ±0,5 × 3 ÷ 2 § µ {} [] \\ | ~ @ # $ % ^ &',(20,40))
    elif n=='text-long': text(' '.join(f'w{i:03d}' for i in range(40)),(20,40))
    elif n=='text-block-own-font': block(['First line','','Third line, after an empty one','   indented by three'],(20,80))
    elif n=='hatch-base': sq(20,20,60,50); hatch((50,45),col=0,row=0,scale=1,angle=0)
    elif n=='hatch-scale3': sq(20,20,60,50); hatch((50,45),col=0,row=0,scale=3,angle=0)
    elif n=='hatch-angle45': sq(20,20,60,50); hatch((50,45),col=0,row=0,scale=1,angle=45)
    elif n=='hatch-two-holes':
        sq(20,20,80,60); pts(R[9],(40,50),(50,50)); pts(R[9],(80,50),(88,50)); hatch((25,25),holes=[(40,50),(80,50)],col=0,row=0,scale=1,angle=0)
    elif n=='hatch-island':
        sq(20,20,100,80); pts(R[1],(35,35),(105,85)); pts(R[9],(70,60),(82,60)); hatch((25,25),holes=[(40,40),(70,60)],col=0,row=0,scale=1,angle=0)
    elif n.startswith('hatch-patterns-'):
        pg=int(n[-1])-1
        for r in range(3):
            for c in range(4): sq(15+35*c,90-35*r)
        for r in range(3):
            for c in range(4): hatch((27.5+35*c,102.5-35*r),col=c,row=r,scale=1,angle=0,pages=(pg-CUR[0]) if (r==0 and c==0) else 0); CUR[0]=pg
    done(n)
ready()
for n in sys.argv[1:]: job(n)

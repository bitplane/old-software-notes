def tool(k,*xy,ends=1): return ['k alt+d '+k]+['xy '+p for p in xy]+['end']*ends
L=tool('l','20 20 80 20',ends=2)
S={}
S['line-thin']=L
S['line-thick']=['lt 0']+L
S['line-layer1']=['layer 1']+L
S['line-layer15']=['layer 15']+L
S['line-hidden']=['lt 2']+L
S['polyline-open']=tool('p','20 20 40 60 60 20 80 60',ends=2)
S['polyline-closed']=tool('p','20 20 80 20 50 60 20 20',ends=2)
S['rectangle']=tool('r','20 20 80 60')
S['circle']=tool('c','100 100 130 100')
S['arc-0-90']=tool('1','100 100 130 100 100 130')
S['arc-90-0']=tool('1','100 100 100 130 130 100')
S['arc-across-0']=tool('1','100 100 140 70 140 130')
S['arc-3-points']=tool('3','50 50 80 80 110 50')
S['arc-ends-middle']=tool('2','50 60 110 60 80 30')
S['ellipse']=tool('e','150 100 210 100 150 130')
S['ellipse-turned']=tool('e','150 100 190 140 130 120')
S['spline']=tool('b','20 80 50 120 80 60 110 100',ends=2)
S['arrow']=tool('a','50 50 80 80 110 80',ends=2)
def text(sz,a,words,x=50,y=50): return ['text %d %s %s %s %s'%(sz,x,y,a,words)]
S['text']=text(3,0,'HOLE')
S['text-size1']=text(1,0,'HOLE')
S['text-size5']=text(5,0,'HOLE')
S['text-45deg']=text(3,45,'HOLE')
S['text-angle-33.5']=text(3,33.5,'HOLE')
S['text-8-letters']=text(3,0,'ABCDEFGH')
S['text-9-letters']=text(3,0,'ABCDEFGHI')
S['text-accents']=text(3,0,'Crème brûlée ÄÖÜ äöüß ñ çÇ € £ µ ½')
S['text-long']=text(2,0,' '.join('PART%02d'%i for i in range(1,21)),x=20)
def dim(k,*p): return ['k alt+d d '+k]+['xy '+q for q in p]+['end','end']
S['dim-horizontal']=dim('h','20 20','80 20','50 40')
S['dim-vertical']=dim('v','20 20','20 80','40 50')
S['dim-diagonal']=dim('d','20 20','80 65','40 60')
S['dim-right-to-left']=dim('h','80 20','20 20','50 40')
S['line-negative']=tool('l','-100 -50 -20 -10',ends=2)
S['line-huge']=tool('l','0 0 100000 50000',ends=2)
S['line-not-whole']=tool('l','12.345 6.789 98.765 43.21',ends=2)
S['circle-tiny']=tool('c','10 10 10.05 10')
S['text-accents']=['k alt+d t','s .6','c 809 395','s .3','c 600 438','s .3','dc 500 358','t Crème brûlée ','k shift+Adiaeresis shift+Odiaeresis shift+Udiaeresis','t  äöüß ñ ç','k shift+Ccedilla','t  € £ µ ½','k Return','s .5','xy 50 50','s .2','dc 460 717','t 0','k Return','s .3','end','s .2']
SH=tool('p','40 40 90 40 90 60',ends=2)
def ed(*c): return SH+['all']+list(c)+['end','s .3','none']
S['shape']=SH
S['shape-moved']=ed('tool move','s .4','xy 40 40 60 70')
S['shape-copied']=ed('tool copy','s .4','xy 40 40 40 100')
S['shape-rotated-90']=ed('tool rotate','s .4','xy 40 40','s .3','ang 90')
S['shape-mirrored-x']=ed('tool mirrorx','s .4','xy 120 40','s .5','k n')
S['shape-mirrored-x-copy']=ed('tool mirrorx','s .4','xy 120 40','s .5','k y')
S['shape-mirrored-y-copy']=ed('tool mirrory','s .4','xy 40 90','s .5','k y')
S['shape-scaled-2']=ed('tool scale','s .6','t 2','c 456 424','s .4','xy 40 40')
S['shape-array-rect']=ed('tool array','s .6','dc 565 358','t 3','dc 565 398','t 2','c 475 463','s .4','xy 40 40 100 80')
S['shape-array-polar']=ed('tool polar','s .6','dc 560 343','t 3','dc 560 385','t 90','c 456 456','s .4','xy 120 120')
S['shape-deleted']=SH+tool('l','20 100 80 100',ends=2)+['none','tool delete','s .4','box 15 110 85 90','end','end','s .3']
S['shape-undone']=SH+tool('l','20 100 80 100',ends=2)+['k alt+u','s .5']
S['shape-undone']=SH+tool('l','20 100 80 100',ends=2)+['c 277 37','s .6']
S['change-layer-3']=ed('tool layer','s .8','c 416 358','s .2','c 464 501','s .5')
S['change-linetype-hidden']=ed('tool linetype','s .8','c 528 307','s .2','c 456 542','s .5')
TL=tool('l','20 20 60 20','60 20 60 60',ends=2)
S['two-lines']=TL
S['two-lines-joined']=TL+['all','tool join','s .6','end','s .3','none']
S['shape-stretched']=SH+['none','c 121 37','s .4','c 135 158','s .4','w 84 34 96 66','s .4','tool move','s .4','xy 90 40 120 40','end','s .3','none']
CI=tool('c','100 100 130 100')
S['circle-radius-changed']=CI+['none','tool entity','s .5','w 130 100','s .4','w 130 100','s .4','xy 150 100','end','s .3','none']
def inc(*places): 
    r=['k alt+d i','s 1','t C:\\n\\shape.cad','k Return','s 1']
    for p,a in places: r+=['xy '+p,'s .3','dc 460 717','t '+a,'k Return','s .5']
    return r+['end','s .4','none']
S['include-once']=inc(('100 100','0'))
S['include-two-turned']=inc(('100 100','0'),('200 100','90'))
TL=tool('l','20 20 60 20 60 60',ends=2)
S['two-lines']=TL
S['two-lines-joined']=TL+['none','tool join','s .6','w 40 20','s .4','w 60 40','s .4','end','s .3','none']
S['include-two-turned']=['k alt+d i','s 1','t C:\\n\\shape.cad','k Return','s 1','xy 100 100','s .4','w 140 100','s .6','xy 200 60','s .4','w 200 100','s .8','end','s .4','none']
S['change-text']=text(3,0,'HOLE')+['clear','tool text','s .6','w 55 52','s .8','k End BackSpace BackSpace BackSpace BackSpace','t NUT','c 400 447','s .6','end','s .3','clear','none']
DD=dim('d','20 20','80 65','40 60')
S['dim-text-along']=DD+['clear','dimset 1 3 0 0']
S['dim-text-above']=DD+['clear','dimset 2 3 0 0']
S['dim-accuracy-0']=DD+['clear','dimset 0 0 0 0']
S['dim-arrows-filled']=DD+['clear','dimset 0 3 1 0']
S['dim-arrows-ticks']=DD+['clear','dimset 0 3 3 0']
S['arrow-head-filled']=S['arrow']+['clear','dimset 0 3 0 1']
def unit(k): return dim('h','20 20','80 20','50 40')+['clear','c 229 37','c 260 58','s .8','c 693 228','s .4','c 450 %d'%(247+13*k),'s .4','c 458 568','s .6']
for n,k in (('inches-fraction',1),('feet',2),('cm',5),('m',6),('km',7)): S['unit-'+n]=unit(k)
def paper(x,y): return L+['clear','c 920 352','s .8','c %d %d'%(x,y),'s .3','c 445 583','s .8','k Home','s .5']
S['paper-a']=paper(353,226); S['paper-e']=paper(641,226); S['paper-a0']=paper(640,266)
S['many-objects']=tool('p','10 10 18 10 18 15',ends=2)+['all','tool array','s .6','dc 565 358','t 20','dc 565 398','t 15','c 475 463','s .4','xy 10 10 24 23','end','s 3','none','s 1']
S['angles-minutes']=L+['clear','c 229 37','c 260 58','s .8','c 348 334','s .3','c 458 568','s .6']
S['dim-auto-simplified']=['c 229 37','c 260 58','s .8','c 382 531','s .3','c 458 568','s .6']+dim('h','20 20','80 20','50 40')

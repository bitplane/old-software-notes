#!/usr/bin/env python3
"""gen.py C_DRIVE_DIR - one macro per test drawing in C:\\f, and list.tsv (name, pair, differs, what is drawn, commands)"""
import sys, os
DEF=['PARENT "A"','SETANGFORMAT 1 2 3 0','SETPOINTDEF 0 3','ARRSIZE 30 15 5 0 0','DIMPARM 35 1 0 25 5 25 25 0 "M" 5 "Arial" 30 10 "."','SETLINEDEF 1 1 0 0 0 0 0 0 0']
SET=['CHGCOORD "C"','UNITS 1 " mm"\nUNITS 0','NEWSCALE 13 1 [0,0]']
L='LINE [10,20] [60,45] [#]'
T='TEXT [10,20] "ABC 123" [#]'
def tp(h=100,lorg=1,w=0,ls=1,font='Arial',pen=1,ang=0,b=0,i=0,u=0,s=0,j=0,bal=0,pf=34,cs=0):
    return f'WTEXTPARM {h} {lorg} {w} 0 {ls} "{font}" {pen} {ang} {b} {i} {u} {s} {j} {bal} {pf} {cs}'
R='RECT [10,10] [50,40] [#]'
P='PLINE [0,0] [30,0] [30,20] [50,20] [#]'
H4='LINE [0,0] [60,0] [60,40] [0,40] [0,0] [#]'
HD=['LINE [0,0] [50,0] [#]','HDIM "F" [25,15] [0,0] [50,0] ! [#]']
def dp(ht=35,lf=25,nd=1,wp=5,g=25,o=25,tol=0,st='M',txp=5,font='Arial',al=30,aw=10,dc='.'): return f'DIMPARM {ht} {nd} 0 {lf} {wp} {g} {o} {tol} "{st}" {txp} "{font}" {al} {aw} "{dc}"'
BLK=['LINE [0,0] [20,0] [20,10] [0,0] [#]','SELECTNAME "* *"','BLOCK "FLAG" [0,0]']
D=[]
def d(name,cmds,what,pair='',diff='',settings=SET): D.append((name,(settings+DEF+cmds if settings is not None else cmds),what,pair,diff))
d('empty',[],'nothing drawn')
d('line',[L],'line (10,20)-(60,45), pen 1, line type 1, width 0, layer 0','empty','one line')
for n,l,p,w in [('pen3',1,3,'pen 3 (yellow)'),('pen8',1,8,'pen 8 (blue)'),('pen200',1,200,'pen 200'),('pen-bylayer',1,256,'pen 256 = by layer'),('type2',2,1,'line type 2'),('type3',3,1,'line type 3'),('type-bylayer',256,1,'line type 256 = by layer')]:
    d('line-'+n,[f'LINETYPE {l} {p}',L],'line (10,20)-(60,45)','line',w)
d('line-width7',['WIDTH 7',L],'line (10,20)-(60,45)','line','width 7 (0.7 mm)')
d('line-width20',['WIDTH 20',L],'line (10,20)-(60,45)','line','width 20 (2 mm)')
d('line-reversed',['LINE [60,45] [10,20] [#]'],'line (60,45)-(10,20)','line','ends the other way round')
d('line-two',[L,'LINE [10,30] [60,55] [#]'],'lines (10,20)-(60,45) and (10,30)-(60,55)','line','a second line')
d('line-two-swapped',['LINE [10,30] [60,55] [#]',L],'the same two lines','line-two','drawn in the other order')
d('line-chain',['LINE [0,0] [40,0] [40,30] [70,30] [#]'],'one LINE command through 4 points: 3 lines in one object')
d('line-separate',['PTLINE [0,0] [40,0] [40,30] [70,30] [#]'],'PTLINE: two separate lines','line-chain','PTLINE instead of LINE')
d('layer-walls',['NEWLAYER "WALLS"',L],'line on layer WALLS','line','layer')
d('layer-renamed',['NEWLAYER "WALLS"',L,'LAYNAME "WALLS" "DOORS"'],'line on layer WALLS, renamed DOORS','layer-walls','layer name')

d('layer-locked',['NEWLAYER "WALLS"',L,'LOCKLAYER "WALLS" 1'],'line on layer WALLS','layer-walls','layer locked')
d('layer-pen-type',['NEWLAYER "WALLS"',L,'SETLAYERDEF "WALLS" 1 0 8 2 0 1 1'],'line on layer WALLS','layer-walls','layer pen 8, line type 2 (SETLAYERDEF)')
d('layer-magnified',['NEWLAYER "WALLS"',L,'LAYERMAG "WALLS" 0.5'],'line on layer WALLS','layer-walls','layer magnification 0.5')
d('layer-three',[L,'NEWLAYER "WALLS"','LINE [10,30] [60,55] [#]','NEWLAYER "NOTES"','LINE [10,40] [60,65] [#]'],'one line each on layers 0, WALLS, NOTES')
d('layer-current-0',['NEWLAYER "WALLS"',L,'NEWLAYER "0"'],'line on layer WALLS','layer-walls','the current layer is 0 again')
d('layer-hidden',['NEWLAYER "WALLS"',L,'SETLAYERDEF "WALLS" 0 0 1 1 0 1 1','NEWLAYER "0"'],'line on layer WALLS, current layer 0','layer-current-0','layer WALLS hidden: nothing is shown')
d('point',['POINT [12,34] [#]'],'point (12,34)')
d('point-style-cross',['SETPOINTDEF 34 5','POINT [12,34] [#]'],'point (12,34)','point','point style 34 (cross in a circle), size 5')
d('rectangle',[R],'rectangle (10,10)-(50,40)')
d('circle',['CIR [20,10] [35,10] [#]'],'circle, centre (20,10), radius 15')
d('circle-r25',['CIR [20,10] [45,10] [#]'],'circle, centre (20,10), radius 25','circle','radius')
d('circle-rim-90',['CIR [20,10] [20,25] [#]'],'circle, centre (20,10), radius 15','circle','rim point given at 90 degrees')
d('circle-pen8-type2-width5',['LINETYPE 2 8','WIDTH 5','CIR [20,10] [35,10] [#]'],'circle, centre (20,10), radius 15','circle','pen 8, line type 2, width 5')
d('circles-concentric',['CIRDIA [0,0] "20 40 60" [#]'],'circles of diameter 20, 40 and 60 about (0,0)')
d('circle-two-points',['CIR2P [0,0] [40,0] [#]'],'circle on the diameter (0,0)-(40,0)')
d('arc-ccw',['ARC [30,0] [0,30] [-30,0] [#]'],'arc from (30,0) through (0,30) to (-30,0)')
d('arc-cw',['ARC [-30,0] [0,30] [30,0] [#]'],'arc from (-30,0) through (0,30) to (30,0)','arc-ccw','drawn clockwise')
d('arc-across-0',['ARC [0,-30] [30,0] [0,30] [#]'],'arc from (0,-30) through (30,0) to (0,30), so across 0 degrees','arc-ccw','quarter positions')
d('arc-by-radius',['ARCR [0,0] [40,0] 25 [#]'],'arc from (0,0) to (40,0), radius 25')
d('ellipse',['ELL [0,0] 80 0.5 0 [#]'],'ELL with 80, ratio 0.5, angle 0: ellipse about (0,0), 80 wide and 160 high')
d('ellipse-30deg',['ELL [0,0] 80 0.5 30 [#]'],'the same ellipse','ellipse','angle 30')
d('ellipse-ratio-025',['ELL [0,0] 80 0.25 0 [#]'],'the same ellipse','ellipse','ratio 0.25: 320 high')
d('ellipse-part',['ELLBIT [0,0] 80 0.5 0 [40,0] [0,20] [#]'],'the quarter of the ellipse from (40,0) to (0,80)','ellipse','only a part')
d('spline-circular',['SPLINE [0,0] [10,20] [30,-10] [50,10] [#]'],'circular spline through (0,0) (10,20) (30,-10) (50,10)')
d('spline-cubic',['CURVE 5 [0,0] [10,20] [30,-10] [50,10] [#]'],'cubic spline through the same points, 5 lines to a segment','spline-circular','CURVE instead of SPLINE')
d('polyline',[P],'polyline (0,0) (30,0) (30,20) (50,20)')
SL='SETLINEDEF {l} {p} {w} {c} {s} {f} {r} {g} {b}'
def sl(l=1,p=1,w=0,c=0,s=0,f=0,r=0,g=0,b=0): return SL.format(**locals())
d('polyline-closed',[sl(c=1),P],'the same polyline','polyline','closed')
d('polyline-width10',[sl(w=10),P],'the same polyline','polyline','width 10 (1 mm)')
d('polyline-bezier3',[P,'SELECTNAME "* *"',sl(s=1),'LINESTYLEAPPLY 0 0 0 0 1 0 0'],'the same polyline','polyline','spline type 1 (3 point Bezier)')
d('polyline-bezier4',[P,'SELECTNAME "* *"',sl(s=2),'LINESTYLEAPPLY 0 0 0 0 1 0 0'],'the same polyline','polyline','spline type 2 (4 point Bezier)')
d('polyline-solid',[sl(c=1,f=2,r=255),P],'the same polyline','polyline-closed','solid fill 255 0 0')
d('polyline-hatched',[sl(c=1,f=1,r=20,g=8,b=1),P],'the same polyline','polyline-closed','hatch 20, pen 8, scale 1')
d('polyline-bulged',['POLYBULGE [0,0] [60,0] 10 [60,40] 0 [60,40] [#]'],'polyline (0,0) (60,0) (60,40) with its corner rounded, radius 10')
d('line-arc-line',['BENTLINE [0,0] [60,0] 10 [60,40] 0 [60,40] [#]'],'the same outline','polyline-bulged','as separate line, arc and line')
d('parallel-lines',['LINE [0,0] [40,0] [#]','PARLL1 "Y" 5 3 [20,1] [#]'],'line (0,0)-(40,0) and parallel ones 5 apart')
# text
d('text',[tp(),T],'text "ABC 123" at (10,20), Arial, 10 mm high, label origin 1, pen 1')
d('text-abd',[tp(),'TEXT [10,20] "ABD 123" [#]'],'text "ABD 123"','text','one letter')
for n,k,w in [('height20',dict(h=200),'20 mm high'),('45deg',dict(ang=450),'angle 45'),('minus30deg',dict(ang=3300),'angle 330'),('pen8',dict(pen=8),'pen 8'),('bold',dict(b=1),'bold'),('italic',dict(i=1),'italic'),('underline',dict(u=1),'underlined'),('strikeout',dict(s=1),'struck out'),('width30',dict(w=30),'character width 3 mm'),('origin5',dict(lorg=5),'label origin 5'),('origin9',dict(lorg=9),'label origin 9'),('origin19',dict(lorg=19),'label origin 19'),('times',dict(font='Times New Roman',pf=18),'Times New Roman'),('courier',dict(font='Courier New',pf=49),'Courier New'),('bubble',dict(bal=1),'bubble round it')]:
    d('text-'+n,[tp(**k),T],'text "ABC 123" at (10,20)','text',w)
d('text-accents',[tp(),'TEXT [10,20] "\xc9t\xe9 \xe0 No\xebl \xf1 \xfc \xdf \xb0" [#]'],'text "\xc9t\xe9 \xe0 No\xebl \xf1 \xfc \xdf \xb0"')
d('text-blank',[tp(),'TEXT [10,20] " " [#]'],'a text of one space: the program keeps an empty object and no text')
d('text-long',[tp(h=30),'TEXT [10,20] "'+' '.join(f'word{n:02d}' for n in range(1,31))+'" [#]'],'one text of 209 letters, word01 to word30, 3 mm high')
for n,j in (('left',0),('centred',1),('right',2)):
    d('text-lines-'+n,[tp(j=j),'TEXT [10,60] "first line\\nsecond\\nthird" [#]'],'three lines of text, "first line", "second", "third"','text-lines-left' if j else '','justified '+n if j else '')
d('text-lines-spacing2',[tp(ls=2),'TEXT [10,60] "first line\\nsecond\\nthird" [#]'],'three lines of text','text-lines-left','line spacing 2')
# dimensions
d('dim-horizontal',HD,'line (0,0)-(50,0) and a horizontal dimension of it, text at (25,15)')
d('dim-vertical',['LINE [0,0] [0,50] [#]','VDIM "F" [25,25] [0,0] [0,50] ! [#]'],'line (0,0)-(0,50) and a vertical dimension, text at (25,25)')
d('dim-slope',['LINE [0,0] [40,30] [#]','SDIM "N" [0,0] [40,30] ! [10,30] [#]'],'line (0,0)-(40,30) and a slope dimension, text at (10,30)')
d('dim-slope-fixed-20deg',['LINE [0,0] [40,30] [#]','SDIM "Y" 20 "F" [10,30] [0,0] [40,30] ! [#]'],'the same, measured along 20 degrees','dim-slope','fixed angle')
d('dim-running',['LINE [0,0] [5,0] [#]','HDIM "R" [1,2] [0,0] [2,0] ! [5,0] ! [#]'],'running dimensions (0,0) (2,0) (5,0), in metres at 1:100',settings=['CHGCOORD "C"','UNITS 1 " m"','NEWSCALE 13 100 [0,0]'])
d('dim-chained',['LINE [0,0] [5,0] [#]','HDIM "C" [1,2] [0,0] [2,0] ! [5,0] ! [#]'],'chained dimensions (0,0) (2,0) (5,0), in metres at 1:100','dim-running','chained',settings=['CHGCOORD "C"','UNITS 1 " m"','NEWSCALE 13 100 [0,0]'])
d('dim-angle',['LINE [0,0] [40,0] [#]','LINE [0,0] [30,30] [#]','ADIM "Y" "Y" [20,0] [15,15] [30,0] [21,21] ! ! ! [#]'],'the angle of 45 degrees between two lines')
d('dim-arc-length',['ARC [30,0] [0,30] [-30,0] [#]','ADIM "N" "Y" [0,30] ! ! ! [#]'],'the length of the arc of arc-ccw')
d('dim-radius',['CIR [0,0] [30,0] [#]','RDIM [30,0] ! "Y" [#]'],'circle of radius 30 and a radial dimension, text on the arrow')
d('dim-radius-text-out',['CIR [0,0] [30,0] [#]','RDIM [30,0] ! "N" [50,20] [#]'],'the same','dim-radius','text at (50,20)')
d('dim-radius-arc',['ARC [30,0] [0,30] [-30,0] [#]','RDIM [0,30] ! "Y" [#]'],'radial dimension of an arc')
d('dim-ordinate',['ODIM "Y" [0,0] [0,20] [10,0] ! [30,0] ! [#]'],'ordinate dimensions of (10,0) and (30,0) from (0,0)')
d('dim-survey',['SURVEYDM [0,0] [40,30] [#]'],'survey dimension (0,0)-(40,30)')
d('dim-own-text',HD[:1]+['HDIM "F" [25,15] [0,0] [50,0] "WIDTH" [#]'],'as dim-horizontal','dim-horizontal','text "WIDTH" typed instead of the measure')
d('dim-text-height50',[dp(ht=50)]+HD,'as dim-horizontal','dim-horizontal','dimension text 5 mm high')
d('dim-decimals3',[dp(nd=3)]+HD,'as dim-horizontal','dim-horizontal','3 decimals')
d('dim-decimal-comma',[dp(nd=3,dc=',')]+HD,'as dim-horizontal','dim-decimals3','decimal comma')
d('dim-architectural',[dp(nd=3,st='A'),HD[0],'HDIM [25,15] [0,2] [0,0] [50,0] ! [#]'],'as dim-horizontal','dim-decimals3','architectural style')
d('dim-witness-pen8',[dp(nd=3,wp=8)]+HD,'as dim-horizontal','dim-decimals3','witness line pen 8')
# arrows and so on
A='ARROW [0,0] [30,20] [#30,20] [#]'
d('arrow',[A],'arrow from (0,0) to (30,20), default head')
d('arrow-size',['ARRSIZE 60 20 5 0 0',A],'the same arrow','arrow','head 6 by 2 mm instead of 3 by 1.5')
d('arrow-blob',['ARRSIZE 60 20 5 1 0',A],'the same arrow','arrow-size','blob')
d('arrow-slash',['ARRSIZE 60 20 5 0 1',A],'the same arrow','arrow-size','slash')
d('arrow-bent',['ARROW [0,0] [30,20] [60,20] [#60,20] [#]'],'arrow (0,0) (30,20) (60,20)')
d('balloon',['FITBALLN 0 1 "Y"','BALLOON [20,20] "A1" [#0,0] [#]'],'balloon "A1" at (20,20), balloon size 1')
d('balloon-size2',['FITBALLN 0 2 "Y"','BALLOON [20,20] "A1" [#0,0] [#]'],'balloon "A1" at (20,20)','balloon','balloon size 2 instead of 1 (FITBALLN)')
d('data-item',['DATA [10,20] "colour=green" "Y" [#]'],'data item "colour=green" at (10,20), visible')
d('data-item-hidden',['DATA [10,20] "colour=green" "N" [#]'],'the same data item','data-item','not visible')
# hatch
def hat(ix,ov,pen,sc,extra=()): return [f'STARTHATCHEX "HATCH1" {ix} {ov} {pen} {sc}',H4,*extra,'STARTPAT "AFTER"','PLOTHAT']
d('hatch-2',hat(2,1,1,1.0),'rectangle (0,0)-(60,40) filled with hatch 2, pen 1, scale 1')
d('hatch-5',hat(5,1,1,1.0),'the same','hatch-2','hatch 5')
d('hatch-pen8',['LINETYPE 1 8']+hat(2,1,8,1.0),'the same','hatch-2','pen 8 for outline and hatch')
d('hatch-own-pen',hat(2,0,1,1.0),'the same','hatch-2','pen from the pattern file')
d('hatch-scale2',hat(2,1,1,2.0),'the same','hatch-2','scale 2')
d('hatch-hole',hat(2,1,1,1.0,['CIR [30,20] [40,20] [#]']),'the same','hatch-2','a circular hole, centre (30,20), radius 10')
def sol(r,g,b,extra=()): return [f'STARTSOLID "SOLID1" {r} {g} {b}',H4,*extra,'STARTPAT "AFTER"','PLOTHAT']
d('solid-red',sol(255,0,0),'rectangle (0,0)-(60,40), solid fill 255 0 0')
d('solid-blue',sol(0,0,255),'the same','solid-red','colour 0 0 255')
d('solid-hole',sol(255,0,0,['CIR [30,20] [40,20] [#]']),'the same','solid-red','a circular hole, centre (30,20), radius 10')
# objects, symbols, blocks
d('object-two-lines',['STARTPAT "PAIR"',L,'LINE [10,30] [60,55] [#]'],'the two lines of line-two in an object PAIR','line-two','object name')
d('object-grouped',['BEGINGROUP "PAIR"',L,'LINE [10,30] [60,55] [#]'],'the same','object-two-lines','grouped')
d('object-parent',['PARENT "HOUSE"','STARTPAT "PAIR"',L,'LINE [10,30] [60,55] [#]'],'the same','object-two-lines','parent HOUSE')
S=['RECT [0,0] [10,10] [#]','LINE [0,0] [10,10] [#]']
d('symbol',S+['MAKESYM "BOX" [0,0] [0,0] [0,0] [-5,-5] [#15,15] " " " "'],'symbol BOX: square 10 by 10 and its diagonal, hook (0,0)')
d('symbol-attribute',S+['MAKESYM "BOX" [0,0] [0,0] [0,0] [-5,-5] [#15,15] "material" "wood" [5,12] " " " "'],'the same symbol','symbol','an attribute material = wood at (5,12)')
NS='NEWSYMFL "C:\\out\\symbol.drg" "Y" "N"'
d('symbol-placed',[NS,'ADDSYM "BOX" [20,20] 1 0'],'BOX from symbol.drg placed at (20,20)')
d('symbol-placed-twice',[NS,'ADDSYM "BOX" [20,20] 1 0','ADDSYM "BOX" [60,20] 1 0'],'BOX at (20,20) and (60,20)','symbol-placed','second one')
d('symbol-placed-90deg',[NS,'ADDSYM "BOX" [20,20] 1 90'],'BOX at (20,20)','symbol-placed','turned 90')
d('symbol-placed-scale2',[NS,'ADDSYM "BOX" [20,20] 2 0'],'BOX at (20,20)','symbol-placed','scale 2')
def ins(*a): return BLK+[f'INSERT "FLAG" [{x}] {sx} {sy} {r} [#]' for x,sx,sy,r in a]
d('block',BLK,'block FLAG (triangle (0,0) (20,0) (20,10)), not inserted')
d('block-inserted',ins(('40,20',1,1,0)),'FLAG inserted at (40,20)','block','one insert')
d('block-twice',ins(('40,20',1,1,0),('80,20',1,1,0)),'FLAG inserted at (40,20) and (80,20)','block-inserted','second insert')
d('block-30deg',ins(('40,20',1,1,30)),'FLAG at (40,20)','block-inserted','INSERT with 30: turned 30 clockwise')
d('block-uneven',ins(('40,20',2,1,0)),'FLAG at (40,20)','block-inserted','scale 2 by 1')
d('block-mirrored',ins(('40,20',-1,1,0)),'FLAG at (40,20)','block-inserted','scale -1 by 1')
d('block-nested',ins(('40,20',1,1,0))+['CIR [40,20] [45,20] [#]','SELECTNAME "* *"','BLOCK "OUTER" [40,20]','INSERT "OUTER" [100,50] 1 1 0 [#]'],'block OUTER holds an insert of FLAG and a circle; OUTER inserted at (100,50)')
d('line-of-symbols',BLK+['LINESYMBOL "FLAG" 10','LINE [0,0] [100,0] [#]'],'line (0,0)-(100,0) drawn with block FLAG every 10 mm')
# edits
SA='SELECTNAME "* *"'
d('line-moved',[L,SA,'MOVE [0,0] [10,5]'],'line drawn as in line, then moved by (10,5): (20,25)-(70,50)','line','moved')
d('line-turned',[L,SA,'ROTATE [0,0] "Y" 90 [#]'],'line turned 90 about (0,0)','line','turned')
d('rectangle-turned',[R,SA,'ROTATE [0,0] "Y" 30 [#]'],'rectangle turned 30 about (0,0)','rectangle','turned')
d('rectangle-scaled',[R,SA,'SCALE [0,0] "N" 2 3'],'rectangle scaled 2 by 3 about (0,0)','rectangle','scaled')
d('line-deleted',[L,'LINE [10,30] [60,55] [#]','CLEARSEL','SELECT [35,42.5] [#]','DELSELECT'],'line-two with the second line deleted','line','drawn and deleted a second line')
d('front-back',['LINETYPE 1 1',*sol(255,0,0)[:-1],'STARTSOLID "SOLID2" 0 0 255','LINE [30,20] [90,20] [90,60] [30,60] [30,20] [#]','STARTPAT "AFTER"','PLOTHAT'],'red rectangle (0,0)-(60,40), then blue (30,20)-(90,60) over it')
d('front-back-swapped',[*sol(255,0,0)[:-1],'STARTSOLID "SOLID2" 0 0 255','LINE [30,20] [90,20] [90,60] [30,60] [30,20] [#]','STARTPAT "AFTER"','CLEARSEL','SELECTNAME "A SOLID1"','MOVETOFRONT','PLOTHAT'],'the same','front-back','red one moved to the front')
# numbers and settings
d('line-negative',['LINE [-10,-20] [-60,-45] [#]'],'line (-10,-20)-(-60,-45)','line','signs')
d('line-decimals',['LINE [0.1,0.333333333] [60.123456789,45.987654321] [#]'],'line (0.1,0.333333333)-(60.123456789,45.987654321)','line','numbers')
d('line-large',['LINE [1000000,2000000] [1500000,2500000] [#]'],'line (1000000,2000000)-(1500000,2500000)','line','numbers')
d('line-small',['LINE [0.001,0.002] [0.006,0.0045] [#]'],'line (0.001,0.002)-(0.006,0.0045)','line','numbers')
def st(name,s,what,diff,pair='line',c=None): d(name,s[:3]+DEF+s[3:]+(c or [L]),what,pair,diff,None)
C='CHGCOORD "C"'
st('units-metres',[C,'UNITS 1 " m"','NEWSCALE 13 1000 [0,0]'],'line (10,20)-(60,45) in metres','metres, 1:1000')
st('units-metres-1-100',[C,'UNITS 1 " m"','NEWSCALE 13 100 [0,0]'],'line (10,20)-(60,45) in metres','1:100','units-metres')
st('units-inches',[C,'UNITS 2 " in"','NEWSCALE 13 1 [0,0]','LINE [1,2] [6,4.5] [#]'],'line (1,2)-(6,4.5) in inches','inches, a line in inches',c=[''])
st('units-feet-inches',[C,'UNITS 4 16','NEWSCALE 13 100 [0,0]'],'line (10,20)-(60,45)','feet and inches, 1:100')
st('units-decimal-feet',[C,"UNITS 5 \"'\"",'NEWSCALE 13 100 [0,0]'],'line (10,20)-(60,45)','decimal feet, 1:100','units-feet-inches')
st('units-own',[C,'UNITS 3 300 " bar"','NEWSCALE 13 100 [0,0]'],'line (10,20)-(60,45)','own unit " bar" of 300 mm, 1:100','units-feet-inches')
st('scale-1-10',[C,'UNITS 1 " mm"\nUNITS 0','NEWSCALE 13 10 [0,0]'],'line (10,20)-(60,45)','scale 1:10')
st('scale-2-1',[C,'UNITS 1 " mm"\nUNITS 0','NEWSCALE 13 0.5 [0,0]'],'line (10,20)-(60,45)','scale 2:1')
st('paper-a4',[C,'UNITS 1 " mm"\nUNITS 0','NEWSCALE 14 1 [0,0]'],'line (10,20)-(60,45)','A4')
st('paper-a3-portrait',SET+['SETPORTRAIT 1'],'line (10,20)-(60,45)','portrait')
st('paper-own-300x200',SET+['SETPAPEREXTENTS 300 200'],'line (10,20)-(60,45)','paper 300 by 200 mm')
st('coordinates-surveyor',['UNITS 1 " m"','NEWSCALE 13 1000 [0,0]','REM'],'line [10,20]-[60,45]: first number to the left, second down','surveyor (southern) coordinates','units-metres')
st('coordinates-surveyor-north',['UNITS 1 " m"','NEWSCALE 13 1000 [0,0]','REM','HEMISPHR "N"'],'line [10,20]-[60,45]','northern hemisphere','coordinates-surveyor')
st('coordinates-northing-first',['UNITS 1 " m"','NEWSCALE 13 1000 [0,0]','REM','SETNORTHEAST 1'],'line [10,20]-[60,45]','northing first','coordinates-surveyor')
st('angle-format-dms',SET+['SETANGFORMAT 3 0 12 1'],'line (10,20)-(60,45)','angles in degrees, minutes, seconds, clockwise from 12 o\'clock')
st('grid',SET+['GRID 10 5 1 8 1'],'line (10,20)-(60,45)','grid 10 by 5, pen 8, shown')
st('isometric',SET+['ISODRAW "Y"'],'line (10,20)-(60,45)','isometric drawing mode')
st('description',SET+['DESCRIP "Garden gate" "Draughtsperson" "Workshop"'],'line (10,20)-(60,45)','description "Garden gate" "Draughtsperson" "Workshop"')
# geometry
d('geometry-cross',['GCROSS [20,10] [#]'],'construction cross at (20,10)')
d('geometry-line-30deg',['GLINESLP [20,10] 30 [#]'],'construction line through (20,10) at 30 degrees','geometry-cross','kind')
d('geometry-line-two-points',['GLINEPP [0,0] [40,30] [#]'],'construction line through (0,0) and (40,30)')
d('geometry-circle',['GCIR [20,10] [35,10] [#]'],'construction circle, centre (20,10), radius 15')
d('geometry-circle-r25',['GCIR [20,10] [45,10] [#]'],'construction circle, radius 25','geometry-circle','radius')
d('bitmap',['LOADBITMAP "C:\\in\\tiles.bmp" 1 1 1 0 [10,60]'],'our picture tiles.bmp (32 by 24 dots, 1 mm a dot), top left corner (10,60)')
d('bitmap-placeholder',['LOADBITMAP "C:\\in\\tiles.bmp" 1 1 0 0 [10,60]'],'the same','bitmap','shown as a frame only')
d('everything',[L,'NEWLAYER "SHAPES"','LINETYPE 1 8',R,'CIR [90,25] [105,25] [#]','ARC [150,10] [135,25] [120,10] [#]','ELL [90,70] 40 0.5 30 [#]','LINETYPE 2 5','PLINE [10,60] [40,60] [40,80] [60,80] [#]','POINT [70,70] [#]','NEWLAYER "NOTES"','LINETYPE 1 1',tp(),'TEXT [10,100] "ABC 123" [#]','HDIM "F" [30,-10] [10,10] [50,10] ! [#]','ARROW [120,60] [150,80] [#150,80] [#]','STARTSOLID "SOLID1" 255 0 0','LINE [120,90] [150,90] [150,110] [120,110] [120,90] [#]','STARTHATCHEX "HATCH1" 2 1 8 1.0','LINE [80,90] [110,90] [110,110] [80,110] [80,90] [#]','STARTPAT "AFTER"'],'line, rectangle, circle, arc, ellipse, dashed polyline, point, text, dimension, arrow, solid and hatched rectangle on layers 0, SHAPES and NOTES')
d('lines-300',['I=0','WHILE (I<300)',' {',' X=INT(I/15)*12-120',' Y=(I%15)*8-60',' LINE [X,Y] [X+10,Y+5] [#]',' I=I+1',' }'],'300 lines in 20 columns of 15: (x,y)-(x+10,y+5), x from -120 by 12, y from -60 by 8')
if __name__=='__main__':
    c=sys.argv[1]
    for k in ('f','out','in','dxf','dwg','cex','dos','mac','txt'): os.makedirs(f'{c}/{k}',exist_ok=True)
    with open(f'{c}/f/list.tsv','w',encoding='utf-8') as t:
        for n,cm,w,p,df in D:
            end=['CLEARSEL',f'STORE "C:\\out\\{n}.drg" [0,0] [#]',f'IMPORTEXP "M" "Y" "* *" "C:\\mac\\{n}.mac"',f'DUMPDATA "*" "* *" "Y" "C:\\txt\\{n}.txt"']+[f'WRITEANYFILE "C:\\{x}\\{n}.{x}" "Y" !' for x in ('cex','dxf','dwg')]+[f'WRITEDOSALLY "C:\\dos\\{n}.drg" [0,0] [#]']
            if n=='coordinates-surveyor' or n.startswith('coordinates'): end[1]=f'STORE "C:\\out\\{n}.drg"'; end[-1]=f'WRITEDOSALLY "C:\\dos\\{n}.drg"'
            open(f'{c}/f/{n}.mac','w',newline='\r\n',encoding='cp1252').write('\n'.join(['DELALL "NO"','DELGEOM "YES"']+[x for x in cm if x and x!='REM']+end)+'\n')
            t.write('\t'.join([n,p,df,w,' | '.join(cm).replace('\n',' | ')])+'\n')
    import struct
    px=b''.join(b''.join((b'\0\0\xff' if (x//8+y//8)%2 else b'\xff\xff\xff') if x else b'\0\0\0' for x in range(32)) for y in range(24))
    open(f'{c}/in/tiles.bmp','wb').write(b'BM'+struct.pack('<IHHI',54+len(px),0,0,54)+struct.pack('<IiiHHIIiiII',40,32,24,1,24,0,len(px),2835,2835,0,0)+px)
    print(len(D),'macros')

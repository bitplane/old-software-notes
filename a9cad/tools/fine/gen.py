# makes the drawings: python3 -B gen.py NAME... (A9CAD must be running, see drv.py; names are the keys of R)
import sys,os,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from drv import *
R={}
def d(f): R[f.__name__.replace('_','-')]=f; return f
def base(): draw('line','1,1','9,5')
def lineprop(field,fn):
    base(); selall(); fn(LINE[field])
# ---- batch 1: the base line and one property each
@d
def empty(): pass
@d
def base_line(): base()
@d
def line_color_30():
    base(); selall(); dots(LINE['color']); colordlg(30)
def ltype(name):
    base(); selall(); dots(LINE['linetype']); linetypedlg(name)
@d
def line_dashdot(): ltype('DASHDOT')
@d
def line_center(): ltype('CENTER')
@d
def line_dashdot_ltscale():
    ltype('DASHDOT'); docset(); c(90,76,0.8); dc(300,143); k('ctrl+a'); ty('0.25'); docok()
@d
def line_lineweight_211():
    base(); selall(); dots(LINE['lineweight']); c(600,294,0.4); k('End'); c(543,504,1)
@d
def line_penwidth():
    base(); selall(); setval(LINE['penwidth'],'0.25')
def newlayer(name):
    layermgr(); c(500,261,0.4); ty(name); c(284,261,0.8); c(744,565,1.2)
@d
def line_layer_walls():
    newlayer('Walls'); base()
@d
def line_layer_accented():
    newlayer('Wände é'); base()
@d
def line_color_byblock():
    docset(); c(90,76,0.8); c(170,135,1); c(356,113,0.5); c(312,335,0.8); docok(); base()
# ---- batch 2: things done to the base line
def both(): base(); draw('line','1,5','9,1')
@d
def line_moved(): base(); selall(); mod('move','0,0','10,5')
@d
def line_copied(): base(); selall(); mod('copy','0,0','0,3')
@d
def line_rotated_90(): base(); selall(); mod('rotate','1,1','90')
@d
def line_scaled_2(): base(); selall(); mod('scale','1,1','2')
@d
def line_mirrored_keep(): base(); selall(); mod('mirror','0,0','0,1','n')
@d
def line_mirrored_delete(): base(); selall(); mod('mirror','0,0','0,1','y')
@d
def line_erased():
    both(); s=prep((1,1,9,5)); c(*s((3,4)),0.8); mod('erase'); w(0.5)
@d
def line_offset():
    base(); s=prep((1,1,9,5)); mod('offset'); c(*s((5,3)),0.8); cmd('1'); c(*s((3,4)),0.8)
@d
def line_broken():
    base(); s=prep((1,1,9,5)); mod('breakk'); c(*s((7,4)),0.8); cmd('3,2'); cmd('5,3')
@d
def line_trimmed():
    base(); draw('line','5,0','5,6'); s=prep((1,0,9,6)); mod('trim'); c(*s((5,5)),0.8); rc(700,200); c(*s((7,4)),0.8); rc(700,200)
@d
def line_extended():
    draw('line','1,1','3,2'); draw('line','9,0','9,6'); s=prep((1,0,9,6)); mod('extend'); c(*s((9,3)),0.8); rc(700,200); c(*s((2.5,1.75)),0.8); rc(700,200)
@d
def lines_unjoined():
    draw('line','0,0','4,0'); draw('line','4,0','4,3')
@d
def lines_joined():
    lines_unjoined(); s=prep((0,0,4,3)); mod('join'); c(*s((2,0)),0.8); c(*s((4,1.5)),0.8); rc(700,200)
@d
def line_negative(): draw('line','-12.5,-7.25','-0.125,-0.5')
@d
def line_far(): draw('line','1000000,2000000','1000004,2000003')
@d
def line_tiny(): draw('line','0,0','0.00004,0.00003')
@d
def line_decimals(): draw('line','0.123456789,1.000000001','3.14159265358979,2.71828182845905')
# ---- batch 3: shapes and fills
def rect(): draw('rectangle','0,0','6,4')
def fill(mode,color=None,bk=None):
    # mode: 1 Solid, 2 BDiagonal, 3 Cross, 4 DiagCross, 5 FDiagonal, 6 next in the list
    selall()
    if color is not None: dots(3); colordlg(color); selall()
    if bk is not None: dots(2); colordlg(bk); selall()
    combo(4,mode,max(0,mode-5))
@d
def rectangle_base(): rect()
@d
def rectangle_hatch_bdiagonal(): rect(); fill(2)
@d
def rectangle_hatch_fdiagonal(): rect(); fill(5)
@d
def rectangle_hatch_diagcross(): rect(); fill(4)
@d
def rectangle_hatch_horizontal(): rect(); fill(6)
@d
def rectangle_hatch_vertical(): rect(); fill(7)
@d
def rectangle_solid_fillcolor_5(): rect(); fill(1,color=5)
@d
def rectangle_hatch_bdiagonal_bkcolor_2(): rect(); fill(2,bk=2)
@d
def circle_in_solid_rectangle():
    rect(); fill(1,color=5); draw('circle','3,2','1')
@d
def rectangle_penwidth(): rect(); selall(); setval(9,'0.25')
@d
def arc_300_60(): draw('arc','0,0','5','300','60')
@d
def arc_90_0(): draw('arc','0,0','5','90','0')
@d
def ellipse_other_axis_longer(): draw('ellipse','0,0','2,0','4')
@d
def point_typed():
    tool('point'); w(0.3); tool('point'); c(300,300,0.8); k('Escape'); selall(); setval(7,'2'); selall(); setval(8,'3')
@d
def point_style():
    docset(); c(373,76,0.8); c(396,144,0.8); c(300,188,0.8); dc(320,199); k('ctrl+a'); ty('0.5'); docok()
    tool('point'); w(0.3); tool('point'); c(300,300,0.8); k('Escape'); selall(); setval(7,'2'); selall(); setval(8,'3')
@d
def line_pasted():
    base(); s=prep((1,1,9,5)); c(62,38,0.6); c(86,125,1); c(*s((5,3)),0.8); rc(700,200); k('Escape')
    c(62,38,0.6); c(86,144,1); cmd('3,7')
@d
def line_undone():
    base(); draw('line','1,5','9,1'); c(62,38,0.6); c(86,62,1)
# ---- batch 4: text
def txt(s='Base',at='0,0'): draw('text',at,'0',s)
def tp(i,v): txt(); selall(); setval(i,v)
def tc(i,n): txt(); selall(); combo(i,n)
@d
def text_base(): txt()
@d
def text_height_2_5(): tp(9,'2.5')
@d
def text_color_1(): txt(); selall(); dots(1); colordlg(1)
@d
def text_lowercase(): tp(10,'Base lower')
@d
def text_accents(): tp(10,'Grüße é à ñ Ø ° ± µ')
@d
def text_long(): tp(10,'The quick brown fox jumps over the lazy dog. '*6+'END')
@d
def text_empty():
    txt(); selall(); c(940,row(10),0.5); k('ctrl+a'); k('Delete'); k('Return',t=0.8)
@d
def text_h_center(): tc(2,1)
@d
def text_h_right(): tc(2,2)
@d
def text_h_aligned(): tc(2,3)
@d
def text_h_fit(): tc(2,4)
@d
def text_v_baseline(): tc(12,0)
@d
def text_v_top(): tc(12,2)
@d
def text_v_center(): tc(12,3)
@d
def text_rotation_90(): tp(8,'1.570796326795')
@d
def text_penwidth(): tp(7,'0.1')
@d
def line_after_settings_ok():
    docset(); docok(); base()
# ---- batch 5: blocks made by Paste
def two():
    base(); draw('circle','5,1','1'); return prep((1,0,9,5))
def copy_two(s):
    c(62,38,0.6); c(86,125,1); c(*s((5,3)),0.8); c(*s((6,1)),0.8); rc(700,200); k('Escape')
def paste(at): c(62,38,0.6); c(86,144,1); cmd(at)
@d
def group_unpasted(): two()
@d
def group_pasted(): s=two(); copy_two(s); paste('13,1')
@d
def group_pasted_twice(): s=two(); copy_two(s); paste('13,1'); paste('25,1')
def only():            # the pasted group alone, inserted at 13,1
    s=two(); copy_two(s); selall(); mod('erase'); paste('13,1')
@d
def insert_base(): only()
@d
def insert_rotated_90(): only(); selall(); mod('rotate','13,1','90')
@d
def insert_scaled_2(): only(); selall(); mod('scale','13,1','2')
@d
def insert_mirrored(): only(); selall(); mod('mirror','11,0','11,1','y')
@d
def insert_exploded():
    only(); s=prep((13,1,21,6)); mod('explode'); c(*s((17,4)),0.8); rc(700,200)
@d
def insert_nested():
    only(); draw('line','13,8','21,8'); s=prep((13,1,21,8)); c(62,38,0.6); c(86,125,1); c(*s((17,8)),0.8); c(*s((17,4)),0.8); rc(700,200); k('Escape'); paste('25,1')
# ---- batch 6: dimensions, styles, settings, everything
def dim(): draw('dimaligned','0,0','8,6','2,6')
def dstyle(pos,val):
    dimstyle(); dc(*pos); k('ctrl+a'); ty(val); c(321,417,1.2)
@d
def dim_base(): dim()
@d
def dim_textheight_arrow():
    dimstyle(); dc(365,302); k('ctrl+a'); ty('0.6'); dc(143,182); k('ctrl+a'); ty('0.5'); c(321,417,1.2); dim()
@d
def dim_precision_1(): dstyle((154,269),'1'); dim()
@d
def dim_tolerance(): dimstyle(); c(35,417,0.5); c(321,417,1.2); dim()
@d
def settings_geometry():
    docset(); c(232,77,0.8)
    for (x,y),v in (((170,156),'2'),((170,180),'3'),((170,260),'0.5'),((170,284),'0.25'),((345,164),'2'),((345,188),'4'),((345,212),'-100'),((345,236),'-50'),((345,260),'100'),((345,284),'50')):
        dc(x,y); k('ctrl+a'); ty(v)
    docok(); base()
@d
def lines_300():
    k('Escape'); tool('line'); tool('line')
    for i in range(301): ty('%d,%d'%(i//2, 10 if i%4 in(1,2) else 0),0.05); k('Return',t=0.12)
    k('Escape')
@d
def mix():
    rect(); fill(2); k('Escape'); draw('circle','10,2','2'); draw('arc','16,2','2','0','180'); draw('ellipse','22,2','25,2','1')
    draw('polyline','0,6','2,9','4,6','6,9','RC'); newlayer('Notes'); txt('Mixed drawing','8,6'); dim_at()
def dim_at(): draw('dimaligned','0,0','6,0','3,-2')
@d
def text_style_new():
    textstyle(); c(229,124,1.2); ty('NOTE'); k('Return',t=1); c(170,121,0.8); c(100,153,0.8); c(138,238,1); shot(W+'/shots/style0.png','600x420+0+0'); c(80,310,1); shot(W+'/shots/style1.png','600x420+0+0'); w(0.3)
    c(398,210,1); c(388,64,1); shot(W+'/shots/style.png','600x420+0+0'); c(398,250,1.2); txt()
@d
def text_style_italic():     # as text_style_new, with the Italic box ticked
    textstyle(); c(229,124,1.2); ty('NOTE'); k('Return',t=1); c(170,121,0.8); c(100,153,0.8); c(97,285,0.5); c(398,210,1); c(388,64,1); c(398,250,1.2); txt()

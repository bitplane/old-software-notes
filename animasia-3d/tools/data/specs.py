BOOT='w 20; k Return; w 30; s boot; dc 601 84; w 8; dc 215 72; w 160; oa n; w 60'
OPEN_FIRST='oa w; w 10; oa o; w 14; c 476 87; w 6; dc 287 97; w 22; s open2; dc 250 98; w 90; s reopen'
OPEN={}
# tools
def tool(x,y): return f'c {x} {y}; w 1.5'
PTR=tool(80,46); LINK=tool(80,70); UNLINK=tool(48,70)
BOXT=tool(80,106); PATH=tool(48,94); POLY=tool(80,94); OVAL=tool(48,82)
def rect(x1,y1,x2,y2): return f'{BOXT}; d {x1} {y1} {x2} {y2}; w 4'
def click(x,y): return f'c {x} {y}; w 2.5'
COL=(188,252,316)
ROW=dict(pos=57,ori=67,size=77,col=87,fov=107,amb=117,body=127,hil=137,gloss=147,hcol=157,inten=167,opac=177)
def info(*edits,shot=None):
    o=['oa i; w 18']
    for row,col,val in edits: o.append(f'd {COL[col]-25} {ROW[row]} {COL[col]+34} {ROW[row]}; w .8; t {val}; w .8')
    if shot: o.append(f's {shot}')
    o.append('c 596 198; w 8')
    return '; '.join(o)
def pos(x,y,z=None):
    e=[('pos',0,x),('pos',1,y)]
    if z is not None: e.append(('pos',2,z))
    return info(*e)
def save(name): return f's drawn; oa s; w 14; c 444 76; w 6; dc 287 97; w 22; dc 236 164; w 1.5; t {name}; w 2; s name; k Return; w 45; s saved'
def settime(s,f='00'):
    return f'p 604 22; w .7; r 660 34; w 3; dc 402 40; w .8; t {s}; w 1; c 496 40; w 6'
def menu(x,y,then=2,ix=None):
    IX={86:130,134:200,262:290,340:390,414:470,472:500,535:560,604:660}
    return f'p {x} 22; w .7; r {ix or IX[x]} {y}; w {then}'
# two rectangles: 1 at (-15,40,0), 2 at (15,40,0)
C1=(287,104); C2=(457,104)
def two(): return '; '.join([rect(267,94,307,114), PTR, click(287,104), pos(-15,40), 'oa i; w 18; s info1; c 596 198; w 8',
    rect(437,94,477,114), PTR, click(157,190), click(457,104), pos(15,40), click(157,190)])
def link(child,parent): return f'{LINK}; d {child[0]} {child[1]} {parent[0]} {parent[1]}; w 5; {PTR}; {click(157,190)}'
SPECS={}
def d(name,*steps): SPECS[name]='; '.join(list(steps)+[save(name)])
d('two.rects', two())
d('link.2.to.1', two(), link(C2,C1))
# appended to specs.py
DESEL=click(157,190)
def settime(s): return f'p 604 22; w .7; r 660 34; w 3; dc 402 40; w .8; t {s}; w 1; c 496 40; w 7'
R=(372,104); R3=(372,141)
def one(): return '; '.join([rect(352,94,392,114), PTR, click(*R), pos(0,40,0)])
def third(): return '; '.join([rect(352,131,392,151), PTR, DESEL, click(*R3), pos(0,25,0), DESEL])
def sel(c): return DESEL+'; '+click(*c)
def linked(): return two()+'; '+link(C2,C1)
# links
d('three.rects', two(), third())
d('link.1.to.2', two(), link(C1,C2))
d('unlinked', linked(), UNLINK, 'c 249 163; w 2; c 476 185; w 8', DESEL)
d('link.chain', two(), third(), link(R3,C2), link(C2,C1))
d('link.siblings', two(), third(), link(C2,C1), link(R3,C1))
for nm,y in (('noinh.ori.ori',142),('noinh.pos.ori',154),('noinh.pos.siz',166),('noinh.siz.siz',178)):
    d(nm, linked(), sel((457,104)), menu(340,y,4), DESEL)
d('two.moved', two(), sel(C1), pos(-15,50), DESEL)
d('link.par.moved', linked(), sel(C1), pos(-15,50), DESEL)
d('link.chi.moved', linked(), sel(C2), info(('pos',1,10),shot='li'), DESEL)
d('two.turned', two(), sel(C1), info(('ori',2,30)), DESEL)
d('link.par.turned', linked(), sel(C1), info(('ori',2,30)), DESEL)
d('link.par.sized', linked(), sel(C1), info(('size',0,200),('size',1,200)), DESEL)
# animation
d('one.rect', one(), DESEL)
d('time.1s', one(), DESEL, settime('01'))
def at1(name,*ed,pre=()): d(name, one(), *pre, settime('01'), *ed, DESEL)
at1('key.pos.1s', pos(10,40))
at1('key.pos.at0', pos(10,40), settime('00'))
d('key.pos.2s', one(), settime('02'), pos(10,40), DESEL)
d('key.pos.1s2s', one(), settime('01'), pos(10,40), settime('02'), pos(-10,40), DESEL)
at1('key.ori.1s', info(('ori',2,90)))
at1('key.size.1s', info(('size',0,200)))
at1('key.color.1s', info(('col',1,0),('col',2,0)))
at1('key.vis.1s', 'oa i; w 18; c 171 97; w 3; c 596 198; w 8')
at1('key.opac.1s', info(('opac',0,50)))
at1('tween.off', pos(10,40), pre=(menu(604,46,3),))
for nm,y in (('mark.pos.1s',142),('mark.ori.1s',154),('mark.size.1s',166),('mark.color.1s',178)):
    at1(nm, menu(604,y,5))
d('link.key.par', linked(), settime('01'), sel(C1), pos(-15,50), DESEL)
d('key.par', two(), settime('01'), sel(C1), pos(-15,50), DESEL)
at1('key.cam.movein', menu(472,106,8))
d('cam.movein', one(), DESEL, menu(472,106,8))
# object info, one value each (pairs of one.rect)
def v(name,*ed): d(name, one(), info(*ed), DESEL)
v('rect.moved', ('pos',0,10))
v('rect.far', ('pos',0,1000), ('pos',1,-500), ('pos',2,250.5))
v('rect.turned.z', ('ori',2,30))
v('rect.turned.xyz', ('ori',0,30), ('ori',1,45), ('ori',2,60))
v('rect.sized', ('size',0,200), ('size',1,50))
v('rect.size.neg', ('size',0,-100))
v('rect.color', ('col',1,50), ('col',2,0))
v('rect.fov', ('fov',0,30))
v('rect.ambient', ('amb',0,25))
v('rect.bodyrefl', ('body',0,75))
v('rect.hilight', ('hil',0,80))
v('rect.gloss', ('gloss',0,10))
v('rect.hlcolor', ('hcol',1,0), ('hcol',2,0))
v('rect.intensity', ('inten',0,2))
v('rect.opacity', ('opac',0,50))
d('rect.hidden', one(), 'oa i; w 18; c 171 97; w 3; c 596 198; w 8', DESEL)
d('rect.red', one(), 'c 65 185; w 5', DESEL)
d('rect.green', one(), 'c 85 193; w 5', DESEL)
# attribute switches
for nm,y in (('rect.boxed',34),('rect.outline',58),('rect.surfcolor',70),('rect.selfillum',82),('rect.forcesolid',118),('rect.forcehollow',130)):
    d(nm, one(), menu(340,y,5), DESEL)
# objects
d('empty', 'w 1')
d('path.open', PATH, click(332,114), click(372,74), click(412,114), 'k Return; w 4', PTR, DESEL)
d('poly.triangle', POLY, click(332,114), click(372,74), click(412,114), 'k Return; w 4', PTR, DESEL)
d('oval', OVAL, 'd 372 104 412 124; w 5', PTR, DESEL)
d('mesh', tool(48,106), 'd 352 94 392 114; w 6', PTR, DESEL)
def shape(name,*t): d(name, one(), *t, DESEL)
shape('box', 'c 80 118; w 8')
shape('cone', 'c 48 130; w 8')
shape('bevel', 'c 80 154; w 8')
def pts(*p): return 'kd Option / Solid Apple; w .5; '+f'{click(*p[0])}; kd Shift; w .3; '+'; '.join(click(*q) for q in p[1:])+'; ku Shift; ku Option / Solid Apple; w .5'
shape('lathe', pts((352,94),(352,114)), 'c 80 130; w 12')
shape('spiral', 'kd Option / Solid Apple; w .5; c 352 94; w 3; ku Option / Solid Apple; w .5', 'c 48 142; w 15')
shape('ring', 'kd Option / Solid Apple; w .5; c 352 94; w 3; ku Option / Solid Apple; w .5', 'c 80 142; w 12')
d('rect.deleted', two(), sel(C2), 'k Backspace; w 8', DESEL)
d('rect.copied', one(), 'oa c; w 8; oa v; w 10', DESEL)
d('many.64', one(), 'oa a; w 3; oa c; w 6; oa v; w 8; oa a; w 4; oa c; w 8; oa v; w 10; oa a; w 6; oa c; w 10; oa v; w 14; oa a; w 8; oa c; w 14; oa v; w 20; oa a; w 10; oa c; w 20; oa v; w 30; oa a; w 12; oa c; w 30; oa v; w 45', DESEL)
d('to.paths', one(), menu(262,118,6), DESEL)
d('to.surfaces', PATH, click(332,114), click(372,74), click(412,114), 'k Return; w 4', PTR, sel((352,94)), menu(262,130,6), DESEL)
d('subdivided', one(), menu(262,106,6), DESEL)
d('fused', two(), DESEL, 'oa a; w 4', menu(262,166,8), DESEL)
d('fixed', one(), info(('size',0,200)), menu(262,154,8), DESEL)
# view and world settings (pairs of one.rect)
d('view.solids', one(), DESEL, menu(535,46,10))
d('view.top', one(), DESEL, 'oa 3; w 10')
d('view.white', one(), DESEL, menu(535,118,8))
d('view.shadeless', one(), DESEL, menu(535,58,8))
d('persp.off', one(), DESEL, menu(472,154,8))
d('camera.added', one(), DESEL, menu(472,190,8))
d('names.shown', one(), DESEL, menu(262,70,6))
d('centers.shown', one(), DESEL, menu(262,46,6))
d('tween.pref.off', one(), DESEL, menu(604,46,3))
d('fps.10', one(), DESEL, 'c 114 46; w 7; p 460 91; w .7; r 460 162; w 4; s tl; c 57 76; w 6')

# ---- 1 Jan 2027 (claude-sonnet): redone and added ----
def m(x,y,then=6): 
    item={262:290,472:500,535:560,340:390,90:130}[x]
    return f'p {x} 22; w .7; r {item} {y}; w {then}'
OPT='Option / Solid Apple'
def onept(x=353,y=95.5): return f'{PTR}; w 1; kd {OPT}; w .5; c {x} {y}; w 1.2; ku {OPT}; w .5'
def twopts(): return f'{PTR}; w 1; kd {OPT}; w .5; c 353 95.5; w 1.2; kd Shift; w .3; c 353 114; w 1; ku Shift; ku {OPT}; w .5'
v('rect.fov', ('fov',1,30))
v('rect.ambient', ('amb',1,25))
v('rect.bodyrefl', ('body',1,75))
v('rect.hilight', ('hil',1,80))
v('rect.gloss', ('gloss',1,10))
v('rect.intensity', ('inten',1,2))
v('rect.opacity', ('opac',1,50))
at1('key.opac.1s', info(('opac',1,50)))
v('rect.fraction', ('pos',0,0.5), ('pos',1,-0.25), ('pos',2,0.001))
d('rect.fhollow', one(), menu(340,130,5), DESEL)
d('fps.10', one(), DESEL, 'c 114 46; w 7; p 460 91; w 1; r 460 114; w 4; s tl; c 57 76; w 6')
d('lathe', one(), twopts(), 'c 80 130; w 12', DESEL)
d('spiral', one(), onept(), 'c 48 142; w 20', DESEL)
d('ring', one(), onept(), 'c 80 142; w 15', DESEL)
d('subdiv.box', one(), 'c 80 118; w 8', m(262,106), DESEL)
SPECS['link.par.sized']='; '.join([linked()])+' || '+'; '.join([sel(C1), info(('size',0,200),('size',1,200)), DESEL])+' || '+save('link.par.sized')
def tri(): return '; '.join([POLY, click(332,114), click(372,74), click(372,114), 'k Return; w 4', PTR])
d('triangle.right', tri(), DESEL)
d('tri.flip.lr', tri(), m(262,142,8), 'c 280 94; w 1.5; c 408 136; w 8', DESEL)
d('tri.flip.tb', tri(), m(262,142,8), 'c 280 105; w 1.5; c 408 136; w 8', DESEL)
d('rect.renamed', one(), m(262,82,8), 't Box of ours 123; w 2; c 420 105; w 8', DESEL)
def light(y): return '; '.join([m(262,178,8), f'c 212 {y}; w 1.5; c 362 154; w 8; c 470 154; w 8'])
d('light.direct', one(), DESEL, light(85))
d('light.radial', one(), DESEL, light(96))
d('light.spot', one(), DESEL, light(107))
d('cam.fov.20', one(), DESEL, m(472,166,8), 't 20; w 1; c 406 115; w 8')
d('cam.moveout', one(), DESEL, m(472,118,8))
d('path.extruded', rect(352,94,392,114), PTR, DESEL, PATH, click(452,134), click(492,84), click(532,134), 'k Return; w 4', PTR, DESEL,
  click(372,94), 'kd Command / Open Apple; w .5; c 372 104; w 1.5; ku Command / Open Apple; w .5; kd Shift; w .3; c 492 84; w 1.5; ku Shift; w .5; s sel2; c 48 118; w 15', DESEL)
d('rect.in.rect', POLY, click(292,134), click(292,74), click(452,74), click(452,134), click(372,134), click(372,114), click(412,114), click(412,94), click(332,94), click(332,114), click(372,114), click(372,134), 'k Return; w 6', PTR, DESEL)
d('everything', one(), DESEL, OVAL, 'd 472 104 512 124; w 5', PATH, click(232,114), click(252,74), click(292,114), 'k Return; w 4',
  POLY, click(232,154), click(262,134), click(292,154), 'k Return; w 4', BOXT, 'd 432 134 492 154; w 5', PTR, 'c 85 193; w 4', DESEL, light(96))
SPECS['empty']=f"s drawn; p 90 22; w .7; r 130 82; w 14; c 444 76; w 6; dc 287 97; w 22; dc 236 164; w 1.5; t empty; w 2; s name; k Return; w 45; s saved"
def light(y): return '; '.join([m(262,178,8), f'c 212 {y}; w 1.5; c 362 154; w 8; c 470 154; w 15; c 595 145; w 15; s cont'])
d('light.direct', one(), DESEL, light(85))
d('light.radial', one(), DESEL, light(96))
d('light.spot', one(), DESEL, light(107))
d('everything', one(), DESEL, OVAL, 'd 472 104 512 124; w 5', PATH, click(232,114), click(252,74), click(292,114), 'k Return; w 4',
  POLY, click(232,154), click(262,134), click(292,154), 'k Return; w 4', BOXT, 'd 432 134 492 154; w 5', PTR, 'c 85 193; w 4', DESEL, light(96))
d('subdivided', one(), 'kd Command / Open Apple; w .5; c 372 104; w 1.5; ku Command / Open Apple; w .5; s sel', m(262,106,8), DESEL)

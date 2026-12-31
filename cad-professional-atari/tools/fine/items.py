from lib import *
def base(): line(60,40,140,40)
CX=(160,193,226,259,291); CY=(58,94,130,165,201,237,274,309)
def pattern(c,r): do(f'c:364,391,3 w:1.5 c:{CX[c]},{CY[r]} w:.5 c:170,345 w:1.2')
def DOTS5():
    base(); do('c:585,391,3 w:2.5 c:455,310 w:.5 k:Escape t:5 w:.5 c:88,339 w:1.5 s:x-dots')
    return 'c:364,9 w:1 c:496,9 w:1 c:585,391,3 w:2.5 c:455,310 w:.5 k:Escape t:1 w:.5 c:88,339 w:1.5'
def ARROWS():
    base(); do('c:453,391 w:1.2 c:475,391 w:1.2')
    return 'c:364,9 w:1 c:496,9 w:1 c:453,391 w:1.2 c:475,391 w:1.2'
def under(): line(40,80,140,80)
def OVWHITE(): under(); rect(60,60,120,100)
def OVNOFILL():
    under(); rect(60,60,120,100); do('c:386,391 w:1.5'); return 'c:364,9 w:1 c:496,9 w:1 c:386,391 w:1.5'
def OVTRANSP():
    under(); rect(60,60,120,100); do('c:342,391 w:1.5'); return 'c:364,9 w:1 c:496,9 w:1 c:342,391 w:1.5'
def OVNOLINE():
    under(); rect(60,60,120,100); do('c:431,391 w:1.5'); return 'c:364,9 w:1 c:496,9 w:1 c:431,391 w:1.5'
def ARCX0(): dialog('circle',60,60,40,330,30)
def ARC3B(): dialog('arc3',20,50,80,50,20,50)
def NGON3(): dialog('ngon',3,60,60,40,0)
def NGON12(): dialog('ngon',12,60,60,40,15)
def NEG(): line(-30,-20,60,40)
def BIG(): line(60,40,1000,700)
def FRAC(): line(60.125,40.875,140.625,41.375)
def POLYCL():
    do('c:123,9 w:1.2 c:100,100 w:.6 c:300,100 w:.6 c:300,260 w:.6 c:100,100,3 w:1.5')
def MOVED():
    rect(60,60,120,100); do('c:628,9 w:1.2 c:240,160 w:1.5 g:240,160,340,200 w:2')
def RESIZED():
    rect(60,60,120,100); do('c:628,9 w:1.2 c:240,160 w:1.5 s:x-handles g:320,267,400,300 w:2')
def MIRRORED():
    dialog('line',60,60,100,100); do('c:628,9 w:1.2 c:213,213 w:1.5 g:267,267,80,267 w:2')
def COPIED():
    rect(60,60,120,100); do('c:342,9 w:2 c:628,9 w:1.2 c:240,160 w:1.5 g:240,160,400,240 w:2')
def DELETED():
    line(60,40,140,40); line(60,60,140,60); do('c:628,9 w:1.2 c:250,160 w:1.5 c:496,9 w:2')
def FRONT():
    rect(60,60,120,100); pattern(0,1); rect(90,80,150,120); pattern(4,3)
def BACK():
    rect(60,60,120,100); pattern(0,1); rect(90,80,150,120); pattern(4,3); do('c:562,9 w:2')
def ELLIPSE():
    dialog('circle',80,80,40,0,360); do('c:628,9 w:1.2 c:267,213 w:1.5 s:x-ell g:267,267,267,300 w:2')
def RESIZED():
    rect(60,60,120,100); pick(240,160); rdrag(320,267,400,333)
def ELLIPSE():
    dialog('circle',80,80,40,0,360); pick(267,213); rdrag(213,267,213,347)
def MIRRORED():
    line(60,60,100,100); pick(213,213); rdrag(267,267,53,267)
def DIVIDE():
    line(60,80,140,80); sel(); do('c:11,154,3 w:3 c:162,328 w:4')
def TANGENT():
    dialog('circle',80,80,40,0,360); dialog('circle',180,80,60,0,360); sel(); do('c:11,45 w:4')
def twolines(): line(60,40,140,40); line(60,60,140,60)
def UNGRP():
    twolines(); sel(); do('c:584,9 w:2.5 c:606,9 w:2.5')
def NEST():
    twolines(); sel(); do('c:584,9 w:2.5'); dialog('circle',100,100,40,0,360); sel(); do('c:584,9 w:2.5')
def COPIED():
    rect(60,60,120,100); do('c:342,9 w:3')
def MIRRORED():
    do('c:123,9 w:1.2 c:160,160 w:.6 c:320,213 w:.6 c:160,267 w:.6 c:160,160,3 w:1.5'); pick(240,187); do('s:x-mir'); rdrag(320,213,80,213)
def typed(*ls,x=160,y=160):
    do(f'c:629,99 w:1.5 c:{x},{y} w:1.2')
    for i,s in enumerate(ls):
        if i: do('k:Return w:.8')
        drive.typ(s); do('w:1')
    do('k:Return w:1.2 c:629,99 w:2')
def TLINES(): typed('FIRST LINE','second line','3rd')
def TSYM(): typed('0123456789 !"#$%&()*+,-./:;=?@')
def TUML():
    do('c:629,99 w:1.5 c:160,160 w:1.2')
    for code in ('132','148','129','142','153','154','158'):
        drive.raw('Alt_L',1); time.sleep(.15)
        for c in code: drive.key('KP_'+{'0':'Insert','1':'End','2':'Down','3':'Next','4':'Left','5':'Begin','6':'Right','7':'Home','8':'Up','9':'Prior'}[c]); time.sleep(.1)
        drive.raw('Alt_L',0); time.sleep(.4)
    do('w:1 k:Return w:1.2 c:629,99 w:2')
def styled(y):
    typed('ABC'); pick(165,155); do(f'c:629,{y} w:3.5')
    return 'c:364,9 w:1 c:496,9 w:1 c:629,244 w:1.5'
def TKURS(): return styled(281)
def TOUT(): return styled(299)
def TUNDER(): return styled(317)
def MANY():
    do('c:78,9 w:1.5')
    for r in range(15):
        for c in range(20):
            drive.move(80+24*c,40+22*r,.12); drive.press(1,.07); time.sleep(.12)
    do('w:3')
def ALL():
    rect(40,40,120,90); dialog('circle',150,65,40,0,360); dialog('ngon',5,200,65,40,90); line(40,110,230,110)
    do('c:519,391 w:1.5'); line(40,120,230,120); do('c:497,391 w:1.5'); dialog('circle',80,65,30,0,180); typed('PLATE 1',x=267,y=360)
def sheet(paper,orient,unit,scale=None):
    do(f'c:33,391 w:4 c:{paper},119 w:1.2 c:{orient},185 w:1.2 c:{orient},185 w:1 c:{unit[0]},{unit[1]} w:1.2')
    if scale: do('c:442,293 w:.8 k:Escape'); drive.typ(scale); do('w:.8')
    do('s:sd c:167,335 w:6')
MM=(362,215); MTR=(449,215); INCH=(406,241)
def DEF(): sheet(398,448,MM,'1.0')
def SHA0(): sheet(177,448,MM); line(60,40,140,40); return 'c:364,9 w:1 c:496,9 w:1'
def SHA5(): sheet(449,448,MM); line(60,40,140,40)
def UNITIN(): sheet(398,448,INCH); line(2,1,5,1)
def UNITM(): sheet(398,448,MTR); line(0.06,0.04,0.14,0.04)
def SCALE10(): sheet(398,448,MM,'10'); line(600,400,1400,400)
def SCALE5(): sheet(398,448,MM,'5'); line(300,200,700,200)
def SCALE25(): sheet(398,448,MM,'25'); line(1500,1000,3500,1000)
def NEG():
    tool('line',3); do('w:1.5')
    for i,(sign,v) in enumerate(((1,30),(1,20),(0,60),(0,40))):
        if i: do('k:Down')
        do('k:Escape')
        if sign: drive.key('KP_Subtract')
        drive.typ(str(v))
    do('w:1 s:x-neg k:Return w:2')

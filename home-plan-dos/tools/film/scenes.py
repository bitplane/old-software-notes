# The scenes. x,y are screen dots, one dot = one inch.
@sc
def n1():      # the size
    cam(-107,0,853,0); u(3.2); cam(60,150,533,1.2); u(9.2); key('Return',1.2); g.sync(); now()
@sc
def n2():      # the buttons
    cam(0,120,640,1); u(2.2); mv(3,455,1.3); g.rel(-20,60); s(1.2); now(); u(5.5); g.rel(60,-120); s(.5); g.sync(); now(); mv(300,260)
@sc
def h1():      # heavy line
    mv(432,171); u(1.6); cam(300,300,320,.8); u(4.2); key('space'); u(9)
@sc
def h2():
    cam(0,120,640,.8); u(3.0); click(); mv(12,171,1.8); cam(0,300,320,.8); w(1.2); click()
@sc
def h3():
    cam(0,120,640,.8); click(); mv(12,363,1.3); click(); u(3); click(); mv(432,363,1.6); click()
@sc
def h4():
    cam(0,0,640,1); menu('Arc'); at(432,363); at(432,171); mv(480,267,1.5); w(.4); click()
@sc
def c1():
    key('space'); key('space'); menu('Rectangle'); w(.6); at(60,201)
@sc
def c2():
    mv(384,333,1.5); w(1.0); u(4.6); key('equal',1.0); u(7.6); click(settle=1.0); sync()
@sc
def c3():
    menu('Walls'); w(.8); click(settle=1.0); sync(); at(144,201); w(.3); mv(144,333); w(.3); click(settle=.8); u(6.2); key('Escape',1.0)
@sc
def d1():
    menu('Doors'); w(.4); at(144,304); w(.4); mv(144,274); click(); u(6.0); cam(0,130,480,1); key('Left',1.0); noline()
@sc
def d2():
    cam(0,0,640,.8); menu('Doors'); at(383,304); w(.3); mv(383,268); click(); w(.6); key('Left',1.0); noline()
@sc
def w1():
    cam(160,130,480,1); key('space'); mv(302,203); u(2.6); click(); mv(338,203); click()
@sc
def w2():
    cam(0,0,640,1); key('equal',.9); sync(); mv(220,331); click(settle=.8); w(.3); key('space'); key('space')
@sc
def f1():
    fig('tub',98,221,show=True)
@sc
def f3():
    fig('commode',84,311,1); fig('bsink',75,262,1)
@sc
def f4():
    fig('full',190,232,1)
@sc
def f5():
    fig('dining',320,241)
@sc
def f6():
    fig('woodstove',257,220)
@sc
def f7():
    cam(20,150,427,1); u(8); cam(0,110,640,.8); menu('Undo')
@sc
def f8():
    fig('woodstove',325,306)
@sc
def f9():
    fig('fridge',200,310); fig('ksink',238,316,2); fig('cook',276,316,2)
@sc
def r1():
    cam(0,0,640,.8); menu('Rectangle'); u(2.2); at(388,171); mv(432,363); u(5.4); key('f',1.2); w(.4); mv(470,400); cam(250,150,390,1.2)
@sc
def m1():
    cam(0,110,640,1); menu('Dimensions'); at(12,412); mv(480,412,1.4); click(settle=.9)
@sc
def m2():
    menu('Dimensions'); at(60,388); mv(384,388); click(settle=.9)
@sc
def m3():
    menu('Dimensions'); at(280,333); mv(280,363); click(settle=.9); cam(130,260,320,1.2); w(1.6); cam(0,110,640,1); menu('Dimensions'); mv(280,187); mv(280,171,chk=False); click(); mv(280,201); click(settle=.9); mv(330,150); cam(120,140,427,1)
@sc
def a1():
    cam(0,110,640,1); u(.6); menu('Utility'); w(.3); menu(274); u(3.6); at(60,201); mv(384,333,1.5); click(settle=1.2); cam(0,120,480,1); u(12.3); key('Escape',1.0)
@sc
def t1():
    cam(0,120,640,1); menu(354,.8); w(.2); menu('Text',.8); at(150,440); cam(100,330,267,1); typ('SCOW HOUSE'); key('Return',1.0)
@sc
def s1():
    cam(0,120,640,1); menu('File'); w(.2); menu(234); s(1.2); now(); typ('SCOW'); w(.6); key('Return',1.8); sync()
@sc
def s2():
    u(3.0); menu(274); s(.8); now(); mv(320,291); w(.5); click(settle=1.5); w(.8); cam(0,110,640,.1); key('Return',1.6); sync()
@sc
def s3():
    mv(3,455,1.0); g.rel(-20,60); s(1.2); now(); g.rel(60,-120); s(.5); g.sync(); now(); menu('File',.8); menu(214,.8); s(1.2); now(); typ('SCOW'); w(.8); key('Return',2.0); sync()
@sc
def v1():
    menu('Alter' if g.pos()[1]>0 and False else 394,.8); w(.2); menu(314,.8); s(1.0); now(); u(5.6); key('Home',1.0); w(.5)
    for i in range(25):
        key('KP_Add',.3); w(.37)
@sc
def e1():
    cam(0,160,520,1.5); key('End',1.0); key('Escape',1.0); g.key('Alt_L+h'); s(.8); g.sync(); mv(600,440); now(); u(4.0); key('F5',.8)

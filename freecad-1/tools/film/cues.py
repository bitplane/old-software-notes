# the cues of every line; read by plan.py. S(...) is a still. Times are seconds in the recording
def S(ph,src,t,v,how=0): return (ph,src,t,t,v,how)
def M(ph,a,b,v,how,src='main'): return (ph,src,a,b,v,how)
def f(s): return ('for',s)
TL=V(900,2,2); D=V(800,600,60); GAR=V(960,440,20); LOWD=V(900,520,20); DLG=Z(1000,300,700); MK=Z(1070,475,680)
SHUT=41.6; FLIP=float('%.2f'%(ev('flipped','flip')[0][0]+1)); R3=(861.8-863.35)%5.967; OPEN=5.95; ANI=Z(1170,640,500); GAR2=V(950,452,24)
C=dict(
a1=[S('The car','near',SHUT,F),S('A door in','near',SHUT,GAR),S('Will it','near',SHUT,F)],
a2=[S('This is','near',SHUT,V(520,2,2)),S("That's another",'near',SHUT,F)],
a3=[S('It draws','near',SHUT,GAR)],
b1=[M('A part',37.8,44.2,F,3),M('Drag out',44.4,46.5,D,1.5),M('Press the',46.5,48.65,D,2),M('and type',48.75,49.3,DLG,1)],
b2=[M("It's all",49.3,51.7,DLG,1.2),M('The door is',51.7,53.65,DLG,1.2),S("That's seven",'main',54.4,D)],
b3=[M('Extrusion',55.0,56.85,TL,2),M('Two point',58.45,59.55,Z(290,145,520),1),S('Seven by','main',60.4,D)],
c1=[M('A hinge',60.4,61.9,D,1),M('Click the',62.6,64.9,TL,2),M('and type',76.0,81.2,MK,2.5),S('The first one','main',97.75,Z(985,430,480)),S('The other two','main',97.75,D)],
c2=[M('The door hangs',116.3,120.8,D,2.5),(None,'main',122.8,125.4,F,3),M("I'm only",126.0,132.2,F,3)],
c3=[M('From hole',158.4,163.3,Z(915,475,680),3),S('the lower','main',164.1,D),S('and the upper','main',230.6,D)],
c4=[S('I put them','main',230.6,GAR),S('Where two','main',230.6,Z(1000,215,420))],
c5=[M('The last',238.1,241.0,TL,2),M('so they',246.7,251.6,MK,3),S("That's where",'main',273.6,D)],
d1=[M('Revolute',274.4,276.65,TL,2),M('Press on',277.7,280.2,D,1.3),S('Do that','main',288.35,D),S(None,'main',295.7,D),S(None,'main',303.1,D)],
d2=[M('One hinge',304.0,306.2,TL,2),M('It turns',309.4,311.55,Z(850,215,640),1.7),S('and that','main',312.3,D)],
e1=[M('Then come',330.9,333.2,F,1.2),S('A side','main',346.5,F),S('a board','main',380.7,F),S('and the ground','main',415.4,F)],
e2=[M('The car is',433.9,435.7,F,f(1.2)),S(None,'main',484.2,F),S(None,'main',518.7,F),S("How it's",'main',553.1,F),S('and where','main',553.1,GAR)],
e3=[M('A loose',556.5,558.8,V(900,2,12),2.5),M('so every',563.0,565.0,V(900,2,12),2),S('Here','main',614.6,F)],
e4=[M('Simulation, Dynamic',621.0,624.4,TL,2.5),(None,'main',628.0,632.0,V(900,2,2),2.5),S('It pulls','main',639.9,LOWD),S('But the garage','main',620.95,F,f(1.0)),S(None,'main',640.2,F)],
e5=[M('So gravity',648.5,649.9,TL,1.8),(None,'main',650.4,652.0,Z(380,180,640),1.8),S('The motion','main',652.75,F)],
f1=[M('Run it',652.9,655.5,TL,2.5),M('from the',656.3,657.05,Z(430,140,480),.5),M('Three and',658.2,663.5,TL,2.5),S('with thirty','main',663.5,Z(400,230,480))],
f2=[M('Open',684.4,687.0,TL,f(1.4)),(None,'main',688.2,690.4,F,f(1.2)),(None,'main',691.2,692.35,Z(1170,640,500),f(1.0)),(None,'R1',0,24.7,F,'true')],
f3=[('It goes','R1',None,24.7,F,'true'),('Nothing stops','R1',None,24.7,GAR2,'true')],
f4=[M('Stop it',701.4,702.5,Z(1170,640,500),1.3),M('and type',41.2,43.2,ANI,1.5,'num'),S('At fifty','num',45,F),S('the lower edge','num',45,Z(800,340,480))],
f5=[M('And it',706.6,707.9,F,1.3),S(None,'main',708.6,GAR)],
g1=[('The lower arm','R1',0,24.7,GAR2,'true'),S('So the arm','main',712.75,GAR)],
g2=[S('Once a','main',712.75,GAR),M('But I can',713.6,717.9,GAR,2),M('eighteen',718.2,723.3,Z(1060,290,680),2.5),S("That's a new",'main',724.25,GAR)],
g3=[M('The bolt',727.0,729.1,GAR,1.6),(None,'main',730.8,734.6,Z(1090,220,680),2.8),S('so the door','main',735.6,GAR)],
g4=[M('This time',735.8,738.3,TL,2.5),(None,'main',742.6,746.4,TL,2.5),S('Start with','main',739.75,Z(430,140,480)),S('I tried','main',735.6,GAR),S('and it hung','flip',FLIP,GAR)],
h1=[M('Now watch',775.3,777.8,TL,f(1.3)),(None,'main',782.2,783.2,Z(1170,640,500),f(.9)),('*','R2',0,5.95,F,f(5.95)),S(None,'R2',OPEN,F)],
h2=[S('It ends','R2',OPEN,F),S('with six','R2',OPEN,GAR),S('The lower arm','R2',OPEN,Z(985,230,560))],
i1=[S('It looked','main',806.3,F),M('Plot draws',807.0,809.1,V(900,2,2),2.5),(None,'main',815.5,818.8,Z(620,370,890),2.5),M('This is how',820.0,822.2,F,1.2),S("It's farthest",'main',822.45,V(600,2,470))],
i2=[M("That's picture",85.7,87.6,ANI,1.2,'num'),M('Press the',832.0,836.8,GAR,2.5),S('and ask','main',837.7,Z(985,240,680)),S('Minus one','main',837.7,Z(850,240,460))],
i3=[S('So the door','main',842.65,F),S('and the car','main',842.65,GAR),S('That leaves','main',842.65,Z(800,320,420))],
j1=[M('View,',853.8,857.5,F,1.3),M('The left one',857.5,861.8,F,1),(None,'R3',R3,54,F,'true')],
j2=[('As the door','RN',0,17/30,Z(690,330,640),f(1.7)),S('its top','RN',17/30,Z(690,330,640)),('but it clears','RN',17/30,1.6,Z(690,330,640),f(1.2)),S(None,'RN',1.6,Z(690,330,640))],
j3=[('What the','R3',0,54,F,'true')],
j4=[('But I know','R3',None,54,F,'true'),S('The lower arm','R2',OPEN,V(700,680,70)),('And nobody','R3',None,54,F,'true')],
)
C['h1'][2]=(None,)+C['h1'][2][1:]

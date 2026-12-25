# the cues of every line; read by plan2.py. e(NAME,d) is a moment in part 1, o in part 2 (color), s in part 3
e=lambda n,d=0:E(1,n,d); o=lambda n,d=0:E(2,n,d); s=lambda n,d=0:E(3,n,d)
T0,MI,BO=V(3,0,0),V(3,0,20),V(3,0,40); MENU=V(5,0,0); GEN=V(5,200,0); NAME=V(5,130,80); JOIN=V(5,140,90); PAGE=V(5,250,125); CL=V(6,163,20)
C=dict(
a1=[S('The wooden',o('cwhole',.5),BO)],
a2=[S('To find',E(4,'empty',.5),T0)],
b1=[S('It makes',E(4,'empty',.5),T0),Q('Extrude',e('extrude'),e('spin',-.3),GEN,1.5),Q('Spin',e('spin'),e('spin',2.9),GEN,1.5)],
b2=[Q("There's no",e('spin',2.9),e('b2'),T0,1.5),Q('So turn',e('b2'),e('grid'),MENU,1.6),Q('and turn',e('grid'),e('b3',-.5),MENU,1.6),S('and go',e('b3',-.1),MI),S('One dot',e('b3',-.1),V(6,240,130))],
b3=[Q('The slider',e('b3'),e('b4',-.2),BO,1.5),S('Sixteen',e('b4',-.2),V(5,0,20)),S('The more',e('b4',-.2),BO)],
b4=[S('The heavy',e('b4',-.1),MI),Q('Draw the',e('b4',-.1),e('outline'),MI),S('The left',e('outline',.3),MI)],
b5=[S('Now read',e('outline',.3),MI),S('The head',e('outline',.3),PAGE,[(309,179,437,179)]),S('the neck',e('outline',.3),PAGE,[(309,267,373,267)]),S('and the foot',e('outline',.3),PAGE,[(309,323,389,323)]),S('So the head',e('outline',.3),PAGE,[(373,179,437,179)])],
b6=[Q('Do Spin',e('b6'),e('name',-.5),MENU,2),Q('The shades',e('name',-.3),e('typed'),NAME,2),S('Take four',e('typed',.1),NAME),Q('That matters',e('typed',.1),e('knob',-.2),T0,2)],
c1=[S('The drill',e('drill',.5),V(4,80,100)),Q('It goes',e('c1 draw'),e('c1 drawn'),MI),S('Let it',e('drillin',.5),MI),S('because a',e('drillin',.5),V(6,163,140))],
c2=[S('The lid',e('c2 draw',.2),MI),S('and the page',e('c2 draw',.2),MI,[(5,209,613,209)]),Q('So draw',e('c2 draw',.2),e('c2 drawn'),MI),Q("It's metal",e('c2 drawn',1.6),e('c2 drawn',3.9),NAME,2)],
c3=[Q('The screw',e('c3 draw'),e('c3 drawn'),MI),S('and two',e('c3 drawn',-.2),V(5,130,180),[(350,330,350,346)]),S('With the',e('c3 drawn',-.2),V(5,130,180),[(297,290,321,290)])],
c4=[S('The saw',s('saw',.5),MI,sub=[('that covers',MI,[],s('sawin',.5))]),Q('Extrude',e('c4'),e('c4 draw'),T0,2),Q('Start it',e('c4 draw'),e('c4 drawn'),MI),S('Right on',e('c4 drawn',-.2),V(6,220,130))],
c5=[Q('Select the',e('c5'),e('c5 scale'),T0,3),Q('Scale takes',e('c5 scale',1.2),e('c5 200',-.2),V(4,84,80),3),S(None,e('c5 200',-.2),V(4,84,80),least=.9),S('and now',s('sawwire',.5),MI)],
c6=[Q('Save it',e('c6'),e('c6 pressed',-.1),MENU,1.5),S('A cut',e('c6 pressed',-.1),T0)],
d1=[Q('Join does',e('d1'),e('d1 box',-.1),T0,2),Q('Click the',e('d1 box'),e('d1 go'),JOIN,2),Q('I took',e('d1 go'),e('d1 go',5),T0,2.5),S('At the',e('d1 done',.5),T0)],
d3=[Q('Only what',e('d3'),e('d3 picked'),T0,3),S('From the',e('whole',.5),BO)],
d4=[S('So bring',s('sawholed',.5),MI),Q('The knob',e('d4 box'),e('d4 go'),JOIN,2),Q(None,e('d4 go'),e('d4 go',5),T0,3),S(None,e('d4 done',.5),T0,least=1.2)],
d5=[Q('Home puts',e('d5'),e('homed',-.1),T0,3),Q('Keep the',e('homed'),e('d5 super',-.2),T0,6),S('From higher',e('d5 super',-.1),MENU),Q('Super View',e('d5 super'),e('d5 super',2),MENU,2),S('and there',e('bw',.5),MI)],
f1=[S('I drew',e('bw',.5),MI),S('On the color',E(5,'grid',.5),MI),S('The knob would',E(5,'grid',.5),MI)],
f2=[Q('The colors',o('f2'),o('yellow',-1.4),T0,2),Q('Yellow',o('yellow',-1.4),o('yellow'),V(4,85,70),1.5),Q('white for',o('yellow'),o('white'),V(4,85,70),1.5),S("That's the",o('cwhole',.5),BO)],
f3=[S('And that',o('color',.5),MI,least=1),S('A cut',o('color',.5),MI),S('The saw was',o('color',.5),V(4,80,30)),S('The drill was',o('color',.5),V(6,163,40)),S(None,o('color',.5),MI,least=1.6)],
g1=[S('Now go',o('close',.5),MI),S('The hole',o('close',.5),CL,[(314,98,336,98)]),S("and there's",o('close',.5),CL,[(266,185,314,185),(334,185,382,185)]),S('Over the',o('close',.5),CL,[(323,31,323,90)])],
g2=[S('The screw',o('close',.5),CL,[(346,161,346,107)])],
g3=[S('And that',o('close',.5),CL),S('A real',o('close',.5),CL)],
g4=[S('So there',o('close',.5),MI)])

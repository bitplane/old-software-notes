# The film: narration and what the hand does meanwhile. Screen 1280x720.
# ops: c click, d double-click, m move, md/mu button, sc shift-click, k keys, t type, w wait,
#      z crop (x y width, 16:9), F full screen, slow (factor) / norm
F=('F',)
def z(x,y,w): return ('z',x,y,w)
def c(x,y): return ('c',x,y)
def d(x,y,t): return [('d',x,y),('t',t)]
def K(*a): return ('k',)+a
def W(s): return ('w',s)
CT=K('ctrl+t')
PLAN=z(150,190,880); DLG=z(30,40,820); BIG=z(0,0,1040)
def slab(mx,my,thick,level,*pts,chain=False):
    a=[CT,W(1),DLG]+([c(274,151),W(.4)] if chain else [])+[c(254,118),W(.4),c(mx,my),W(.3)]+d(376,174,thick)+d(376,212,level)+[W(.3),c(392,359),W(1),PLAN]
    for p in pts: a.append(c(*p))
    return a
def win(xs,y,oy):
    a=[]
    for x in xs: a+=[c(x,y),c(x,oy)]
    return a
BEATS=[
('ground',"Start with the ground. The menus are Polish, but a floor is a floor. This is the slab tool.",
 [F,c(18,188),W(.3),('md',385,107),W(.8),('mu',),c(425,87)]),
('grass',"Control T opens its settings. Grass for the banks, three meters deep, and the top at road level.",
 slab(517,392,'3','0',(243,576),(400,179),chain=True)),
('east',"Click one corner and then the far one, and there's the west bank. The east one is the same again.",
 [PLAN]+slab(517,392,'3','0',(778,576),(936,179))),
('creek',"The creek goes in between. Water, two point six meters down.",
 slab(517,472,'0,4','-2,6',(400,576),(778,179))),
('stone',"Each end needs something to sit on. Sandstone, just under the deck.",
 slab(517,152,'2,6','-0,4',(400,463),(431,292))+slab(517,152,'2,6','-0,4',(747,463),(778,292))),
('road',"A strip of dirt road on each bank, so the wagon has somewhere to come from.",
 slab(259,432,'0,06','0,04',(243,444),(400,311))+slab(259,432,'0,06','0,04',(778,444),(936,311))),
('deck',"Then the deck. Pine boards, twelve meters long and four point six wide.",
 slab(517,212,'0,4','0,01',(400,450),(778,305))),
('walltool',"Now the wall tool. Link the three faces, and paint them all red.",
 [c(18,131),CT,W(1),DLG,c(262,146),W(.5),c(239,113),W(1.2),c(258,512),W(.5)]),
('wallset',"Four point four meters high and two tenths thick. The roof will cut off any extra.",
 d(370,115,'4,4')+d(370,201,'0')+d(570,216,'0,2')+[W(1),c(537,327),W(1),PLAN]),
('sides',"Two long walls, one down each side of the deck. I draw each one so its thickness falls inside.",
 [('md',379,103),W(.8),('mu',),c(398,62),PLAN,c(400,450),c(778,450),W(.8),c(778,305),c(400,305),W(1)]),
('winset',"Windows, so a driver isn't going in blind. One point two wide, one point one high, the bottom edge at one point three.",
 [c(18,150),CT,W(1),DLG]+d(364,163,'1,2')+d(528,163,'1,1')+d(528,233,'1,3')+[W(1.2),c(535,404),W(.8),PLAN]),
('win1',"The first click puts a window in the wall. The second says which side is outside.",
 [z(330,250,520)]+win([463],450,468)+[W(.8)]+win([547],450,468)),
('win2',"Four windows on each side, evenly spaced. That beats cutting holes with a saw.",
 win([631,715],450,468)+win([463,547],305,287)),
('win3',"Same on the upstream side.",
 win([631,715],305,287)+[W(.5)]),
('hdrset',"Over each entrance goes a header. Its bottom is three point six meters up. That's the number the wagon cares about.",
 [PLAN,c(18,131),CT,W(1),DLG]+d(370,115,'2,6')+d(370,201,'3,6')+[W(1.5),c(537,327),W(.8),PLAN]),
('hdr',"One wall across each end, hanging in the air, and that suits me.",
 [('md',379,103),W(.6),('mu',),c(398,62),c(400,305),c(400,450),W(.5),c(778,450),c(778,305),W(.8)]),
('roofset',"The roof plane tool makes one slope at a time. Slate, sixty five percent pitch, starting four point two up.",
 [c(18,207),CT,W(1),DLG,c(268,146),c(247,113),W(1),c(517,552)]+d(358,115,'65')+d(358,152,'0,15')+d(358,277,'4,2')+[W(1),c(525,354),W(.8),PLAN]),
('roof1',"Draw the eave line, click the side that goes up, then walk around the edge of the slope.",
 [c(400,450),c(778,450),W(.4),c(590,400),W(.6),c(387,463),c(791,463),c(791,378),c(387,378),c(387,463),W(.8)]),
('roof2',"The other slope is the same thing, facing the other way.",
 [c(778,305),c(400,305),W(.3),c(590,350),W(.3),c(387,292),c(791,292),c(791,378),c(387,378),c(387,292),W(.8)]),
('trim',"Now select everything. Under Edit, walls and columns, there's a command that cuts walls off at the roof.",
 [c(18,108),K('ctrl+a'),W(1),F,c(53,11),W(.8),c(126,171),W(1.2),('m',350,171),W(.6),c(436,186),W(1.5),c(880,560),K('Delete'),W(.5)]),
('model',"Control three builds the model. Those headers are cut to gables, and I didn't do a sum.",
 [K('ctrl+3'),W(5),c(642,100),W(3),K('ctrl+semicolon'),W(3),('m',700,250),W(1),z(130,40,1040)]),
('bed',"Back to the plan for the wagon. A walnut bed, its top one point one meters off the road.",
 [F,K('ctrl+2'),W(2),c(18,188),PLAN]+slab(259,312,'0,2','1,1',(318,419),(432,337))),
('hay',"Then the load. Hay up to three point three meters.",
 slab(517,112,'2,2','3,3',(321,417),(428,338))),
('wheels',"Four blocks for wheels. It isn't pretty, but it only has to be the right size.",
 slab(259,332,'0,9','0,9',(328,419),(353,411),(394,419),(419,411),(328,345),(353,337),(394,345),(419,337))),
('trees',"There's a tree in the little parts library. A few of those, mostly behind, where they won't be in the way.",
 [F,c(18,168),CT,W(1),c(252,93),W(1),c(314,127),W(.6),c(530,400),W(.6),z(120,110,960),c(290,214),c(368,198),c(825,198),c(904,245),c(905,545),W(.6)]),
('view',"Now the test. The view settings have a side view. Turn it to look straight down the road.",
 [F,c(18,108),K('ctrl+3'),W(3),K('ctrl+1'),W(1.5),DLG,('md',492,147),W(.8),('m',540,196),W(.8),('mu',),W(.5),('d',503,233),W(.4),K('Home','shift+End'),('t','180'),W(1),c(501,336),W(3),F,K('ctrl+semicolon'),W(3)]),
('clear',"There it is. Three point three of hay under a three point six header. That's about a foot to spare.",
 [z(230,90,820),('m',673,292),W(2),('m',673,274),W(2)]),
('clear2',"And better than two feet of room on each side. The team can walk straight through.",
 [('m',552,380),W(1.5),('m',598,380),W(1.5),('m',797,380),W(.8),('m',748,380)]),
('camset',"A flat view is one thing. The camera tool lets me walk it. Camera and aim, both at two point two meters.",
 [F,K('ctrl+2'),W(2),c(46,367),CT,W(1),z(180,70,780)]+[('d',500,288),K('Home','shift+End'),('t','2,2'),W(.3),('d',608,288),K('Home','shift+End'),('t','2,2'),W(.5),c(593,452),W(.8)]),
('path',"In the settings for the route, I ask for sixty frames along the way.",
 [c(473,422),W(1.5),z(40,60,780)]+[('d',289,369),K('Home','shift+End'),('t','60'),W(1),c(501,393),W(1)]),
('cams',"Then one camera outside and one inside. Each takes a click to stand it and a click to aim it.",
 [z(180,70,780),c(593,452),W(.5),c(640,120),W(.8),PLAN,c(935,378),c(778,378),W(.6),c(621,378),c(495,378),W(.8)]),
('anim',"Under Image there's Animation. Then Show.",
 [F,c(142,11),W(.8),c(176,222),W(1.5),DLG,('m',185,184),W(1),c(507,289)]),
('walk',"Coming in from the east bank, windows on both sides, and the hay waiting at the far end.",
 [F,('m',1150,600),W(4)]),
('walk2',"A loaded wagon about fills that doorway. I'd not want it any lower.",
 [z(80,60,1100),W(3)]),
('corner',"Last thing, a proper picture. Back to the view settings, and a corner view.",
 [F,K('ctrl+1'),W(1.5),DLG,c(440,101),W(1.5),('md',492,147),W(.8),('m',787,149),W(.8),('mu',),W(.4),('d',503,233),K('Home','shift+End'),('t','270'),W(.8),c(501,336),W(3),F,K('ctrl+semicolon'),W(3)]),
('size',"Photo rendering has its own settings. I make the picture as big as the window.",
 [c(142,11),W(.5),c(216,185),W(1),('m',390,185),W(.4),c(425,204),W(2),DLG,c(323,340),W(.4),('d',330,288),K('Home','shift+End'),('t','1200'),W(.3),('d',401,288),K('Home','shift+End'),('t','560'),W(1),c(467,97),W(1)]),
('render',"Then ask for the rendering. That was a lot of arithmetic in nineteen ninety six.",
 [F,c(142,11),W(.8),c(211,200),W(1),c(425,200),W(2),('m',900,620),W(7)]),
('done',"There's the bridge. Red sides, slate roof, stone under both ends, and the wagon clears.",
 [W(1)]),
]
PRELUDE=[
"This is ArchiCAD five point oh, from Graphisoft, for Windows, made in nineteen ninety six.",
"The spring flood carried off our old covered bridge. Before anybody cuts a timber for the new one, I want to see a loaded hay wagon fit through it.",
"This is the Polish demonstration copy. It won't save and it won't print. So here is how it gets built.",
]
CODA="I can't save it, so I'm going to sit and look at it a while."
# second lines for the longer jobs, said halfway through the work
EXTRA={'stone':"One under the west end, and one under the east.",
 'road':"It's only a thin little slab, sitting just proud of the grass.",
 'view':"Then fit it to the window.",
 'corner':"A corner view shows two sides at once."}

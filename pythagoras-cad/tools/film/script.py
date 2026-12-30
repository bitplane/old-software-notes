"""The film's beats: (name, narration, actions). Screen positions are for a maximised window at 1280x720."""
FULL=(0,0,1280); FILES=(0,0,860); PREF=(281,166,720); ED=(60,95,760); EDTOP=(60,95,520); IMP=(60,70,700); FILE=(0,10,640)
PLAN=(330,165,740); PLANL=(0,135,1020); DTM=(380,220,520); CONT=(370,230,560); CALC=(0,0,940); PANEL=(0,60,900)
PROF=(70,120,1150); PROFR=(500,185,770); AREA=(390,230,500); MENU=(0,0,940); TXT=(200,110,890)

PRELUDE=[
 "This is the bank behind the house. A map would call it twenty four hundred square feet. The ground is twenty nine hundred and fourteen.",
 "This is Pythagoras, ten point two one, a surveying program for Windows, from two thousand and four. It was made by Ay, Dee, Double You Software, of Vosselaar, Belgium.",
]
CODA="There it is. Netting lies on the ground, not on the map. Six rolls."

def z(r): return ('z',)+r
def c(x,y): return ('c',x,y)
def m(x,y): return ('m',x,y)
def k(*a): return ('k',)+a
def t(s): return ('t',s)
def w(s): return ('w',s)

BEATS=[
('why',"The bank washes out every hard rain, and I aim to lay netting on it. It comes in rolls of five hundred square feet. How many rolls do I have to buy?",
  [z(FULL),m(640,400),w(1.5),m(300,200),w(1),m(420,520),w(1),m(640,300)]),
('demo',"This is the Spanish demo. It can not save, export, or print. There they are, grayed out. So whatever I learn goes on a scrap of paper.",
  [z(FILES),c(27,33),w(.8),m(70,121),w(1.2),m(70,214),w(1.2),m(70,410),w(1.4),m(330,300),k('Escape','Escape')]),
('units',"First I tell it I work in feet. That's under defaults, in the general preferences.",
  [z(MENU),c(271,33),w(.8),c(380,388),w(.8)]),
('feet',"Distance, feet. Everything else can stay as it was.",
  [z(PREF),c(494,276),w(1),m(600,300),w(.6),c(724,520)]),
('open',"I ran a tape and a level over that bank, five spots across and five rows up. I typed them in a list, and the program has an editor that will show it.",
  [z(FILES),c(27,33),w(.6),c(80,227),w(.9),m(360,227),c(360,242),w(1.2),z(FILE),t('bank.txt'),w(.5),k('Return'),w(.8)]),
('cols',"Each line is a number, then north, then east, then height. North comes first here. Mind that.",
  [z(EDTOP),m(204,141),w(.6),m(224,141),w(1),m(250,141),w(1),m(275,141),w(1),m(300,141),w(.5)]),
('foot',"I called the foot of the bank a hundred. The top row runs up to a hundred and twenty nine, and it stands highest in the middle.",
  [z(ED),m(290,141),w(.8),m(290,195),w(1),m(290,415),w(1),m(290,450),w(1.2),m(290,478),w(.5)]),
('import',"Close that, and bring the list in. Files, import, list of coordinates.",
  [k('ctrl+w'),z(FILES),c(27,33),w(.5),c(80,197),w(.8),c(360,197),w(.8)]),
('expect',"Number, north, east, height is what it expects already. So, O K, and name the file.",
  [z(IMP),m(280,300),w(2),k('Return'),w(1),z(FILE),t('bank.txt'),w(.5),k('Return'),w(1.2)]),
('crosses',"Twenty five little crosses. I take the magnifier and draw a box around them, so they fill the screen.",
  [z(FULL),m(320,400),w(1),c(60,328),('md',260,355),m(385,445),('mu',),w(1)]),
('all',"Pick the arrow, take the lot, and ask for a terrain model.",
  [z(PLANL),c(15,328),k('ctrl+a'),w(1),z(CALC),c(416,33),w(.7),c(470,242),w(.6)]),
('name',"It wants a name. I call it bank, in Spanish, to match the rest.",
  [z(DTM),t('Talud'),w(1.2),k('Return'),w(.5)]),
('tri',"It joins the spots into triangles. Each one is a flat little piece of ground, tipped the way the ground is tipped.",
  [z(PLAN),m(530,500),w(.8),m(580,420),w(.8),m(700,370),w(.8),m(820,300),w(.8),m(880,240),w(.5)]),
('cont',"Next I want the lines of equal height. Under calculations.",
  [z(CALC),c(416,33),w(.7),c(451,276),w(.8)]),
('three',"It offers one every meter, in feet. I'd rather have one every three feet.",
  [z(CONT),('dbl',654,350),k('ctrl+a'),t('3'),w(1),c(762,396),w(.8)]),
('crowd',"Where the lines run close, it's steep. Where they bend, that's the belly of the bank.",
  [z(PLAN),m(480,480),w(.9),m(600,500),w(.9),m(700,515),w(.9),m(820,495),w(.9),m(920,480)]),
('line',"To see it from the side, I run a line from the foot straight up the middle.",
  [z(PLANL),c(38,352),c(700,534),k('Return'),c(700,205),k('Return')]),
('forty',"Pick the line, and the panel says it is forty feet long. That is flat measure, the way a map takes it.",
  [z(PANEL),c(15,328),c(700,340),w(1.5),m(120,220),w(1.5),m(60,215)]),
('prof',"Calculations again, and the long profile.",
  [z(CALC),c(416,33),w(.6),c(529,310),w(.8),c(760,310),w(.9)]),
('profok',"I will take what it offers. It puts the profile in a new drawing.",
  [z(CONT),w(1.6),k('Return'),w(1.5),z(FULL),m(420,400),w(1)]),
('profzoom',"Small, so I box it with the magnifier.",
  [c(60,328),('md',220,352),m(455,452),('mu',),w(1)]),
('side',"There's the bank from the side. A hundred at the foot, a hundred and twenty nine at the top, in forty feet across.",
  [z(PROF),m(950,385),w(1),m(1015,335),w(1),m(1075,285),w(1),m(1140,238),w(1),m(1195,208),w(.5)]),
('tape',"A tape laid up that slope would run near fifty feet, not forty. The netting has to go where the tape goes.",
  [z(PROFR),m(955,380),w(1),m(1080,282),w(1),m(1198,205),w(1),m(1080,282),w(1),m(955,380)]),
('back',"Back to the plan, which is drawing number one.",
  [z(MENU),c(347,33),w(1),k('1'),w(1)]),
('poly',"Now I mark off what gets netted. The polygon tool, and the four corners, pressing return on each one. Then back to the first, to close it.",
  [z(PLANL),c(15,450),c(453,534),k('Return'),c(453,205),k('Return'),c(947,205),k('Return'),c(947,534),k('Return'),c(453,534),k('Return')]),
('pick',"It wants that outline picked, and nothing else. Edit, select, all polygons.",
  [z(MENU),c(15,328),c(75,33),w(.5),c(150,96),w(.7),m(362,96),c(362,147),w(.6)]),
('ask',"And here is what I came for. Calculations, sloped area.",
  [z(CALC),c(416,33),w(1),c(450,361),w(1)]),
('flat',"Flat, the way the map has it, two thousand four hundred square feet.",
  [z(AREA),m(600,385),w(.5),m(650,388),w(1),m(690,388)]),
('slope',"On the ground, two thousand nine hundred and thirteen, and a bit.",
  [m(600,353),w(.5),m(650,357),w(1),m(690,357)]),
('fifth',"Better than a fifth more. Five rolls hold twenty five hundred. I'd have run out with four hundred feet of bank left uncovered.",
  [z((420,250,440)),m(740,355),w(1.5),m(740,388),w(1.5),m(640,420),w(1.5),m(660,455)]),
('six',"Six rolls, then. That leaves eighty six feet for laps, which isn't much, so I'll lap them narrow.",
  [z(AREA),m(700,430),w(2),m(760,450),w(1),c(691,462),w(.8)]),
('net',"I'll put the netting in the picture. The shape is still picked. Format, polygon pattern, cross.",
  [z(MENU),c(209,33),w(.7),c(251,293),w(1),m(434,293),c(434,378),w(1)]),
('gray',"In gray, so it reads as netting and not as a black eye.",
  [c(209,33),w(.6),c(216,438),w(.8),m(432,438),c(432,574),w(1)]),
('write',"Last, I write the answer on it. The lettering tool, and a spot below the bank.",
  [z(PLANL),c(15,426),c(465,648),w(.8)]),
('type',"What the map says, what the ground says, and what to buy.",
  [z(TXT),t('MAP 2400   GROUND 2914 sq ft'),k('Return'),t('BUY 6 ROLLS OF 500'),w(.8),c(768,539),w(1)]),
('done',"I can not save it, so I'll copy those figures down before I shut the thing off.",
  [c(15,328),z(PLAN),c(1100,300),w(.5),m(1180,620),w(3)]),
]

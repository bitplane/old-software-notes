"""3D Studio film: cues (narration, caption, zoom, pacing) and the keys pressed during each."""
# step codes: 'ret', 'esc', 'up', 'down', 'left', 'right' = one key; 't:xyz' = typed; 'w:N' = wait N emulated s;
# 's:name' = debug snapshot; 'disk:file' = change disk in drive A
FULL = (48, 18, 680, 243)          # base crop of the 768x272 CPC picture: x, y, w, h
def zoom(cx, cy, k):               # a crop k times closer, same shape
    w, h = 680 / k, 243 / k
    x = min(max(cx - w / 2, 48), 728 - w); y = min(max(cy - h / 2, 18), 261 - h)
    return (x, y, w, h)
CUES = []
def cue(name, words, head, note, steps, z=FULL, mode='keys', **kw):
    CUES.append(dict(name=name, words=words, head=head, note=note, z=z, mode=mode, steps=steps.split(), **kw))

def point(n, x, y, z):
    return ' '.join('t:%s w:.6 ret w:2' % v for v in (n, x, y, z))
def pair(new, old):
    return 't:%s w:.6 ret w:2 t:%s w:.6 ret w:3' % (new, old)
def face(f):
    return 't:%s w:1 ret w:7' % f
DRAWN = zoom(390, 142, 1.75)       # the finished drawing, whole

cue('boot', "Pots of herbs in one row by the kitchen door, and the back ones don't get no sun. So I'm having a stand built, two steps, to lift the back row up.",
    'A two-step plant stand', 'the finished drawing', 'w:4', z=DRAWN, mode='run')
cue('start', "This here is Three D Studio, from Cobra Soft, for the Amstrad C P C, from nineteen eighty-seven. You start it from BASIC with run, quote, three d.",
    '3D Studio, 1987', 'Cobra Soft, Amstrad CPC', 't:run"3d w:1 ret w:2')
cue('menu', "It's a French program, so the menus talk French. I'll tell you what they say. That top line says make a new object.",
    'First menu', "Cr\u00e9ation d'un nouvel objet: make a new object", 'w:34 ret w:13', z=FULL, lead=6.0)
cue('max', "It asks how big a thing you've got in mind. Twenty sides, forty edges, thirty corners is more than plenty.",
    'How big?', 'faces = sides, ar\u00eates = edges, points = corners', 'w:2 ret w:6', z=FULL, lead=4.5)
cue('bar', "Now, there ain't any pencil in this thing. You give it corners by the numbers, then tell it which corners make a side. Over to Points, and pick coordinates.",
    'Points, by coordinates', 'Points > Coordonn\u00e9es', 'w:2 right w:2 right w:2 ret w:6 w:2 ret w:8')
cue('a', "I'll draw one side of it first, like you're standing alongside. Point A. That's the bottom corner under the low step. Nothing, nothing, nothing.",
    'Point a: the front foot', 'x (width)  y (depth)  z (height), inches', point('a', 0, 0, 0))
cue('b', "It goes two foot deep along the floor. So b is twenty-four inches over.",
    'Point b: the back foot', '0, 24, 0', point('b', 0, 24, 0))
cue('c', "Eighteen inches high at the back. That's c.",
    'Point c: back top', '0, 24, 18', point('c', 0, 24, 18))
cue('d', "The top step is a foot deep, so d is at twelve.",
    'Point d: top step, front edge', '0, 12, 18', point('d', 0, 12, 18))
cue('e', "Drop nine inches to the low step. That one is E.",
    'Point e: low step, back', '0, 12, 9', point('e', 0, 12, 9))
cue('f', "And out to the front edge, f.",
    'Point f: low step, front', '0, 0, 9', point('f', 0, 0, 9) + ' s:p1')
cue('trans', "That's one side. I don't aim to type the other one. This'll make a point that's a copy of another, moved over. Translation, they call it.",
    'Copy by translation', "Point image d'un autre par une translation", 'w:2 esc w:5 down w:2 down w:2 down w:3 ret w:6')
cue('vector', "Move it twenty inches my way, and none the other ways. That's the width of the stand.",
    'Move by 20, 0, 0', 'u = the direction and distance', 't:20 w:1 ret w:3 t:0 w:1 ret w:3 t:0 w:1 ret w:4 ret w:5')
cue('gh', "Then it's just, g is a copy of a. h is a copy of b.",
    'g from a, h from b', 'new point, then the one it copies', pair('g', 'a') + ' ' + pair('h', 'b'))
cue('ijkl', "And right on down to l. That's twelve corners, and I only had to figure six of them.",
    'i, j, k, l', '12 points in all', ' '.join(pair(*p) for p in ('ic', 'jd', 'ke', 'lf')) + ' s:r1')
cue('faces', "Now the sides. Back out, over to Faces, and make a face.",
    'Faces', "Cr\u00e9ation d'une face: make a face", 'esc w:4 esc w:4 left w:2 left w:2 ret w:6 ret w:6')
cue('face1', "You spell it out, going round the corners. a, b, c, d, e, f. It puts the edges in for you.",
    'Face 1: a b c d e f', 'one side of the stand', face('abcdef'))
cue('face2', "The other side, same way, g through l.",
    'Face 2: g h i j k l', 'the other side', face('ghijkl'))
cue('face5', "Then the bottom, the back, and the top step.",
    'Bottom, back, top step', 'abhg   bcih   cdji', ' '.join(map(face, ('abhg', 'bcih', 'cdji'))))
cue('face8', "The riser under it, the low step, and the front. Keep going round in order, or you get edges you never asked for.",
    'Riser, low step, front', 'dekj   eflk   fagl', ' '.join(map(face, ('dekj', 'eflk', 'fagl'))) + ' s:r4')
cue('count', "Eight sides, eighteen edges, twelve corners. It keeps the tally up top.",
    'The tally', '8 faces, 18 edges, 12 points', 'w:3', z=FULL)
cue('save', "Before I look at it, I save it. Back out to the big menu, pick save, and I'll call it stand.",
    'Save first', 'Sauvegarde: save. Nom du fichier: file name', 'esc w:4 esc w:4 esc w:8 ret w:8 ret w:3 t:stand w:2 ret w:4 s:u2')
cue('save2', "Always save first. Drawing it centered moves your numbers around.",
    'STAND.OBJ', 'Sauvegarde de STAND.OBJ', 'ret w:11', lead=3.0)
cue('persp', "Now then, a perspective drawing. It's already set to leave out the lines you couldn't see. Tell it go, and watch.",
    'Perspective drawing', 'Ar\u00eates cach\u00e9es: hidden edges. invisibles: not drawn', 'ret w:9 s:u4 ret w:1', z=FULL, lead=0.8, hold=5.0, last=0.3)
cue('draw', "It works out what's in front of what, one line at a time.",
    'Drawing, edge by edge', 'counter, lower left: edges done out of 18', 'w:46 s:u6', mode='run')
cue('seen', "Well, look at that. Two steps.",
    'Two steps', 'oblique view, 45 degrees', 'w:3', z=DRAWN)
cue('letter', "Type a point's letter and it shows you where that corner is. There's j, the near corner of the top step.",
    'Where is point j?', 'type a letter after drawing', 'w:1 t:j w:5 s:pj', z=DRAWN, mag=(353, 111), lead=3.2)
cue('dotted', "Once more, with the hidden edges dotted. That way the man building it knows what's back there.",
    'Hidden edges dotted', 'en pointill\u00e9s: dotted', 'ret w:6 ret w:8 up w:2 right w:2 down w:2 s:v1 ret w:1', z=FULL)
cue('dotdraw', "There's the inside of it, in dots. The back and the bottom, all there.", 'Hidden edges dotted', 'en pointill\u00e9s: dotted', 'w:46 s:v2', z=DRAWN, mode='run', tail=2.5)
cue('conic', "Now true perspective, the way your eye sees it, with the far end drawn smaller. That one's for showing folks.",
    'True perspective', 'conique: central perspective', 'ret w:6 ret w:8 up w:2 up w:2 right w:2 down w:2 down w:2 up w:2 left w:2 down w:2 s:w1 ret w:1', z=FULL)
cue('condraw', "Seen mostly from the side, this one.", 'True perspective', 'conique: central perspective', 'w:40 s:w2', z=zoom(388, 139, 1.5), mode='run', tail=1.8)
cue('proj', "Now what he'll build from. The flat views, all three, with the hidden lines dotted.",
    'Flat views', 'les trois vues: all three views', 'ret w:6 down w:3 ret w:10 s:x1 ret w:6 s:x2 down w:2 down w:2 s:x3 ret w:1')
cue('projdraw', "One view after the other, all to the same size, so he can lay a rule on them.", 'Flat views', 'side, top, end', 'w:74 s:x4', mode='run', tail=1.9)
cue('views', "Upper right is the side with the steps. Down under it, you're looking straight down. Upper left is from the end. Two foot deep, eighteen high, twenty wide.",
    '24 deep x 18 high x 20 wide', 'steps: 9 in. rise, 12 in. deep', 'w:4')
cue('anim', "Here's what I didn't expect out of a machine this small. Animation. It'll walk the stand around for you.",
    'Animation', "Rotation d'axes: turn about an axis", 'ret w:6 s:y0 down w:2 down w:2 down w:2 down w:2 down w:2 s:y1 ret w:60 s:y2')
cue('axes', "Turn it about the upright axis, all the way around, in eighteen pictures.",
    'Oz, 360 degrees, 18 pictures', "Angle total, Nombre d'images", 'ret w:8 s:y3 ret w:8 s:y4 ' + 'up w:1.5 ' * 3 + 'w:3 s:y5 ret w:12 s:y6', z=FULL)
cue('aset', "It remembered I like true perspective. So, go.",
    'conique', 'then VALIDATION', 'w:2 s:y7 ret w:5', z=FULL, lead=1.5)
cue('calc', "It figures every picture ahead of time, and it ain't quick. You could go feed the chickens.",
    'Calculating', 'left: edge    right: picture', 'w:600 s:c1 w:330 s:c2', mode='run', max=8.0)
cue('warn', "One thing to know. While it's figuring, it chews up its own program disk. So work from a copy. The turning stand goes on a data disk.",
    'Work on a copy of the disk', 'the calculation damages the program disk', 'disk:data.dsk w:2 ret w:20 s:d1', lead=6.5)
cue('yes', "Then a good copy goes back in, and yes, I want to see it.",
    'Play it now?', "Ex\u00e9cution de cette animation ?  Oui: yes", 'disk:fresh.dsk w:3 s:d2 ret w:60 s:d3', lead=2.5)
cue('play', "And there she goes. Round and round. It's got a back to it, and both sides match. I never drew a one of those pictures.",
    'The turning stand', '18 computed pictures', 'ret w:3 s:d4 w:3 s:d5 w:12 s:d6', z=zoom(388, 139, 1.45), mode='real')
cue('end', "Two nine inch steps, a foot deep apiece, twenty inches wide. I'll hand him the flat views and let him go cut boards.",
    'A two-step plant stand', '3D Studio, Cobra Soft, Amstrad CPC, 1987', 'w:8 s:d7', z=zoom(388, 139, 1.45), mode='real')

"""3D-Dreh film: cues (narration, caption, view) and the keys pressed during each."""
# steps, ';' apart: T text (typed), K key, W seconds, G x|y value (tap the cursor keys until that coordinate)
CUES = []
def cue(name, words, head, note, steps, z='text', **kw):
    CUES.append(dict(name=name, words=words, head=head, note=note, z=z, steps=[s.strip() for s in steps.split(';') if s.strip()], **kw))

def pt(*moves):                       # one point: go there one axis at a time, then SPACE
    return '; '.join(['G %s %d' % m for m in moves] + ['W .2', 'K Space', 'W .5'])

def angles(a, b, c):
    return 'T %d; K Return; W .6; T %d; K Return; W .6; T %d; W .6; K Return' % (a, b, c)

cue('open', "My brother's laid up with a broke leg, upstairs, till spring. All he's got is one window. So he's gettin' a bird feeder, and I want to know where to stand the post.",
    'A feeder for the window', 'the finished drawing', 'W 2', z='fig')
cue('title', "This is Three D Dray, by Frank Mueller, for the Amstrad C P C, from nineteen eighty-six. A German magazine printed it, and you typed it in yourself. Dray means turning, like on a lathe.",
    '3D-Dreh', 'Dreh is German for turning', 'T run"3d-dreh; W .5; K Return; W 8', z='basic')
cue('pages', "Three pages of German come first. Press a key for each one.",
    'The instructions', 'any key at TASTE', 'W 1.5; K Space; W 4; K Space; W 4; K Space; W 4', z='pages')
cue('choose', "Then it asks, do the points come from the program, or off the screen? Answer with a little b, for the screen. A big one won't do.",
    'Draw on the screen', 'type a small b', 'W 3; T b; W 1; K Return; W 4', z='ask')
cue('editor', "You draw just one side of the thing, and it turns that round the upright line six times. Arrow keys walk a little red dot. The numbers up top say where it is, and twenty of 'em make an inch.",
    'One side of the outline', 'arrows move, SPACE sets a point', 'W 1; G y 40; G x -50; W .5; G y 0; G x 0; W .5', z='edit')
cue('floor', "Down first, to the floor of the tray, and hit the space bar. Now out five inches, and hit it again.",
    'Points 1 and 2: the tray floor', '10 inches across', pt(('y', -100)) + '; ' + pt(('x', 100)), z='edit')
cue('lip', "Up one inch for a lip, so the bird seed don't blow away.",
    'Point 3: the lip', '1 inch high', pt(('y', -80)), z='edit')
cue('box', "Back in toward the middle, and up. That's the seed box. Where the red dot goes, it wipes lines off the screen, but don't fret, your points are kept.",
    'Points 4 and 5: the seed box', '4 inches across', pt(('x', 40)) + '; ' + pt(('y', 20)), z='edit')
cue('eave', "Now the roof. Way out past the tray, to shed the snow.",
    'Point 6: the eave', '17 inches across', pt(('x', 170)), z='edit')
cue('peak', "Up and back to the middle, for the peak. It sits right on the upright line, so it gets no corners. Then a little knob on top to hang it by, out a little and back in.",
    'Points 7 to 9: the roof and knob', 'the peak is on the upright line', pt(('y', 110), ('x', 0)) + '; ' + pt(('y', 126), ('x', 16)) + '; ' + pt(('y', 142), ('x', 0)), z='edit')
cue('enter', "Nine points. There's no undo, so look it over, and press Enter.",
    'ENTER ends the outline', 'no delete, no undo', 'W 3.5; K Return; W 3', z='edit')
cue('ang0', "It wants three angles. The first tips it, the second leans it over, and the third spins it on its own post. Give it nothing, nothing, and nothing.",
    'Three angles, in degrees', 'tip, lean, spin', 'W 6; ' + angles(0, 0, 0), z='prompt')
cue('draw0', "There goes your one side, and the copies of it. The red lines tie them into six sides.",
    'Drawing', 'the outline, six times round', 'W 30', z='fig', run=True)
cue('side', "Seen dead from the side. Tray, seed box, and a roof that sticks out a good three inches past the tray all round.",
    'Angles 0, 0, 0', 'side view', 'W 2', z='fig')
cue('ang1', "Now for it. That window sits nine foot above the feeder. Set the post handy, four foot out, and he looks down mighty steep. Call it sixty-five. And spin it fifteen, so the corners don't hide each other.",
    'Post 4 feet out', 'tip 65 degrees, spin 15', 'W 7; ' + angles(65, 0, 15), z='prompt')
cue('draw1', "Wait on it. It's BASIC, and in no hurry. First it goes round with your one side, and then it ties up the corners.",
    'Drawing', 'angles 65, 0, 15', 'W 30', z='fig', run=True)
cue('hid', "Well, there. The whole tray sits inside the edge of that roof. My brother would just lay there, looking at shingles.",
    'The roof hides the tray', '4 feet out: no birds', 'W 2', z='fig')
cue('ang2', "So walk the post out. At eleven foot he'd look down about forty. Same spin.",
    'Post 11 feet out', 'tip 40 degrees, spin 15', 'W 2; ' + angles(40, 0, 15), z='prompt')
cue('draw2', "Round she goes again. Same nine points, only seen from lower down. Keep your eye on the bottom.",
    'Drawing', 'angles 40, 0, 15', 'W 30', z='fig', run=True)
cue('show', "Now look at that. The front of the tray sticks out below the roof. A bird sitting on that edge, my brother will see him. The post goes eleven foot out.",
    'The tray shows', '11 feet out: birds', 'W 2', z='fig')
cue('ang3', "One more, for whoever builds it. Just a little tip, fifteen, and the same spin.",
    'For the builder', 'tip 15 degrees, spin 15', 'W 1; ' + angles(15, 0, 15), z='prompt')
cue('draw3', "Well, there is your bird feeder. Six sides to the roof, six to the tray, and a seed box in between.",
    'The feeder', 'angles 15, 0, 15', 'W 30', z='fig', run=True)
cue('stop', "There's no save in it. So stop it, with Escape twice, and ask BASIC for the points.",
    'No save: list the points', 'ESC ESC, then a FOR loop', 'K Esc; W 1; K Esc; W 2; T mode 1:for t=1 to s:print x(t)~y(t):next; W .5; K Return; W 4', z='text')
cue('data', "Wipe the program out with new, and type the points back as data lines: a number, across, and up, for each one. Save just those, with comma A, for plain words. Any day after, load the program, merge that in, and run.",
    'Keep the points', 'DATA lines, then SAVE "feeder",a', 'T new; K Return; W 1; T 840 data 1,0,-100,2,100,-100,3,100,-80,4,40,-80,5,40,20,6,170,20,7,0,110,8,16,126,9,0,142; K Return; W .5; T 850 data -9999,0,0; K Return; W .5; T save"feeder",a; W .5; K Return; W 6', z='text')
cue('end', "Eleven foot it is. I'd best get that hole dug before the ground freezes.",
    'Post 11 feet out', 'so he can see the birds', 'W 2', z='fig')

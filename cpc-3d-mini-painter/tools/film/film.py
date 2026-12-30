"""3D Mini-Painter film: cues (narration, caption, view) and the keys pressed during each."""
# steps, ';' apart: T text (typed), K key, W seconds, G x y (hold the cursor keys until the cursor is there)
CUES = []
def cue(name, words, head, note, steps, z='text', **kw):
    CUES.append(dict(name=name, words=words, head=head, note=note, z=z, steps=[s.strip() for s in steps.split(';') if s.strip()], **kw))

def pt(*xy):
    return '; '.join('G %d %d; W .25; K Space; W .5' % p for p in xy)

cue('boot', "Our preacher runs long. The committee took a vote, and now I'm to get a big sand glass made for the pulpit. The glass blower wants to see the shape first.",
    'A sand glass for the pulpit', 'the finished drawing', 'W 2', z='fig')
cue('title', "This is Three D Mini Painter, by Volker Nordhoff, for the Amstrad C P C, from nineteen eighty-eight. It came printed in a magazine, and you typed it in yourself. To start it you type run, then a quote mark, then three d paint.",
    '3D Mini-Painter', 'Volker Nordhoff, in CPC Amstrad International', 'T run"3dpaint; W 1', z='basic')
cue('menu', "It talks German. Top line says make a body, meaning a solid thing. Under that, load one, save one, save a picture of the screen, and change the screen mode. You press the number.",
    'Main menu', 'create, load, save, save the screen picture, change screen mode', 'K Return; W 12')
cue('shapes', "One. Now it wants the shape, looking down on it. Three corners, four, and on up to round. Round is handsome, but it takes all afternoon. Eight corners will do, and that's number six.",
    'Basic shape', '3 = triangle ... 6 = octagon, 7 = round', 'T 1; W 7; T 6; W 2')
cue('box', "Here's the notion. You don't draw the whole glass. You draw one side of it, and the machine carries that round a post. The post stands just left of this box. Cursor keys move that little speck, and the space bar puts down a point.",
    'One side of the outline', 'cursor keys move, SPACE sets a point', 'W 2; G 200 50; G 220 30', z='edit')
cue('p1', "There's no ruler and no numbers, so you go by eye. I'm starting with the bottom board. Way out here.",
    'Point 1: the bottom board', 'go by eye', pt((416, 14)), z='edit')
cue('p2', "Up a little, and a hair farther out. That bevel is a trick. This thing only draws a ring where the outline turns.",
    'Point 2: a slight bevel', 'a ring is drawn where the outline turns', pt((428, 34)), z='edit')
cue('p3', "Then straight back in, to where the glass sits on the board.",
    'Point 3', 'foot of the glass', pt((320, 34)), z='edit')
cue('p45', "Now up the round side of the bottom half. Out and up. Widest right about here.",
    'Points 4 and 5', 'the bottom bulb', pt((376, 66), (392, 102)), z='edit')
cue('p68', "Then she draws in. In, and in, and in some more.",
    'Points 6 to 8', 'drawing in', pt((368, 138), (288, 170), (188, 190)), z='edit')
cue('p9', "That's the neck, where the sand runs through. Don't pinch it plum shut, or the sermon never ends.",
    'Point 9: the neck', 'the narrowest place', pt((176, 198)), z='edit')
cue('p1012', "Above the neck it's the same thing upside down, so out she goes.",
    'Points 10 to 12', 'the top bulb', pt((188, 206), (288, 226), (368, 258)), z='edit')
cue('p1314', "Widest again, and start back in.",
    'Points 13 and 14', 'the top bulb', pt((392, 294), (376, 330)), z='edit')
cue('p1517', "Top of the glass. Out to the edge of the top board, and up one bevel. Seventeen points, and the count's right there on the left.",
    'Points 15 to 17', 'the top board', pt((320, 362), (428, 362), (416, 382)), z='edit')
cue('copy', "No rubber and no undo, so look it over. Then press the Copy key.",
    'COPY draws it', 'no delete, no undo', 'W 3; K Copy', z='edit')
cue('draw', "First the bottom ring. Then it climbs, eight edges at a time, and drops in a ring every place I turned the outline. It's in no great hurry, being BASIC, but you can watch it think. I've had hired men that was slower.",
    'Drawing', '17 points, 8 corners', 'W 24', z='fig', run=True)
cue('seen', "There she is. Anybody would know that for a sand glass. Both halves the same, a neck between, and a board top and bottom.",
    'The sand glass', 'wire frame, seen a little from above', 'W 2', z='fig')
cue('back', "When it says copy up in the corner, press Copy again, and you're back at the menu.",
    'Back to the menu', 'COPY', 'W 2; K Copy; W 3', z='text')
cue('save', "Three saves it. I'll call it sand glass, leaving off the last s, because eight letters is all you get.",
    'Save the body', 'SANDGLAS, saved as SANDGLAS.3D', 'T 3; W 3; T sandglas; W 2; K Return; W 8')
cue('pic', "Four saves the screen itself, as a picture, under the same name. Handy for showing round.",
    'Save the screen picture', 'SANDGLAS.PIC', 'T 4; W 4; T sandglas; W 2; K Return; W 12')
cue('again', "To be sure it took, I'll quit, which is Escape twice, and start the program fresh.",
    'Start again', 'ESC ESC, then run"3dpaint', 'K Esc; W 1; K Esc; W 2; T run"3dpaint; W 1; K Return; W 12')
cue('list', "Two loads. There's mine in the list, along with the bottle and the teddy bear that came with it.",
    'Load a body', 'the *.3D files on the disk', 'T 2; W 7', z='list')
cue('load', "All it saved was the points, so it draws the whole thing over from those.",
    'Loading SANDGLAS', 'drawn again from the points', 'T sandglas; W 1; K Return; W 40', z='fig', run=True)
cue('end', "Glass blower gets his picture, and the preacher gets twenty minutes. By the sand.",
    'Twenty minutes', 'SANDGLAS.3D', 'W 3', z='fig')

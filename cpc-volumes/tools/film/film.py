"""Volumes film: cues (words, panel heading and note) and what is done during each.
steps, ';' apart: T text (typed), ENTER, SPACE, A dir shift count gap, PLAY, REC, W seconds; V name = close-up from here."""
from outline import PTS, point
CUES = []
def cue(name, words, head, note, steps, lin=False, take=1):
    CUES.append(dict(name=name, words=words, head=head, note=note, lin=lin, take=take,
                     steps=[s.strip() for s in steps.split(';') if s.strip()]))
def pts(a, b):                    # outline points a..b (1-based), from where the cursor was
    out = []
    for i in range(a - 1, b):
        out += point((10, 30) if i == 0 else PTS[i - 1], PTS[i], 2)
    return '; '.join(out)

cue('open', "Our yard alley has nine pins, whittled by nine different men, and the fat one ain't gone down since June. So all nine get turned new off one shape, and the man with the lathe wants to see it.",
    'Nine pins, one shape', 'the finished drawing', '')
cue('title', "This is Volumes, by Hervé Masson, for the Amstrad C P C four sixty-four, from nineteen eighty-six. A French science magazine printed it, and folks typed it in at the kitchen table.",
    'Volumes', 'a BASIC listing from the magazine Science & Vie Micro', 'V boot; T run"\\n; W 2')
cue('load', "Mine's on tape. Type run and a quote mark, press play and any key, and go sweep the alley. It's about a minute and a half.",
    'Loading from tape', 'RUN"  then PLAY and any key', 'PLAY; W 1; SPACE; W 112', lin=True)
cue('screen', "Here's the whole drawing board, in French. The post up the middle is what it spins round. You draw just one side of your pin, and she does the rest.",
    'One side only', 'Z is the middle of the pin', 'V edit; W 3')
cue('keys', "Arrow keys walk that little speck. Hold shift and it takes longer strides. Space drops a point. The numbers at the left say how far out you are, and how high. Down to the floor first, on the post.",
    'Point 1: the floor', 'SHIFT+arrows: fast. SPACE: a point', pts(1, 1))
cue('base', "Then out a little for the foot, and up, and out.",
    'Points 2 and 3', 'the foot', pts(2, 3))
cue('belly', "Now the belly. It's widest right here, then it starts back in. A pin wants its weight down low, or it'll wobble.",
    'Points 4 to 6', 'the belly', pts(4, 6))
cue('neck', "In to the neck. That's where a man picks it up, so don't whittle it to a toothpick.",
    'Points 7 to 9', 'the neck', pts(7, 9))
cue('head', "Then the head. Out, up, round it over, and home to the post. Thirteen points, and the count's there on the left.",
    'Points 10 to 13', 'the head, closed at the top', pts(10, 13))
cue('check', "There ain't any rubber and there ain't any undo, so look it over good. Then press Return.",
    'RETURN: outline done', 'no undo, no delete', 'W 4; ENTER; W 3')
cue('angles', "Now it asks questions. Do I want to pick the angles? I do. Nothing on the first one, minus twenty so we see a little down on it, and then a turn of eight degrees.",
    'Viewing angles', 'O (yes), then x, y, z = 0, -20, 8', 'V ask; W 2; T o; W 4; T 0,-20,8\\n; W 2')
cue('sweep', "Sweep it three hundred and sixty degrees, clear round. Thirteen lines down the sides, which makes twelve flat faces about.",
    'Sweep and meridians', '360 degrees, 13 meridians = 12 sides', 'V ask2; T 360\\n; W 3; T 13\\n; W 1')
cue('working', "Working on it, it says. Every corner of that pin is being figured, in BASIC.",
    'Traitement en cours', 'processing under way', 'V wide; W 32', lin=True)
cue('light', "Scale, one. A little light all over, three. A lamp, twelve strong. And where to hang the lamp: out front, off to the right, and up high.",
    'Scale and light', 'scale 1, all-round light 3, lamp 12 at 500, 300, 300', 'V light; T 1\\n; W 2; T 3\\n; W 2; T 12\\n; W 2; T 500,300,300\\n; W 1')
cue('paint', "Now it paints. Far faces first and near ones over the top, one at a time, so whatever's hidden stays hidden. Sixteen shades, from speckled clear up to solid white, and a white line round every face. On the real machine this is a good six minutes. I've shaved it some. Time enough to feed the chickens.",
    'Painting', 'far faces first, near faces over them', 'V paint; W 385', lin=True)
cue('seen', "Well, that there is a ninepin. A blind mule would know it.",
    'The ninepin', '12 sides, 144 faces', 'W 4')
cue('again', "Before the turner sees it, I want the light from the other side. No to saving, yes to another drawing. Same pin, same angles, and it just asks about the light again. This time the lamp hangs to the left.",
    'Another drawing', 'n, then o: same pin and angles, new light', 'V light2; W 1; T n\\n; W 3; T o\\n; W 4; T 1\\n; W 2; T 3\\n; W 2; T 12\\n; W 2; T 500,-300,300\\n; W 1')
cue('paint2', "Round she goes again. Watch the belly. The bright side has moved over to the left. That's how you tell round from flat, and how you see the neck pinch in.",
    'The lamp on the left', 'lamp now at 500, -300, 300', 'V paint; W 400', lin=True)
cue('save', "Now save it. All it can save is the picture, not the pin, so write your numbers down. Record and play on the tape, then yes.",
    'Save the picture', 'REC and PLAY, then o', 'V save; W 3; REC; W 2; T o\\n; W 195; STOPREC; T n\\n; W 3', lin=True)
cue('reload', "Then I shut her off, start fresh, and call that picture back off the tape. It crawls in by stripes. Eight times down the screen, and then she's all there.",
    'Back from tape', 'after a restart: LOAD "!image",&C000', 'V boot2; T MODE 2:INK 0,0:INK 1,26:BORDER 5:LOAD"!image",&C000; W 2; ENTER; W 1; PLAY; V paint; W 200', lin=True, take=2)
cue('end', "That goes to the man with the lathe. Nine of 'em, all alike, and no more fat one.",
    'Nine of them, all alike', 'saved as IMAGE', '')

def steps(take):
    out = ['W 3']
    for c in CUES:
        if c['take'] == take and c['steps']:
            out.append('M ' + c['name']); out += c['steps']
    out += ['M done', 'W 1', 'END']
    return out

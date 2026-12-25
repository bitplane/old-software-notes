"""mksteps.py - writes plan/steps.md: each line of the script with what's done, the hand times of the recording and the times in the film"""
import json
E=json.load(open('rec/t1.json')); M=[(t,c[1:]) for t,c in E if c[0]=='>']; T={n:M[i+1][0]-t for i,(t,n) in enumerate(M[:-1])}
J=json.load(open('timeline.json')); WH=J['where']; TT=J['length']-4
D='''a1||the finished picture in Preview, the bulb seen from the stool, then the side view with the lines
a2||the empty scene (six colors are in it already), close-up of the tools, the menu with the middle button. Its own recording, step S0
b1|A|Sweep/Rotate, the lock on
b2||points -400,-150, -150,300, 0,300 (at x 0 click 3 dots left of the middle line), No. of faces 16, Go
b3||Scale, the box, 0.2 0.2 0.2, OK. Then Color, the name, Shade
b4|B|the same with 0,250, -200,150, -250,0, -200,-150, 0,-250, faces 12, scale 0.04 0.04 0.04
b5||Color, click the name, New Color, 100 80 0, name Bulb, OK. Then the name again, Bulb
c1|C D|cord first: -100,0, -100,50, -50,50, -50,250, -500,250, -500,300, 0,300, faces 8, scale 0.05 1.2 0.05, Cord. Mostly cut. Object, name Stool, Return, Sweep/Rotate: -150,0, -50,50, -50,350, -200,400, -200,450, 0,450, faces 12, scale 0.4 0.4 0.4, Stools
c2|E1|Object, Kitchen, Return, Sweep/Rotate: -350,-450, -350,-400, -50,-350, -50,200, -500,250, -500,300, 0,300, faces 16, scale 0.4 0.4 0.4, moved to 0 -420 0, Wood
c3|E2|Object, the arrow, Stool, Place, and typed: -270 -600 0; 270 -600 0; 0 -600 -270; 0 -600 270
d1||close-up of a stool and the table, nothing clicked
d2||the same
d3|F1|Plane, two corners at -240 -150 0, two at 0 -10 0, all typed. Sight
d4|F2|Plane, two corners at -240 -80 0, two at 240 -80 0. Sight
e1|F3|Object, the arrow, Root, Edit. Place Kitchen at 0 0 0. F6 for lines in color. Close-up of the edge
e2||the same picture, close-up from the eye to the bulb
e3||the same
f1|G1|the arrow in the info box as far as the Kitchen, Delete. The screen full of one color is its own recording, steps S1 and S2. Preview needs up to 15 s there until it's done
f2|G2|Light, -350 700 -450 (shown in f3). Viewer, 90 -32 -283, OK (the box then says 328 for -32). Shift and the key for Perspective
f3||menu, View, Preview. A key goes back
g1|H1|front view, the arrow to the shade, Sweep/Rotate, first point pulled from -400,-150 to -400,-300
g2||faces 16, Go, scale 0.2 0.2 0.2, Shade
g3|H2|Perspective, Preview, a key. Then the two pictures from the stool next to each other
g4||the two pictures, then the second one alone
h1|I1|front view, place Kitchen at 0 0 0. Close-up of the edge: line and edge are about 2 dots apart there
h2||the same, close-up of the level line
i1|J1 J1b J1c J2|Object, Kitchen, Edit; the two planes picked by the arrow, Delete; Plane with the corners -700 -600 -500, -700 -600 1500, 700 -600 1500, 700 -600 -500, Floor. Back to Root. Ctrl-A, 0 130 0, OK. Viewer 20 18 -4500, Perspective
i2||Preview, a key
j1|K|F3, lampshade, the little picture dragged into the open folder Kitchen, which is empty before
j2||the finished picture again'''.split('\n')
S={l.split('|')[1]:l.rstrip('\n').split('|') for l in open('plan/script.txt') if l[0]!='#'}
assert [d.split('|')[0] for d in D]==list(S)
o=['# Steps','','Everything was done with mouse and keys in the real program, at hand speed, in one go after a restart of the computer. The program is unchanged. `../steps/film.py` has one function for each step, and `../steps/check.py` compares the saved file with the plan.','',
'"By hand" is the recording, waits included.','','| Line | What\'s done | Step | By hand, s | Film, s | Starts at |','|---|---|---|---|---|---|']
for d in D:
    i,st,t=d.split('|'); K=list(WH); n=(WH[K[K.index(i)+1]] if i!=K[-1] else TT)-WH[i]; h=sum(T[x] for x in st.split()) if st else None; at=WH[i]
    o.append(f"| {i} | {t} | {st} | {'' if h is None else round(h)} | {n:.1f} | {int(at//60)}:{at%60:04.1f} |")
o+=['',f'In all {sum(T[k] for k in T if k!="K0"):.0f} s by hand, and {int(J['length']//60)}:{J['length']%60:02.0f} in the film, with 4 s for the end card. K0 opens the folder window, off camera.','','A step without a time belongs to the one above it.','','# Before recording','',
'- Restart, start file with 256 colors. In 16 million the colored lines come out in wrong colors.','- Close the folder windows that open at the start. The Kitchen folder has to be empty.','- Keep the clicks on empty places away from the parts. An empty place is at 300,200 in the emulator\'s window.','',
'# Traps','','- An outline that starts at the same point as the one before it loses its first point. That\'s why the socket starts at -100 and the stool at -150.','- An outline has to end at the middle line, not start there. Otherwise the first ring of faces is black in Preview.','- Opening a sweep again sets faces to 10 and scale to 1.\n- Color percentages in steps of 20 come out right in the colored lines. 75,75,70 was pink.\n- Preview has one lamp, a black background and no way to change either.','- With the kitchen in, Preview from the seat paints giant faces one after the other, and ends in a single flat color.','- Preview uses the top left 640 by 512 dots of the window, so the film has to crop to that.','- Preview changes the screen mode, and the hourglass stays until it\'s done. The film cuts both out.']
open('plan/steps.md','w').write('\n'.join(o)+'\n'); print(o[-14 if 0 else len(D)+9])

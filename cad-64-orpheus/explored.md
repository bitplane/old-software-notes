# CAD 64: explored
## For the writer
See review.md for tried / from texts / open. Traps: unclosed file; one slice = scattered lines; undump kills the
keyset joystick (see how-to.md); no way from CREATE to MAIN MENU without a closed outline (seen so far).

## Checklist (screenshots: work folder shots/, names given)
- [x] create: set point, line, close (joins to first point, -> AMEND)
- [x] create: circle: SIDES 0003 -> 0008 with stick, fire -> polygon, -> AMEND
- [ ] create: four arrows
- [ ] amend 1 box-arrow: white hand, no visible change on 1 slice
- [x] amend 2 narrower, 3 wider: act on fire
- [ ] amend 4: square cursor with X/Y (083,093); effect on corner not established
- [x] amend 5 ADD SLICE: "SLICE 02 Z 0035 SET WIDTH"; stick changes Z (0198 seen); Z 0000 after a polygon
- [ ] amend 6 cube+ (CREATE FIGURE 2 appears); 8 cube-
- [x] amend 7 eye -> VIEW
- [x] view: rotate (right: LONG 060->048; up: LAT 045->050), distance (1500->1504), magnify (750->772), H, eye (b1,b2: the redraw clears the screen first)
- [ ] view: four arrows: picture appeared moved at next redraw (seen once)
- [x] edit 1 octagon: FIGURE nnnn (stick up/down), fire -> SLICE nnnn. 4 and 108 were refused (fire did nothing); 1 accepted (ck1-4, k1-5). What happens after SLICE: see review.md
- [x] edit 2 four arrows: moves cursor, X CORD/Y CORD, fire -> menu; nothing drawn (e1a-d)
- [x] edit 3 TEXT: typed at cursor; fire does not end, Return does. Of "box12" BO12 showed, of "tank" and "abc" some letters missing (tz1,tz2,tx1)
- [x] edit 4 dotted arrow: line from cursor position at choosing to where moved, fire draws (e3a-c)
- [x] edit 5 wavy arrow: freehand trail while moving, fire ends (e4a-c)
- [x] edit 6 patterned disc: SHADE nnnn (stick), fire, move, fire: flood fill with pattern, slow, stops at lines (sh1-3, SHADE 0190)
- [x] edit 7 brush: BRUSH nnnn (stick), fire; freehand then uses it. 1 thin, 3 broad (bs2), 71 drew nothing (br2)
- [x] edit 8 left arrow: MAIN MENU
- [x] options 1 dashed box: dashed frame at once (o0a); 2 box: nothing visible on screen with no frame (o1a)
- [x] options 3 corner top-left: lines along top and left (o2a); 4 corner bottom-left: left and bottom (o3a)
- [x] options 5 cross through middle (o4a); 6 grid 6x5 (o5a)
- [ ] options 7 C: "ZONE nnnn COLOUR", stick up/down changes ZONE (0041), fire -> menu; no visible effect (o6a-d)
- [x] options 8 back arrow
- [x] view R -> AUTO VIEW "CHANGE BY": rotate, dist, mag, H, I, +, -, exit; HIDDEN 0, LAT LONG DIST MAG 0. rotate + stick left -> LONG 155 (an1,an2)
- [ ] auto view I + - : not tried
- [x] ANIMATE FRAME: F (down: FRAMES 36->0000), R (RESTART 0->1), clock (up: TIME 50->53), G -> "FRAME 001 COMPILE"; fire -> "ANIMATE" (f1,r1,c1,g1-g4). With FRAMES 0000 the counter stayed at 001 for over a minute
- [x] main: C, eye, box (clears drawing), E, cassette, circle, Q (earlier test)
- [x] save/load: starts SAVE 1 / LOAD 0 C; floppy once -> LOAD 1 D, again -> SAVE 1 D (p1-p3); cubes; name; Return
- [ ] tape
- [x] keyboard: CIA1 DDRA = $FB in the running program: 5 R D 6 C F T X do not register (tz1: "box12" -> BO12)
- [x] P, Q in the SAVE/LOAD name prompt are typed as letters (P1, Q1); no printer output there
- [x] after a load or save the menu stays open on the cube; fire on it asks for a name again

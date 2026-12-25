# Our PrintCADD 3-D test drawings

We drew all of these for this purpose in PrintCADD 3-D 1.09 (DOS, July 1992). There are no names in them. `.GVF` is the only drawing format that the program saves.

The program opened all of them again after a restart, and what it showed matches the file, checked with `tools/proj.py`. They're also in oldcad, in `tests/data/printcadd-3d`, with pictures and plots.

Positions are x,y,z. x right, y up in the plan, z towards you. In inches, except METRIC. Units are inches with 3 decimals, limits -10 to 10, grid 1, plan view, one window, line colour 14, solid, fill colour 4, pattern 0, layer 1, except where it says so.

| File | What is in it |
|---|---|
| EMPTY | nothing. 930 bytes |
| LINES | Closed: triangle -12,-8 -8,-8 -12,-5. Rectangles -6,-8,0 to -1,-6,0 and 1,-8,0 to 6,-6,3. Slanted 8,-8,0 12,-8,0 13,-5,2. Pentagon 1,1 6,1 6,5 3,7 1,5, with the centre that Escape gives. Rectangle 8,1 to 13,7 with the hole 10,3 to 11.5,5, centre 9,2. Open: -12,1,0 -7,1,0 -7,4,2 and -11,2,0 -9,3,5, centre -10,2,1. Not ended: -12,8,0 to -5,8,0 |
| CURVES | Circle, centre -10,-6, edge -7,-6, 24 sides. Arc, centre -2,-6, edge 1,-6, 30 to 120 degrees, 16 sides. Two-point circle 3,-6,0 to 7,-6,2, 12 sides. Three-point circle 9,-6,0 13,-6,0 11,-3,1, 12 sides. Three-point arc -13,1 -10,4 -7,1, 10 sides. Ellipse, centre -1,2, corner 3,4, 20 sides. Smooth curve through 6,0,0 8,4,1 10,1,2 13,5,3, 6 chords each. Anchored curves -12,6,0 -6,6,2 -9,9,1 and, with `Altspline`, -2,6,0 1,9,2 4,6,0 |
| PIECES | Outlines in pieces, fill 8. The line -12,0 -12,-6 -4,-6 -4,0 with the arc round -8,0 from -4,0 to -12,0. The rectangle 1,-7 to 13,7 with a doorway as its hole, the line 10,-1 10,-6 4,-6 4,-1 with the arc round 7,-1. The lines -12,4 -5,4 and -12,4 -9,8 -5,4 |
| BLOCK | The L 0,0 5,0 5,2 2,2 2,3 0,3, centre 1,1, 2 thick. A peg 4,0.5,2 to 4.5,1.5,2, 3 thick. View turned 303.69, 334.341, 16.102 |
| SURF | Rectangle -13,-9 to -11,-7 pushed along 2,1,3. Rectangle -6,-9 to -4,-8 cut by the plane -6,-9,2 -4,-9,4 -6,-8,2. Circles of 8 sides round 1,-7, radius 2 at z 0 and 1 at z 3, joined. The line 6,-5 8,-5 7,-3 6,-3 turned round x 6 in 12 steps. Triangle -8,3,0 -6,3,0 -6,4,1, 6 times round the upright axis at -10,3 |
| SOLIDS | Plate -10,-6,0 to -2,-1,0, 1 thick, fill 2. Block -8,-5,1 to -4,-2,1, 3 thick, fill 4. Plate 0,-6 to 8,-2, 2 thick, fill 1, with the hole 2,-5 to 6,-3 all the way through |
| PENS | 15 squares of 3, corners at x -12 + 5 times (i mod 5), y -6 + 5 times (i div 5). Line colour i, fill colour 14 - i |
| PATTERNS | The same squares, line 2, fill 14 on 1, pattern i. A strip -12,-9.5 to 12,-7 with user pattern 15, which is `01 01 01 FF 10 10 10 FF` in our settings and isn't in the file |
| STYLES | 15 lines -10,y to 12,y+0.5, y = -7 + i, style i, colour 2 |
| LAYERS | Layer 1 "Base": -10,-6,0 to -4,-2,0. Layer 2 "Second layer": -8,-4,2 to 2,1,2. Layer 3 "Hidden", turned off: 4,4,0 9,4,0 4,8,3. Needs its `.LYR` |
| TEXT | Font STANDARD, 1.5 by 2: "Door 7" left at -12,6. "Gate" right at 13,6. "Pump 3" centred at 0,2,1. 1 by 1: "Shelf" from -12,-2 to -7,1. "Rail" in the box 3,-3,0 9,-3,0 10,0,2. "Left" stacked -12,-4 -12,-9 -10,-9. Font PICA: "Bolt 12" left at -3,-8. All lines |
| DIMS | Letters and arrows .6. Rectangle -10,-6 to -5,-2 with 5" below and 4" at its right. Line 2,-6 to 8,-3 with 6" level and 6.708" along it. Pointer -6,1 -8,4 -10,4 with "Oak". Lines 3,2 to 9,2 and 3,2 to 6,7, with a pointer 6,2 6,1 that gives 59.04 Degrees |
| DUAL | Rectangle -10,-2 to -5,2 with the dimension 5" (12.7cm) at y 5 |
| VIEWS | The L of BLOCK, 2 thick, in four windows. A plan, zoom 2 round 2,1,1. B front. C right. D turned 303.69, 334.341, 16.102, in perspective: vanishing point 2,1,1, viewing distance 15, clipping distance 3 |
| AXES | Box -6,-3,0 to 4,3,0, 5 thick, turned 298.3, 333.054, 13.712. Axes set to its front face. A circle of 16 sides on that face, centre -1,-3,2.5, radius 2 |
| GROUP | Rectangle -12,-8 to -9,-6. Triangle -6,-8,0 -3,-8,0 -6,-5,2. Open 0,-8,0 3,-8,0 3,-6,1. Copies 4 up: the rectangle moved 1,1,2, the triangle turned 90 round z at -6,-4, the lines scaled by 2 from 0,-4 |
| DELETED | The first three of GROUP, with the rectangle and the lines deleted. Rectangle 6,-8 to 9,-6, changed to colour 2. Rectangle 6,-4 to 9,-2, changed to open |
| PURGED | DELETED after `File`, `Purge`. 188 old bytes are left after the end |
| MODIFY | Rectangles -12,-8 to -9,-6 with one corner moved to -8,-5,2, -6,-8 to -3,-6 with its centre moved to -3.5,-7, and 0,-8 to 3,-6 with its right side stretched by 5,1. Open -12,0 -9,0 -9,3. Not ended: 5,2 8,2 5,5, whose last line was deleted. 50 old bytes at the end |
| PARTS, BRACKET.SRF | The part is the L -.5,-.5 .5,-.5 .5,-.25 -.25,-.25 -.25,.5 -.5,.5. Placed in the box -12,-8,0 -8,-8,0 -8,-5,2. Stacked -5,-8 -1,-8 -1,-5. Between 2,-8 and 6,-8. Then 3 by 2: left at -10,2, right at 10,2, centred at 0,2,1 |
| FEET | Units feet and 1/16 inch, limits -20 to 20. Rectangle -10,-6 to 5,3, in inches |
| METRIC | Units cm with one decimal, limits -10 to 10 cm. Rectangle -8,-6 to 4,3 cm |
| STILE | Practice piece, `tools/steps/stile.txt`. Posts, rails, two steps and four legs: 11 boards, 66 faces, in perspective from 200 |
| POST | Practice piece. The line 0,0,0 6,0,0 6,0,2 4,0,3 3.5,0,14 5,0,15 5,0,17 0,0,18.5 turned round z in 16 steps |
| PLATE.MAC | Macro that draws the rectangle -8,-6 to -3,-2 |
| SOLIDS.PFL, SOLIDS3D.HPG | SOLIDS as a print file for an 8-pin printer, in the plan, and as a plot, turned |
| OVEN, OVENLOW | The oven of the film: a base, a front with a doorway, a chimney and a dome in two halves. The door is 13 high in OVEN, with four windows, and 10 in OVENLOW, with one. Both need their `.LYR`. All places are in the README of oldcad's `tests/data/printcadd-3d` |

Only LAYERS, LINES and STILE have their `.LYR` here. The others would all be the 16 bytes that LINES has: `No name` and `X`. The letters in TEXT, DIMS and DUAL are the program's strokes for a few short words.

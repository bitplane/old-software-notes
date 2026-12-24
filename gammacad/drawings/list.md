# Test drawings made in GammaCAD PRO 3.00

All drawn by us, with nothing copied, and no names in them. Units are drawing units (inches on the page), with 0,0 at the bottom left of a
Letter page. Each `.gc1` has a `.dxf` of the same name, exported by the program. Unless a line says otherwise, everything is on
the layer MAIN, solid, black and of the thinnest width. "Automation" means that a script gave the program the coordinates; "by hand" means mouse and
coordinate box.

| File | How | What's in it |
|---|---|---|
| empty | automation | nothing |
| objects | by hand | line 1,1 to 4,1. Arc from 3,3 round 2,3 to 1,3. Circle at 6,3, radius 1. Point 1,5. Text "Sample" at 1,6. Ellipse at 6,6, half axes 1.5 and 1. Rectangle 1,7 to 3,8. Open polyline 1,9 2,10 3,9 4,10. Closed polyline 5,9 6,10 7,9 |
| lines | automation | x 1 to 5: types 0 to 4 at y 1, 1.5, 2, 2.5, 3; widths .05 .1 .2 .3 at y 4, 4.5, 5, 5.5; dashed with width .1 at y 6. Upright, y 7 to 9, at x 1 to 4.5 in steps of .5: red, green, blue, yellow, cyan, magenta, grey 128, and 18,52,86 |
| arcs | automation | centre, start, end: 2,2 3,2 2,3. 5,2 5,3 5,1. 2,5 2,4 3,5. 5,5 6,5 5,4. Dotted red 2,8 3,8 1,8. Blue, width .1: 5,8 6,8 4,8. Circles: 7,2 radius .5; 7,5 radius .75, width .1, green 0,128,0; 7,8 radius 1, dash-dot, the same green |
| ellipses | automation | centre, end of one axis, length of the other: 2,2 3.5,2 2,3. 6,2 6,3.5 6.5,2. Tilted: 3,6 4,7 2.5,6.5 |
| points | automation | plus, x, circle, box at 1,1 2,1 3,1 4,1 in the normal size .1, and in red with size .5 at y 3 |
| polylines | automation | open 1,1 2,2 3,1 4,2. Closed 1,3 2,4 3,3 4,4. Rectangles 1,5 to 4,6; blue, width .1, 5,5 to 7,6; dashed red 5,3 to 7,4 |
| text | automation | "Plain" 1,1 System font .1 high. "Half" 1,2 System .5. Then Arial .25: "Arial" 1,3; "Bold red" 1,3.5; "Italic blue" 1,4; "Underline" 1,4.5; "Strikeout" 1,5; "Times" (Times New Roman) 1,5.5; "Angle 30" 1,6; "Angle 90" 4,6; "Orient" 5,6 with orientation 90; "Wide" 1,8 width 2; "Narrow" 1,8.5 width .5 |
| justify | automation | a point and an Arial .25 text at 4,1 to 4,9: top left, top centre, top right, base left, base centre, base right, bottom left, bottom centre, bottom right |
| fills | automation | seven rectangles 1 to 3 across and 1 high, from y 1 in steps of 1.3, and seven closed triangles beside them at x 4 to 6. From the bottom: solid, horizontal, vertical, `\`, `/`, cross, diagonal cross. Rectangles black; triangles red, green, blue, yellow, cyan, magenta, grey |
| layers | automation | MAIN: lines at y 1 and 7. WALLS: red line y 2, circle 2,3 radius .5. PIPES, locked: blue dashed line y 4. NOTES, not printed: text 1,5. HIDDEN, off: line y 6. EMPTY has nothing. NEWNAME was renamed from OLDNAME. Lines go from x 1 to 7 |
| flag.sym | automation | a symbol with base point 1,1: line 1,1 to 1,3, closed triangle 1,3 2,2.5 1,2 filled red, circle 1,1 radius .1. No DXF |
| symbol-plain | automation | flag at 2,1 |
| symbols | automation | flag at 2,1; at 5,1 twice the size; at 3,6 turned 45 degrees; at 6,6 with x scale 1 and y scale 2; at 3,9 mirrored (x scale -1) |
| bitmap | automation | `check.bmp` in 1,1 to 3,3; in 4,1 to 7,2; and unscaled at 1,5 |
| check.bmp | a script | 16 x 16, 24 bit: squares of 4 dots in blue and yellow, with the top left one red |
| dimensions | by hand | rectangle 2,3 to 6,5, line 2,7 to 5,9, circle 6,8 radius .75. Dimensions: horizontal 4.00, vertical 2.00, parallel 3.61, radial 0.75. Leader from 6,5 to 7,6 "Corner". Arial .2, arrows .2 |
| settings | automation | line 1,1 to 5,5. Grid .5 x .25 from .1,.2, shown. Feet and inches to sixteenths. Base point 1.5,2.5. Metric plot scale 2. Page corner at -1,-2. Arrow .2, offset .15, point size .3, text .4 |
| scaletext | automation | plot scale 4: Arial .25 "Scale 4" at 4,4, line 4,3 to 8,3 |
| defaults | automation | each thing set for new objects given its own value: line colour 1,2,3, type 3, width .05; Arial, text colour 4,5,6, height .35, width 1.5, angle 30, orientation 45, top centre; point colour 7,8,9, circle, .25; fill colour 10,11,12, cross; arrow .15; offset .12. Text "Set" at 1,5 |
| gate | by hand | the practice piece, with the grid snap at .25. Two posts 1,2 to 1.5,7 and 6.5,2 to 7,7, hatched `/`. Rails 1.75,2.5 to 6.25,3 and 1.75,5 to 6.25,5.5. Nine bars, .25 wide, 2.25 to 6 high. Arc from 6.25,6.5 round 4,5 to 1.75,6.5. Ground .5,2 to 7.5,2. Two dimensions of 5.00, title. The page is A4 |

The film's engine and wheel, `steam-engine.gc1` and `wheel.sym`, are in `oldcad`'s `tests/data/gammacad`, with pictures of what the program shows for all of these.

- `gate.gc1` was saved after a DXF export, so its texts carry extra DXF records.
- The DXF of `fills` has only the outlines, and that of `bitmap` is empty. The program leaves fills and bitmaps out of DXF.
- `dimensions` and `gate` have our own arrow head, a plain triangle, put in with Modify > Redefine symbol. The program's `D_ARROW` isn't in them.

# Our drawings from PC-Draft-CAD 3.06g

All made by us in the program for testing, nothing copied. No names in them. Coordinates are drawing units, x to the right and **y down**. The scale is 1/16 inch a unit unless said otherwise. The first corner of a drawing's nameless object is taken as 0,0 by the program, so the coordinates in the file are smaller by that much.

Each one is there as:

| File | What it is |
|---|---|
| `NAME.DWG` | the drawing |
| `NAME.LIB` | its objects as a library |
| `NAME.CAV` | CAVE, the program's text form |
| `NAME.WPG` | WordPerfect Graphics, scale 4 |
| `NAME.PLT` | HPGL, paper setting `HPSF-A.CFG`. The best check of what the program itself draws |

`OBJECTS` also has a LaserJet file (`.LJ`) and an Epson one (`.DOT`), and `COST.TXT` is its cost report, made with `OBJCOST.DAT`. `TRI.MAC` is a recorded macro that draws a triangle.

`LAYERS` has three libraries, because a library only gets the current layer: `LAYERS.LIB` for the first, `LAYERS2.LIB` for the hidden one, `LAYERS3.LIB` for the third.

## Plain test drawings

**EMPTY** - nothing. No layers, no objects.

**SHAPES** - one of each kind, first object at 14800,13100:

| Kind | Points |
|---|---|
| line | 14800,13100 to 15000,13200 |
| box | 15100,13100 to 15300,13200 |
| circle | centre 15500,13160, radius 80 |
| circle through 3 points | 15700,13200; 15780,13120; 15860,13200 (kept as centre 15780,13200, radius 80) |
| arc, a quarter | centre 16000,13200, from 16100,13200 to 16000,13100 |
| arc, three quarters | centre 16300,13200, from 16380,13200 to 16300,13100 |
| ellipse | in the box 16500,13100 to 16800,13200 |
| bent curve | 14800,13500 to 15100,13500, pulled to 14900,13400 |
| joined line | 15200,13400; 15300,13500; 15400,13400; 15500,13500 |
| smooth curve | 15600,13400; 15700,13500; 15800,13400; 15900,13500 |
| line and a parallel one | 16000,13400 to 16200,13500, and the copy through 16100,13400 |

**CURVES** - bent curves 14800,14400 to 16600,14400 pulled to 15400,13200, and 14800,14600 to 15600,14600 pulled to 16400,14500. Smooth curves through 7 points (14800,13200; 15000,13600; 15300,13300; 15360,13900; 15900,13700; 16200,13100; 16500,13400), 3 points (14900,13900; 15100,14200; 15200,13900; the program itself shows nothing for it) and 2 points (16500,13700; 16800,13900).

**DBLENDS** - double lines, 64 apart. 16 level ones, 300 long, in 4 rows from 14800,13160, 500 apart across and 200 down: the row is the first end's number (0 to 3), the column the second's. Below, 4 upright ones, 14800,14000 to 14800,14300 and on every 300, with 0,0 1,1 2,2 3,3. One slanting, 16100,14000 to 16400,14300, ends 1,2.

**SLANTS** - slanting double lines, starting at 15000,13500 and every 300, going by (400,100), (300,300), (100,400), (-100,400), (-400,100), (300,-200), with ends 0,1 1,2 2,3 3,0 0,1 1,2.

**STYLES** - left: line styles 1 to 7 as level lines, 14800 to 15600, y 13100 to 13700. Below, a box and a circle in style 2 and an arc in style 3. Right: widths 1, 2, 4, 8, 16, 32 as level lines, 15800 to 16600, y 13100 to 13600, and a box and a circle in width 32.

**TEXT** - every letter and sign from the keyboard in four lines at size 0.8, x 14800, y 13200 to 13500 (the accent grave and the tilde were asked for but didn't arrive). "Half" 0.5, "One" 1, "Three" 3 at y 13700. "Turn" at 0, 45, 90, 180, 270 and -30 degrees at y 14200.

**DIMS** - level dimensions of size 1 and 0.6, an upright one of 0.5, between chosen places. Two slanting lines, 320 by 160, with a level and an upright dimension taken from the line.

**FILLS** - two small objects of ours, `tile` (a cross, 40 x 40) and `ring` (a circle in a box, 40 x 40), and an object `areas` with two areas filled with them: 14800,13400 to 15200,13700, and 15400,13400 to 15810,13690, which isn't a whole number of rings. A box round the first.

**LAYERS** - named `layertst`, scale 0.125. Three layers: `first` with a nameless object (a box), `hidden`, **off**, with `disc` (a circle), and `third` with `slope` (a line and the text "Layer 3"). Saved from view 3, zoomed in. The plots were made from view 1.

**OBJECTS** - `arrow` (3 lines, an arc, the text "Go") placed 6 times: as it is, turned 30, turned 90, size 2, size 0.5 turned -45, size 1.25 turned 180. `mirrored`, a copy of it, mirrored left to right, once.

## Practice pieces

Drawn at hand speed with the mouse.

**SHED** - plan of a small shed, scale 0.125, 120 x 84 inches, lines of width 8: double walls with neat corners, a door, a bench, 4 pots (one object, 4 copies), a path filled with slabs, two dimensions, two texts. The width reads 119.5, because the snap didn't work on the dimension's points. The one in oldcad's test data was drawn again with Alt-S, and reads 120.

**ROSE** - a rosette: one petal (two bent curves and a line) in 8 turned copies, one stamen in 8, two thick circles.

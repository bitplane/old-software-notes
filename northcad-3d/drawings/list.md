# What is in each drawing

All were made for this, by keyboard, in NorthCAD-3D 4.2. Positions are X, Y, Z as the program shows them, with Y away from the viewer. Lines are in the order that they're in the file. Settings that aren't mentioned are the program's defaults: colour 1, background 0, seen from the front, not zoomed.

The program has one kind of object, the straight line, so there are no circles, texts, dimensions, hatches or layers to test. There is one format to save in.

| File | Lines | What |
|---|---|---|
| EMPTY.N3D | 0 | a new drawing, saved at once |
| LINE1.N3D | 1 | 100,200,300 to 1100,-400,700 |
| AXES3.N3D | 3 | from 0,0,0: colour 1 to 1000,0,0, colour 2 to 0,2000,0, colour 3 to 0,0,3000 |
| CUBE12.N3D | 12 | a cube from -500 to 500 each way. See below |
| COLORS16.N3D | 16 | upright lines in colours 0 to 15, from Z -1000 to 1000 at Y 0. Colour n is at X -1500 + 200n. Colour 0 is black on black |
| LIMITS.N3D | 6 | the shortest, the longest and odd numbers. See below |
| PALETTE.N3D | 4 | lines from X -1000 to 1000 at Y 0, with changed palette numbers. See below |
| SETTINGS.N3D | 3 | colour 9: 0,0,0 to 1000,0,0 to 1000,1000,0 to 1000,1000,1000, with every setting changed. See below |
| MOVED.N3D | 1 | drawn from -1000,-1000,-1000 to 1000,1000,1000, then moved 200 right, 200 forward and 200 up. It ends at -800,-1200,-800 to 1200,800,1200 |
| SCALED.N3D | 1 | the same line, then width smaller by .50, length larger by .50 and height smaller by .75. It ends at -500,-1500,-750 to 500,1500,750 |
| ERASED.N3D | 11 | CUBE12 with its 11th line erased, saved over the 12-line file. Has 26 leftover bytes at the end. Seen with rotation 300, tip 20 |
| SHED.N3D | 26 | practice piece: a garden shed with a gable roof. Rotation 30, tip 20 |
| MAST.N3D | 33 | practice piece: a lattice mast. Rotation 30, tip 20 |

**CUBE12.** Colour 6, joined up: -500,-500,-500; 500,-500,-500; 500,500,-500; -500,500,-500; -500,-500,-500; -500,-500,500; 500,-500,500; 500,500,500; -500,500,500; -500,-500,500. Then colour 12, three uprights from Z -500 to 500 at 500,-500, at 500,500 and at -500,500.

**LIMITS.** 1: colour 1, 0,0,0 to 1,0,0. 2: colour 2, 0,0,0 to 0,0,0, with no length. 3: colour 3, 123,-456,789 to -987,654,-321. 4 to 6: colour 5, from -7000 to 7000 along X, then Y, then Z.

**PALETTE.** Colour 1 at Z 0, with its palette number changed from 46 to 47. Colour 2 at Z 500, 54 to 56. Colour 3 at Z 1000, 15 to 12. Colour 8 at Z 1500, 28 to 38. Background 11.

**SETTINGS.** Rotation 30, tip 20, zoom level 4, panned one step right and one up. Axes grid on, small cursor, relative coordinates, Top-Bottom plane, drawing unit 37, move unit 77, scale factor .80.

**SHED.** Colour 1: floor at Z -1000, eaves at Z 500, X from -1000 to 1000, Y from -1500 to 1500, ridge from 0,-1500,1500 to 0,1500,1500. Colour 4: the door in the front wall, 600 wide and 1200 high, and its handle. Colour 6: the window in the right wall, 1000 by 500, with one bar.

**MAST.** Colour 1: square rings of 2000, 1600, 1200, 800 and 400 across, at Z -2400, -1200, 0, 1200 and 2400, then four legs. Colour 6: a zigzag up the front and one down the right side. Colour 14: an aerial from 0,0,2400 to 0,0,2800.

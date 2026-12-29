# Files of ARKEY CAD 1.30

All numbers big-endian (68000); floats are IEEE single.

## NAME.lin and NAME.pln (Save Hidd): the only vector output of the demo
The current 3D view, already projected, as input for HIDDEN.TTP (not run). Only faces turned towards the viewer are written (checked: the reader's drawing of LOWPERS and BOXPERS is the screen's box without its far and bottom edges), clipped to the window. No hidden-line removal yet. Reader: `tools/lin2svg.py`.

`.lin`, 36-byte records, one per line:

| offset | type | meaning |
|---|---|---|
| 0 | u16 | 1 |
| 2 | 6 floats | x, y, dx, dy, z, dz: start point and vector to the end point. x and y in view units (-1..1 across the window's width, y up, about 320 pixels per unit), z is depth (negative). In parallel views z is about -11150, in perspective about -1.0 |
| 26 | 5 s16 | references to planes and neighbouring lines (-32768 = none). Not decoded |

`.pln`, 44-byte records, one per face:

| offset | type | meaning |
|---|---|---|
| 0 | u16 | 1 |
| 2 | 4 floats | a, b, c, d of the plane ax+by+cz+d=0 (seen to fit one face) |
| 18 | 6 floats | bounds: xmin, xmax, ymin, ymax, zmin, zmax (seen on one face, not checked on others) |
| 42 | u16 | face number from 1 |

**Both files end in one extra record that is left-over memory** (starts 17 in `.lin`, 3 in `.pln`). An empty export is that record alone (36 and 44 bytes): this is what a plan view gives. One parallel view of a box wholly inside the window also exported nothing (once, unexplained).

### Checked against a box of known size (`../testdata/KNOWN.*`)
Box 3000 x 2000 mm from the origin, heights 0 to 2500, perspective, default eye (height 1700). 7 lines, 2 faces (the two towards the eye), plus the trailing record. On screen: `column = 320 + 320*x`, `row = 151 - 320*y` (within 2 pixels of the screenshot `KNOWN-screen.png`). So y = 0 is the horizon (eye level), not the middle of the window (row 209). All three upright edges split at y = 0 in the ratio 1700 : 800, as they must:

| line | x, y start | x, y end | edge |
|---|---|---|---|
| 5 | -0.0002, -0.2634 | -0.0002, 0.1240 | nearest upright |
| 6 | -0.2470, -0.2441 | -0.2470, 0.1149 | left upright |
| 7 | 0.1979, -0.2196 | 0.1979, 0.1033 | right upright |

z is a depth that grows more negative with distance (-0.971 near, -0.985 far); it is not linear in mm. The values in mm cannot be got back without the view's settings, which neither file holds. Reading rule: take records of 36 bytes (lines) and 44 bytes (faces), drop the last of each.

## NAME.PI3 (Save Degas)
Standard Degas high resolution: u16 2, 16 palette words, 32000 bytes (640x400, 1 bit). `tools/pi3.py`.

## NAME.LST (Util > Part List): plain text
CR LF, ends with ^Z (0x1A). One line per component code: quantity (`%6.2f`), space, code (7 columns), description (to column 62), unit price and amount (10 columns each, 2 decimals). The last line is the total, right-aligned. Prices and descriptions come from the chosen `.PRD`. Example: `../testdata/OURKIT.lst`.

## NAME.LYR + NAME.ELM (the drawing; the demo opens them, cannot write them)
Not decoded. Seen: `.LYR` is 480 bytes (120 pairs of u16, one per layer; DEFAULT.LYR has 0001 000d in each, MODEL.LYR 0001 0123 in most). `.ELM` holds the elements as binary with float coordinates; DEFAULT.ELM is 104 bytes and starts `00 0a 0f 0e`, MODEL.ELM (2328 bytes) `00 0a 0f 0d`. Libraries are `.DIR` + `.ELM`, product files `.PRD` (text-like records with Dutch item names), `.LST` is a plain text part list, `.PLT` plot files for PLOT.PRG.

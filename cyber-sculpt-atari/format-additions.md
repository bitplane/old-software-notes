# Cyber Sculpt 1.0 files

Big-endian throughout. Read from our own files (`../testdata/`).

## .3D2 (3D models)

The CAD-3D 2.0 format: header of 256 bytes, then the objects. It is described in `programs/cyber-studio-atari/new/notes/format.md`,
and `read3d2.py` there reads every file we saved here with no bytes left over. What is particular to Cyber Sculpt:

- **Units.** A number typed in Cyber Sculpt (cube edge 1000) is the raw 16-bit number in the file (points at +-500); CAD-3D's
  notes and the reader show these divided by 100.
- **Axes.** In the 3D editor's front view (Ft.) screen right = file x and screen up = file z. A move of +320, +320 in that view changed
  x and z by +320 and left y alone. Extrude runs along y (length 1000 = y from -500 to 500); a template's (x, y) become (x, z).
  Spin turns a template round the z axis (the vertical line on screen).
- **Faces** are triangles: three u16 point numbers, a u8 of **edge bits** and a u8 shade.
  Edge bits: **4 = side a-b, 2 = side b-c, 1 = side c-a** is an edge (drawn solid); 0 = construction line. Faces made with the editor's Face
  button have 0; Edge sets bits, Const. clears them (`testdata/fine/TRI`, `TRIEDGE1`, `TRIEDGE3`, `QUADOUT`). Spin and Extrude set 6 and 3
  on the two halves of a four-sided patch and 7 on a cap that is one triangle.
- **Shade.** A new face has 15. The Color box has 15 swatches, 15 at the top and 1 at the bottom (`TRICOL1`, `TRICOL8`).
- **Range.** A typed vertex coordinate may be -5600..5600 ("Parameters out of allowable range!" beyond). Saving an object with a point at
  4800 brings up "This object extends outside CAD-3D's universe!" and Save writes it unchanged; one at 3200 does not.
- **Names** are up to 8 characters, lower case, spaces and punctuation kept (`NAMES`: "Ab 1-x.z").
- **Header.** The first 256 bytes were the same in every file we saved (lights, palette at the program's defaults).
- Editor operations: Delete drops vertices and the faces that used them; Del-Fc drops faces only; 2-Way appends a second copy of each
  face with the opposite winding (12 -> 24 for a cube); Flip reverses the winding in place.
- Loose vertices are saved as points that no face uses (`POINT`, `EXTREME`, `MANY12`); an object with no points at all is saved too (`EMPTY`).
- Hidden is not stored: a hidden vertex (`VERTHIDE`) or an object switched off in Object > View (`OBJHIDE`) is in the file as ever. A killed
  object is gone (`KILLED`).
- Attach joins objects into one, numbering the second one's points after the first's (`ATTACH`). Detach gives the new object its own copies
  of the points (`QUADDET`). Glue of two lines adds two faces (`GLUED`); 1-Line removes the shared point and merges the faces (`ONELINE`).
- Extruding an open two-point line with the caps on gives four faces: the wall twice, facing both ways (`EXLINE`).

## .TMP (2D templates of the Extrude and Spin editors)

| Offset | Size | What |
|---|---|---|
| 0 | 2 | n, number of points |
| 2 | 2n | s16 x of each point |
| 2+2n | 2n | s16 y of each point |
| 2+4n | 2n | u16 per point: 1 = last point of its polygon, else 0 |

Size is 2 + 6n. Same units as the models; x right, y up. A polygon closes by itself (the last edge is not stored; a five-sided Poly has
5 points). A two-point polygon is a single line. BOXLINE's square repeats its first point because it was clicked five times.
Checked: PENTA / PENTAMV differ by exactly +1280, +1280 on every point.

## .CS1 (cross-section definitions, Tools > Sectional > Save)

s16 big-endian words. Checked against ONE.CS1 (28 bytes, two empty sections) and TWOSEC.CS1 (124 bytes, a 4-point and an 8-point outline);
both are read with nothing left over, and TWOSEC was loaded again in the program.

| Words | What |
|---|---|
| 0 | number of sections |
| 1, 2 | Cap Start, Cap End (1 = on; `SEC3.CS1` / `SEC3NC.CS1`) |
| 3 | Length (1000) |
| 4, 5 | 0, 0 (presumably Use Path, Use Keys, both off) |
| then per section | n; x[n]; y[n]; u16 end-of-polygon flag[n] (as in .TMP); key[n] (-1 = none); position along the strip (0..100); 0; 0 |

The program does not check what it is given: a .3D2 file named .CS1 gave a dialog full of rubbish.

## .PTH (3D paths, 3D Path Editor > Save)

s16 big-endian words; n = number of points. After the count, five arrays of n words: x, y, z, flag, scale. Size is 2 + 10n.

- flag: 0 on every point but the current one, which has **10 after [Linear] and 11 after [Spline]** (`PLINEAR.PTH` / `PSPLINE.PTH`).
- scale: **Template Scale % + 80**, per point: 180 = 100%, 140 = 60% (`PSCALE.PTH`, the scale changed with the last point current; the object
  made with it, `PEXSCALE`, narrows towards that end only).
- x, y, z: the path editor's numbers (`PHEIGHT.PTH`: the last point's height set to 35 with the stepper in the Top view).

## Reader

`tools/readsculpt.py FILE.TMP|.PTH|.CS1` lists polygons, path points and sections.

# Cyber Sculpt 1.0 files

Big-endian throughout. Read from our own files (`../testdata/`).

## .3D2 (3D models)

The CAD-3D 2.0 format: header of 256 bytes, then the objects. It is described in `../cyber-studio-atari/format.md`,
and `read3d2.py` there reads every file we saved here with no bytes left over. What is particular to Cyber Sculpt:

- **Units.** A number typed in Cyber Sculpt (cube edge 1000) is the raw 16-bit number in the file (points at +-500); CAD-3D's
  notes and the reader show these divided by 100.
- **Axes.** In the 3D editor's front view (Ft.) screen right = file x and screen up = file z. A move of +320, +320 in that view changed
  x and z by +320 and left y alone. Extrude runs along y (length 1000 = y from -500 to 500); a template's (x, y) become (x, z).
  Spin turns a template round the z axis (the vertical line on screen).
- **Faces** are triangles. A new object has shade byte 15 (white); the editor's Color box changes that byte in each face (15 -> 5 for
  the swatch clicked, cube pair CUBE / CUBECOL).
- **Header.** The first 256 bytes were the same in every file we saved (lights, palette at the program's defaults).
- Editor operations: Delete drops vertices and the faces that used them; Del-Fc drops faces only; 2-Way appends a second copy of each
  face with the opposite winding (12 -> 24 for a cube); Flip reverses the winding in place.
- Loose vertices added with the editor's Vertex operation are saved as points that no face uses (seen in a file that was not kept).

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
| 1, 2 | 1, 1 (Cap Start and Cap End, both on; which is which not tested) |
| 3 | Length (1000) |
| 4, 5 | 0, 0 (presumably Use Path, Use Keys, both off) |
| then per section | n; x[n]; y[n]; u16 end-of-polygon flag[n] (as in .TMP); key[n] (-1 = none); position along the strip (0..100); 0; 0 |

The program does not check what it is given: a .3D2 file named .CS1 gave a dialog full of rubbish.

## .PTH (3D paths, 3D Path Editor > Save)

Checked against ZIG.PTH (loaded again in the program: the same four points) and the samples TUTOR2A/B. s16 big-endian words; n = number of
points. Five arrays of n words follow the count: x, y, z, a flag (0 or 11; 11 on the point that was current when [Spline] was clicked, perhaps
spline divisions) and a value that was 180 in every file (meaning unknown; not "Template Scale %", which showed 100). Size is 2 + 10n.

## Reader

`tools/readsculpt.py FILE.TMP|.PTH|.CS1` lists polygons, path points and sections.

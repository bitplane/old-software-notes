# DynaCADD 2.04.06 (Atari ST) files

Measured on the drawings in [testdata](../testdata/README.md). Reader: [read_dynacadd_atari.py](tools/read_dynacadd_atari.py) (`python3 -I ... FILE.DPT|FILE.PRT|FILE.DEF`; prints JSON). It was run on native files only; its DEF branch is the Amiga one, not tried here. Compare the Amiga notes, `programs/dynacadd-amiga/new/notes/format.md`.

## Native files
`NAME.PRT` (3D) beside `NAME/SHEET.DPT` (2D) and `SHEET.DWG` (settings, 21262 bytes here, Amiga 19704; starts `00 c8`, the size of `CONFIG/SEEDLC.DWG` too; layout not studied). All big-endian, 8-byte IEEE doubles.

`.PRT`/`.DPT`: `DYNACADD2.0` + NULs, records from offset **35** (Amiga: `DYNACADD200`, offset 36), end `ff ff`. Empty file 37 bytes (Amiga 38).

**Coordinates are inches** whatever the drawing units (2 cm is stored 0.7874), as on the Amiga. Angles are radians.

Record = Amiga record with **8 extra bytes of memory left-overs** (they look like two pointers) after the type word:

| Offset | Fixed-size record (22-byte prefix) |
| --- | --- |
| 0 | type (2) |
| 2 | left-overs (8) |
| 10 | type again (1) |
| 11 | layer, colour, style, weight (1 each) |
| 15 | `80 00 01` |
| 18 | 2 bytes, left-overs (junk in modified or generated objects, else 0) |
| 20 | **group number** (2). 0 = none; polygon, hatch, each dimension get 1, 2, 3... |
| 22 | doubles |

The Amiga notes put the group two bytes earlier; on Atari files it is at 20. Worth rechecking on the Amiga files.

| Type | Object | Doubles |
| --- | --- | --- |
| 1 | point | x y |
| 2 | line | x y x y |
| 3 / 4 / 6 | circle / arc / ellipse | cx cy r1 r2 rotation start end |
| 0x0b | solid | 4 x (x y); triangle repeats the third point |
| 0x66 | 3D line | 2 x (x y z), then 128 bytes of view projections |
| 0x67 | 3D circle (`INSERT CIRCLE` in 3D) | same 334-byte record as 0x68 |
| 7 | elliptical arc | as the ellipse, with start and end |
| 0x68 | 3D arc | 11 doubles: centre x y z, radius 1, radius 2, 0, start, end, three rotation angles; then 224 bytes, not studied (record 334 bytes). Seen as the mesh arcs of a revolve: start pi, end 3 pi |
| 0x6f | 3D face | 4 x (x y z) |

Types 9 (B-spline) and 10 (Bezier): type, count (2), 8 left-over bytes, type, 11 attribute bytes, count again (2), then count x (x y). Four control points give count 5; the last pair is not a control point.

Type 8 (text): type, length with NUL (2), 8 left-overs, type, 11 attribute bytes, then from offset 24: x, y, width, height, rotation, slant (6 doubles); 12 zero bytes; font name (10); 4 corners of a box (8 doubles); length (2); text + NUL; one byte per character (`64` = 100) ending in NUL. Total 160 + 2 x length. The Amiga notes describe the block as 15 doubles then the font name; here the name sits at offset 84 of the record.

## Exchange files
- **DEF 3.00**: text, `***:SB:` comment, `Version 300`, `Units` 1 = inches, 6 = cm (Amiga notes: 5 = mm), `Width`, `Height`.
- **DXF**: text, no `$ACADVER`. 2D out: POINT, LINE, CIRCLE, ARC, SOLID, TEXT; ellipse, Bezier and B-spline become POLYLINE (3 for the 3, 124 VERTEX); dimensions and hatch are plain LINE/SOLID/TEXT. 3D out: 3DFACE, LINE.
- **3D2**: binary CAD-3D 2.0 file (`3d 02` first). Contents not studied.
- **GEM** from the plotter's Disk switch: see `new/try.md` (`new/try/SAVET`).

## From the one-of-each set (1 January 2027, `../testdata/fine`)
- 75 drawings; the reader reads every `.DPT` and `.PRT` of them, and every number that was typed comes back (`.PRT` 3D, `.DPT` 2D, inches x 2.54 = cm).
- No polyline: chains, boxes and polygons are single lines (polygons share a group number). Hatch and section are plain lines in a group; dimensions and leaders are lines, solids, circles, arcs and text in a group; an inserted figure is its entities copied, in a new group. No figure name, block or instance record.
- Deleting removes the record (a drawing with its only line deleted is 37 bytes, like an empty one). An empty text stores nothing.
- Pen attributes, prefix bytes 11-14: layer, colour (1 default), style (0 solid), weight (0 default; the third weight is 2).
- Text: width then height in doubles 3 and 4 (inches). Typed text height 10 and width 7 on a cm sheet gave 1 cm and 0.7 cm, so the number box for text sizes took mm here. Font name `OLD_ENGL` for a loaded font.
- FILLET stores the upright line as (2,12)-(2,5) after trimming: an edit can reverse a line's direction.

### SHEET.DWG (21262 bytes), by comparing pairs
| Offset | What |
| --- | --- |
| 0x0A2A | double: drawing units per inch (1 in, 2.54 cm, 25.4 mm) |
| 0x35A4 | name of layer 0, NUL-ended (LAYNAME) |
| 0x48A4 + n | 1 if layer n is on, 0 if off (LAYOFF, layer 5) |

2D DXF export in a running session can hold lines that were deleted or replaced earlier (seen in LINEDEL, LINECP, LINEMV before a fresh start); after a restart the same drawings export cleanly. Every DEF and DXF now in the set agrees with its `.DPT` (count and line ends).

Layer lock: LAYLOCK differs from LINE only in bytes that also change between sessions (0x987, 0x9D7, 0x0A27), so where a lock is stored, if it is, is not known.

## Not tried
Whether Atari and Amiga builds open each other's native files. 3D conics, figures (`.FIG`), 10-byte-float TT build.

## Second session
- A figure (`.FIG`, CREATE DEFFIG) holds the same entity records as `SHEET.DPT`; the reader reads `testdata/figure/SQ.FIG` unchanged.

# Master CAD 1.00 (Atari ST) file format

Worked out from our drawings in `../testdata/`; reader `tools/readobj.py` (reads all of them with 0 bytes left over).

## .OBJ (drawing: Save, Save as, Export to disk)
All big-endian signed 32-bit integers. No magic number, no version, no text, no settings (zoom, units, grid not stored as far as seen).
- `npoints`, `nelements`
- `npoints` x (x, y, z): **1/2000 of a drawing unit** (meters by default). X right, Y "north" in Plan, Z up.
- `nelements` x (first_point, point_count, kind, 0, object_number). File size = 8 + 12*npoints + 20*nelements.

Elements are 3-D faces, not 2-D entities. A line drawn in Plan is stored as a vertical 4-point face:
(x1,y1,up) (x2,y2,up) (x2,y2,down) (x1,y1,down), up/down = the limit planes (default 3 and 0).
So a rectangle is 4 elements and 16 points; points are not shared. Circles and arcs are chords (20 degrees at Spin Step 18);
text is strokes, each extruded like a line (seen: 36 faces for `TEST 123`). `object_number` counts objects from 0.
- kind 0: face from a line in Planes mode.
- kind 1: seen on spun faces (4 points) and on a dimension's flat pieces (2-point lines, 3-point arrow heads), which are not extruded.
The second number after kind was always 0. Object numbers need not start at 0 (a drawing opened and saved again had 1 and 2).
- With CUT off and HI-CONTAIN on, the flat polygon is all there is (HIONLY.OBJ).
- HI-CONTAIN / LOW-CONTAIN add, besides the walls, one flat polygon of kind 1 on that plane, its first point repeated at the end (rectangle: 5 points). HICON.OBJ, ANGLED.OBJ.
- Group gives every element of the selection one new object number (APPEND.OBJ -> GROUP.OBJ: 0 and 1 both become 2).
- Angled planes need nothing special: the points just have different z (ANGLED.OBJ).
- Export to clipboard writes `CLIPB.OBJ`, the same format. Texture: not tested.

## .PI3 (Save Screen > DEGAS format)
Standard uncompressed Degas high-res: 2 bytes resolution (2), 32 bytes palette, 32000 bytes bitmap; 32034 bytes. The status bar is not checked.

## .PRF (Save Screen > MasterCAD print file)
For OUTPUT.PRG. Big-endian words; starts (0, 1, 0, 100, ...) where 100 looks like the zoom, then 2-D line segments. Not decoded further.

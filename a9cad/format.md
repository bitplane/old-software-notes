# A9CAD 2.2.1: files

Ordinary AutoCAD 2000 files (AC1015), DWG and DXF; no other version offered (EMF export is the only other output). The DWG/DXF engine is VectorDraw (strings in a9cad.exe and xdata). No format decoding was done. Reader for the DXF: `tools/dxf_list.py FILE...` (prints entities; for DWG only the version).

Seen in the DXF of our drawings:
- Entities: LINE, CIRCLE, ARC, ELLIPSE, LWPOLYLINE, POINT, TEXT, IMAGE, DIMENSION, HATCH.
- A rectangle is a closed LWPOLYLINE (70=1).
- A filled circle is a CIRCLE and a separate HATCH (pattern SOLID, two arc edges). Application data `VDEXTRAPARAM` (1001) sits on both; the reader above prints it.
- Text typed at (0,0): 10=(0,-0.3079), 11=(0,0), 73=1 (bottom), height 1. text-45-typed-level (45 typed as rotation) has the same groups, no 50, and reopens from DWG level. A text rotated in the property panel has group 50 in degrees (the panel takes radians).
- IMAGE keeps the full path of the picture file (in the image definition).
- Dimensions use style STANDARD with an anonymous block (*D3).
- Files made by drawing nothing are about 64 KB (DWG) and 27 KB (DXF).
- Layer table: 70=0 plain, 1 frozen, 4 locked; 62 colour, 6 linetype; current layer in $CLAYER.
- Exploded dimension: LINE, TEXT, and INSERT of arrowhead blocks.
- Reads, besides its own AC1015: DXF AC1009; DWG AC1002, AC1006, AC1009, AC1012 (one or two files each).
- EMF export: text is one EXTTEXTOUTW record holding glyph numbers.

## From the finer drawings (testdata/fine, 1 January 2027)

DWG: starts `AC1015` at offset 0. It is the bit-packed R2000 layout and was not decoded here; everything below is read from the DXF
saved from the same drawing (`tools/dxf_read.py`, checked over the set with `tools/check_fine.py`). The EMF is a third copy.

### A9CAD's own extra data (application VDEXTRAPARAM)
On a filled shape, its HATCH, and on anything with a Pen Width. Eight groups after `1001 VDEXTRAPARAM`:

| Group | Meaning |
|---|---|
| 1071 | Fill Mode: 0 None, 1 Solid, 2 BDiagonal, 3 Cross, 4 DiagCross, 5 FDiagonal, 6 Horizontal, 7 Vertical |
| 1071 | Fill Color (0 when not set) |
| 1071 | Fill Bk Color (0 when not set) |
| 1040 | 1.0 in every file; meaning unknown |
| 1000, 1000 | empty; unknown |
| 1040 | Pen Width, in drawing units (the only place it is stored) |
| 1040 | 0.0 in every file; unknown |

Fill Bk Color is only here: the HATCH carries no trace of it, although A9CAD paints the shape with it.

### Fills
The shape and a separate HATCH. Solid: 2=SOLID, 70=1, 62 the fill colour. Patterns: 2=_USER, 70=0, 76=0, 52 angle (45 BDiagonal,
135 FDiagonal, 0 Horizontal, 90 Vertical), 78=1 definition line; DiagCross 77=1, 78=2 (53=45 and 135).
**Spacing (41, and 45/46) is not a property of the drawing:** it comes out at about 6 screen pixels at the zoom in force when the
file is saved (0.0583 for a 6 x 4 rectangle filling the view, 0.2427 for the same rectangle in `mix`, where the view is four times wider).

### Active Document Settings changes the current properties
Pressing OK there, even with nothing changed, sets $CECOLOR 0 (BYBLOCK), $CELTYPE "Continuous" and $CELWEIGHT 0. Objects drawn
afterwards carry 62=0, 6=Continuous, 370=0 (`line-after-settings-ok`). A new drawing has 256, ByLayer, -1.
Settings of the Geometry tab: limits in $LIMMIN/$LIMMAX; snap spacing in the VPORT table 14/24, grid spacing 15/25.
Linestyle Scale is $LTSCALE. Point Style "Cross Square" is $PDMODE 34 (a cross with a circle), Point Size $PDSIZE.

### Text
The property panel's Horizontal Justify labels **Center and Right are swapped**: "Center" writes 72=2 (right), "Right" writes 72=1
(centre), and the text is drawn that way. Aligned 72=3, Fit 72=5 (with 41 width factor); both write the second point in 11.
Vertical: Baseline (no 73), Top 73=3, Center 73=2, Bottom 73=1. With bottom justification 10/20 is lowered by about 0.308 x height,
11/21 is the typed point. Text emptied in the property panel is not written at all. A typed Ø was stored as ø (perhaps the
keyboard emulation; accents are otherwise kept).
A text style's group 3 is the full path of the font file on the system that saved it (here Wine's Liberation Sans), not a font name
as typed in the editor.

### Blocks
Edit > Paste inserts the copied objects as a block `VDRAWCLIP<number>` (the number looks like Unix time) with one INSERT at the
point clicked. Block coordinates are relative to the lower left of the copied objects. Rotate writes 50, Scale 41/42/43, Mirror
42=-1 with 50=180. Pasting a selection that contains such an INSERT nests the blocks. Explode turns it back into plain objects.
Other blocks that appear: `*D<n>` per dimension, `VDDIM_DEFAULT` (arrowhead), `VDDIM_NONE`.

### Dimensions
Style changes are in the STANDARD record: arrow size 41, text height 140, decimal precision 271, tolerance on 71=1.
The DIMENSION itself is the same for all of them: 13/23 and 14/24 the picked points, 42 the measured length.

Pen Width of a LWPOLYLINE is written (VDEXTRAPARAM) but A9CAD shows 0 after reopening; that of a LINE is restored.

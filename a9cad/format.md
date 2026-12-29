# A9CAD 2.2.1: files

Ordinary AutoCAD 2000 files (AC1015), DWG and DXF; no other version offered. The DWG/DXF engine is VectorDraw (strings in a9cad.exe and xdata). No format decoding was done. Reader for the DXF: `tools/dxf_list.py FILE...` (prints entities; for DWG only the version).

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

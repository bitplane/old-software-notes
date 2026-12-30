# VersaCAD Macintosh 2.1: heights and 3D files

## Heights in the 2D drawing (not in format.md before)
IEEE **float32**, big-endian, unlike the doubles of the geometry.
- Object record (128 bytes): 0x14 = Z oben (top), 0x18 = Z unten (bottom). Checked: 20/0, 40/0, 20/10.
- Default attributes, file offset 0x212 = Z top (changed to 20, 30, 20 as set); 0x216 is presumably Z bottom.
- Record type 0x30 is used for circle, ellipse, arc and polygon alike (byte 0x4E); told apart by fields not decoded.

## .3D files (`3D  `/`VC3D`)
Data fork: **plain text**, HOOPS Metafile ("`;; HMF V1.0 TEXT`" first line), CR line ends, nested parentheses.
Resource fork: 352 bytes, not looked at.
- Head: `(Window ...)`, `(Driver_Options "...,title=NAME")`, `(Heuristics ...)`, `(Metafile "read, name='FILE' ...")`.
- `(Front (...))` holds view segments "vauxilary" (the free camera), "vfront", "vtop", "vrside", each with
  `(Camera (position) (target) (up) width height "Orthographic")`, `(Window ...)`, `(Visibility ...)`, colours,
  `(Distant_Light ...)`, and `(Include_Segment "/include library/object")`.
- The geometry is in that object segment: `(Segment "DRAWING" (Segment "segNNN" (Color_By_Value "Face" "RGB" r g b)
  (Polygon ((x y z) (x y z) ...)) ...`. NNN is the VersaCAD colour number (seen: 255). Coordinates are the drawing's
  own. A box is 6 polygons: top, bottom, four sides. Segments of earlier drawings stay, empty.
- Reader: `tools/read_3d.py`.

## Exports from the 3D program
- 2D File: an ordinary `2D  `/`VCAD` drawing of line objects (`read_vcad.py` reads it). From the box: 28 lines,
  in a 0..10 page-like scale: the first ones frame the page; the count fits 4 frame lines + 4 edges x 6 faces.
- EPSF: "%!PS-Adobe-2.0 EPSF-2.0", "%%Creator: Hoops Graphics Software", the fixed date "May 18, 1957", a page
  frame and stroked paths for the faces (`NP x y MT ... LT ... SK`).

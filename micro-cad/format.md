# MicroCAD 2.0 diagram files (DIAGRAM#.nnn)

Source: section 8 of MICROCAD.DOC, checked against 17 files in `../testdata/`. Reader: `tools/microcad.py`.
Little-endian 16-bit words. Three segments, back to back.

1. **View segment**, 46 bytes. Word 0 = 0x002E. 1 current object offset; 2-4 diagram shift X, Y, Z;
   5 units (high byte: 0 off, 1 integer, 2 tenths, 3 ft-in, 4 16ths) / projection (low: 0 persp, 1 ortho, 2 iso);
   6 year (full, e.g. 0x07EA); 7 day (low byte), month (high); 8 hour (low), minute (high);
   9 mix(1)/overlay(0) mode (high) / file type 02 (low); 10-12 view tilt, spin, roll; 13 distance / zoom;
   14 axis lines (high) / axis windows (low); 15-22 palette registers.
2. **Object segment**: size word, 22-byte records, one byte 0xFF. Size = 2 + 22n + 1.
3. **Text segment**: size word (counts itself), then NUL-terminated strings. Empty = `02 00` (+ nothing).

Record (11 words): type (low) / group (high); Y0, X0, Z0, Y1, X1, Z1 (signed); mode word; tilt, roll, spin (signed).

- Types: 2 line, 3 ellipse/circle, 4 rectangle/square, 6 text, 8 3D box, 0x1C user colour, 0x1F user fill pattern,
  bit 7 set = erased (seen: 0x82). Type 1 (point) is in the manual; no way to draw one was found.
- Coordinates are screen pixels at 1:1, Y down, origin top-left of the 640x480 screen. The centre (origin of the
  status line and of DXF) is (352, 240).
- Line, rectangle: the two ends / opposite corners in the order dragged. Circle, ellipse: two opposite corners of
  the enclosing box (centre = midpoint). Box: two opposite corners; depth = width, centred on Z = 0 as drawn.
- Text: X0, Y0 = left and (click Y - 7); word 7 (Z1) is the offset of the string in the text pool.
- Mode word, low byte: low nibble colour 0-3, high nibble slice (1 top, 2 bottom, 3 right, 4 left, 5 UR, 6 LR,
  7 LL, 8 UL; on other objects 8 = dimensions off). High byte: line type 01 dashed, 03 hidden, 05 center,
  07 phantom, 09 dotted, 0B dash-dot, 0D border, 0F divide (text: 01 = 8x14 font); 40 / 80 arrow heads;
  02 outline, 04 solid fill / reversed pattern, x0/x8 pattern number.
- Rotations are **not reduced modulo 360**: a box held spinning has spin = -987 (DIAGRAM#.017).
- Colour record: DAC number, red, green, blue (0-63). Pattern record: pattern number, 4 words = 8 rows of dots.
- Dimensions are not objects; only the units byte and the per-object "off" bit are stored.
- No names or paths in the file; the date and time of saving are.

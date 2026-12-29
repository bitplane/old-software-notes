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

## Additions from the one-thing pairs (`../testdata/fine/`, its own numbering; 29 December 2026)

Offsets are from the start of the file. The object list starts at 0x30; record *i* (from 0) is at 0x30 + 22i.
Record words: +0 type, +1 group, +2 Y0, +4 X0, +6 Z0, +8 Y1, +10 X1, +12 Z1, +14 colour|slice, +15 mode,
+16 tilt, +18 roll, +20 spin. A one-object file without text is 73 bytes.

**View segment**
- 0x02 current object: byte offset of its record within the list, 22i (061: 22; 065: 66).
- 0x04, 0x06, 0x08 diagram shift: stored = -(movement). Moved 50 right, 30 down gave -51, -30, objects unchanged
  (070). Screen position = stored coordinate - shift; the DXF has it applied.
- 0x0A projection 0 persp, 1 ortho, 2 iso (038, 051, 052). 0x0B units 0 off, 1 integer, 2 tenths, 3 ft-in,
  4 16ths (028, 039-042). One pixel is 1 (integer), 0.1 (tenths), 1 inch (ft-in), 1/16 (16ths).
- 0x13 mix (1, the start-up state) / overlay (0) (028, 049).
- 0x14, 0x16, 0x18 **view** tilt, spin, roll (057, 056, 058). Note the order: objects store tilt, **roll, spin**
  (054, 055, 053). Both orders are as in the manual; now seen.
- 0x1A zoom exponent, signed: -1 = x2 in, +1 = x1/2 (046, 047). Coordinates and DXF are not scaled.
- 0x1B distance exponent: 0 normal, 15 after Perspective Min-Max (048).
- 0x1C axis windows (044), 0x1D axis lines (045).
- 0x1E-0x2D: the 16 attribute palette registers. Values are 6-bit EGA-style colour numbers (rgbRGB). Each drawing
  colour is one bit plane: register 1 = colour 0, 2 = colour 1, 4 = colour 2, 8 = colour 3, register 0 =
  background. The other registers hold the mixes (mix mode), or the colour of the highest plane set (overlay mode,
  049: `18 1b 12 12 24 24 24 24 26 26 26 26 26 26 26 3f`). Start-up:
  `18 1b 12 09 24 3f 36 2d 26 3d 34 2f 02 19 10 3f`. Dark grey background: register 0 = 0x38 (050). Colour 1
  redefined to red: register 2 = 0x24, mixes change too (079). No 0x1C record was written for this pick.
- The grid and the current colour, line type and font are not in the view words.

**Object records**
- Line type, byte +15: 00 solid, 01, 03, 05, 07, 09, 0B, 0D, 0F = dashed ... divide, all eight seen (002-009).
  Arrows 0x40 right/top, 0x80 left/bottom, 0xC0 both (011-013, 015). A rectangle takes 01 (076); on a circle the
  Line Types icon stored nothing (077).
- Fill, byte +15 of rectangles, circles: 0x04 solid (029, 035), 0x02 outline (030), pattern number n in bits 3-7
  (n*8: 0x08, 0x10 in 031, 032). With a pattern, 0x04 means reversed (034, 081) and 0x02 adds an outline (033:
  0x0A). The gallery is 32 pairs (normal, reversed) in reading order: cell k (0-63) gives pattern (k//2+1) mod 32,
  plus 0x04 for odd k; checked with cells 48, 49 (0xC8, 0xCC). The last pair being "none / solid" is inferred.
- Slice (high nibble of byte +14): 1-8 = top, bottom, right, left, UR, LR, LL, UL, all seen (020-027). A filled
  arc keeps both (078). Value 8 on a rectangle = its dimensions are off (043).
- Group number, byte +1: 1, then 2 (083). Using Find again and holding right on further objects adds them to the
  same group (065); to start a second one, left-click a non-member first (083).
- Text: +12 is the offset into the pool; X1, Y1 are 0. Erased text stays in the pool (062). Font bit: +15 = 01 (060).
- Erased: bit 7 of the type byte; the record stays (062, 072).
- Z: moving an object towards the viewer makes Z negative (069: -80).
- Coordinates are signed and may be off screen (068). Zero width is possible (075).
- Grid snap is to a 10-pixel grid through the centre (352,240), not through the corner (074).
- Fill pattern record (type 0x1F): +2 pattern number as in the mode byte, +4..+11 eight row bytes, top row first,
  bit 7 = leftmost dot (082: `90 80 80 80 80 80 80 80`). It is stored after the object it was made beside.

**DXF export** (2-D, the normal case): x = X - shift - 352, y = 240 - (Y - shift). Colour n is layer `COLOR(n+1)`.
Line types DASHED, HIDDEN, CENTER, PHANTOM, DOT, DASHDOT, BORDER, DIVIDE. Arrows are extra LINEs (3 for one head
on a line, 5 for two, in all). Rectangle = 4 LINE, filled or patterned = SOLID (the pattern itself is lost);
circle = CIRCLE, arc = ARC, ellipse = POLYLINE; box = 12 LINE; dimensions = TEXT; groups = BLOCK `GROUPn` +
INSERT; erased objects are left out. Text: x one pixel left of the stored X, y = stored top + 7, height 7 (5x7)
or 10 (8x14). Perspective is applied (069 comes out about 4% larger). With axis windows on (044) the export is
3-D (POLYLINE).

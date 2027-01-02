# Campus CAD 1.2a files (.CAD, .PLT, .PLO)

Same framing as Campus Draft (`programs/campus-draft-atari/new/notes/format.md` has the field tables), checked here on our own files with `tools/read_cad.py`. Big-endian; numbers are Motorola fast floating point (24-bit mantissa, sign bit, exponent biased by 64); mm, y up, angles in degrees counterclockwise.

**Difference from Campus Draft:** the word at offset 8 is **120** (`0078`) in a .CAD made by this program (Campus Draft writes 101). The Campus Draft reader also rejects the `.CAD` extension.

- Header 24 bytes: 0, 16, word 120, 0, FFP 1.0 (scale 1:1 drawing; other scales not tried), sheet width, height (A5 landscape 210 x 148).
- Then one block per layer: 40-byte header (tag 30, state 0 hidden / 1 visible / 2 active, 40, 0, u32 byte count of records, u32 layer number, its origin on the sheet x y, 8 zero bytes, sheet width and height in layer 1, its scale), then the records. A one-line drawing is 84 bytes.
- Record: type, sub (1), length, attribute = pen*8 + line type. Menu order Ocup, M_larg, M_P, S_2_P, M_cort, Punto; default pen 3.

| Type | Len | What | Seen in |
|---|---|---|---|
| 2 | 20 | line x1 y1 x2 y2 | ONE, SHAPES |
| 3 | 32 | arc/circle: centre, start point, 2 zero words, signed sweep (+360 full; + counterclockwise, - clockwise) | CIRCLES, TANG |
| 10 | 24 | hatch group header: u32 byte count of the stroke lines that follow, FFP box x1 y1 x2 y2; attribute 0 | HATCH |
| 12 | var | text: point, angle, height, u16 slant (90 upright, 75 Cursiva), u16 underline 0/1, NUL string | TEXT, TEXTUL |
| 13 | 80 | linear dimension (pen 2) | DIMS |
| 14 | 84 | angle dimension | DIMS |
| 17 | 48 | radius dimension | DIMS |
| 20 | 38 | symbol header (sub 2 = fixed): u32 byte count of the member records that follow, FFP box x1 y1 x2 y2, NUL name (`ELE`), more box values | SYMB, SYMB3 |

- Rectangle, triangle, polygon, parallel, perpendicular, tangent, chamfer: plain type 2 lines. Fillet: a type 3 arc plus the shortened lines.
- Hatching: the copied contour is kept as **layer 0, state hidden**, ahead of layer 1.
- Text justification is not stored: `Centro`/`Dcha` shift the stored start point (a click at x=160 gave 140.6 for "Centre", 126.6 for "Right", 7 mm high).
- The menu height "2.5 mm" was stored as height 2.0 for the default text (ABCabc123 in TEXT, the first one placed, no height chosen). 7.0 is stored as 7.0. Check before writing about it.
- A mouse point is not rounded: it is the pixel position (50.02, 90.118).
- `.PLT` (Ficha > Plotdatei): same header with word 99 at offset 8 (seen in the save test's PRUEBA.PLT), records from offset 24, no layer headers. HATCH.PLT is 264 bytes for the 448-byte HATCH.CAD (4 edges + strokes).
- `.PLO`: plain HP-GL, written by the `HPGL Spooler` desk accessory from a .PLT.

- Dimension records end in NUL-terminated strings, word-aligned (padding bytes are leftovers): the number, then after `Modi` the upper and lower tolerance. The record grew from 80 to 86 bytes for `100`, `+1`, `-2` (TOLA/TOLB).
- `Modi` and move tools rewrite a changed record at the end of its layer, so record order is not drawing order.
- `.SYM` (symbol library): empty on creation; 84 bytes with one one-line symbol (`testdata/OURS.SYM`). Not decoded.
- `.PLT` of HATCH is complete: the 4 edges and all 8 strokes; HATCH.PLO has the same 12 strokes in plotter units (40 per mm), pen 3, and ends `SP 0;PU0,0;`.

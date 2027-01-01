# Richpeace V8 files: what is known (from our test files; much is still not decoded)

Reader: `tools/dgsread.py FILE` (style fields, size table, measurements, texts, piece name, point records).
Check against the typed numbers: `tools/check-fine.py ../testdata/fine`.

## General
- `.dgs` magic `45 47 50 52 70` ("EGPRp"), little-endian. u32 100 at 0x0c. No names, paths or dates of ours in the test files.
- **Strings are MFC CStrings:** a length byte then the text; length byte `ff` means a u16 length follows (71-text-long, 395
  characters: `ff 8b 01`). The text is in the Windows ANSI code page, GBK here (70-text-chinese; é and ü are GBK pairs too).
  Typed on an English code page, characters outside it are stored as `?`.
- **Lengths are int32 in units of 0.001 cm, x to the right, y downward, whatever unit the program is set to.** 105-107: 10 x 5
  typed in inch gives 25400 x 12700, 100 x 50 in mm gives 10000 x 5000, 10 x 5 in Chinese cun gives 33333 x 16667. No unit is
  stored that we could see. Negative coordinates are plain signed values (55). 5000 cm (53) and 0.05 cm (54) are stored as is.
- Records shift with the length of the size names (a new file has `M` or `基码` depending on what was open before), so find
  blocks by their magics, not by absolute offset.

## Order of a .dgs file
1. 0x10: five CStrings (style information, File > Pattern > Style info). 75-style-info stores what was typed in the boxes
   Name=TOP-01, Comment=STYLE NOTE, Customer=ACME, Order=ORDER 7 in the order: Order, Name, Customer, Comment, (empty).
2. `ff ff ff 00` and preview polylines (the picture in the Open dialog; not in cm). Colour of the drawn line is here as a
   COLORREF (r g b 0): 104-line-green changes 0x73.. (and 0x8f, 0xab) to `00 ff 00`.
3. **Size table:** u32 number of sizes, then per size: CString name, COLORREF (4 bytes), u8 shown (0 = unticked, 95), u32, u32.
   Then u32 index of the base size (93: 2 = M; 94: 0 = XS).
4. `ea 91 54 a9`, u32 number of measurements, per measurement: CString name, one int32 per size (cm*1000), int32 0
   (93: WAIST 64000 68000 72000 76000 80000).
5. A Windows LOGFONT with face name `SimSun` (default text font).
6. `a5 5a 58 a8`, then the drawn objects (lines, points, texts).
7. `a5 5a 5a a5`, u32 number of pieces, then the pieces. A piece starts: CString name, comment, code (74: `FRONT`,
   `TEST COMMENT`, `C-17`); further on max slant angle as a double (5.0), cut waste as int32 3000 (typed 3), u32 number of
   materials, CString material (`SHELL`).

## Objects
- Point record: int32 x, int32 y, 8 zero bytes, int32 1..3 (2 on a line's second end). A piece outline stores each side's two ends.
- Line attributes, counted from the `a5 5a 58 a8` magic in a one-line file: **line type u32 at +80** (0 solid, 1 dashed, 2 dotted,
  3 dash-dot; 100, 109, 101, 102), **width at +84** (1, or 2 for the thick line, 103). `11-line-dashed.dgs` of the first set holds
  type 2, the same as 101-line-dotted.
- **Text:** ..., u32 0, u32 1, int32 x, int32 y, CString text, then a LOGFONT as stored by Windows but with lengths in cm*1000:
  int32 height (negative; 2 cm = -2000), width, escapement (tenths of a degree, 45 deg = 450), orientation, weight (400),
  u8 italic, underline, strikeout, charset (134 = GB2312, 0 = ANSI), out precision, clip precision, quality, pitch; CString face.
  Lines of a multi-line text are separated by `0d 0a`.
- **Drill:** u32 operation (0 as drill, 1 only draw, 2 M43) directly followed by u32 radius (cm*1000; 250 = 0.25 cm). Stored twice.
  (78-81: they differ only in these.)
- **Notch:** u32 depth and u32 width (500, 350 by default; 1000, 700 in 82) and, 12 bytes before the depth, u32 type (1; 2 in 83).
  The angle (84) changes a further field after them and the notch's computed points; not decoded.

## .mkr (marker file)
- Magic "RPMF", then an "EGPRp" block. It holds the pattern file's full path, file name, "Load Time", "Modified Time",
  "File Length" and "FileID" as readable text, so a marker carries the folder the pattern was loaded from.

## ASTM export: .dxf + .rul
- ASCII DXF (HEADER, BLOCKS with one block per piece, e.g. PANEL_M1), ASTM/D13Proposal 1 Version D 6673-04.
- Text: Piece Name (written as `Piece1`, not the name typed), Sample Size, Creation Date/Time, "Author: RICHPEACE TECHNOLOGY", Units: METRIC.
- Coordinates are millimetres. The .rul holds "PRODUCT: DESGIN" (sic), VERSION: V8.0, SIZE LIST, SAMPLE SIZE, and per-point
  "RULE: DELTA n" triples (S, M, L), e.g. `-10.00, 0.00  0.00, 0.00  10.00, 0.00` for a 1 cm grade.

## Not decoded
The count after `a5 5a 58 a8`, most of the object headers, the piece's outline/seam records, darts, pleats, quilting, sew
lines, grainline, notch angle.

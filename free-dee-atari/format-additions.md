# Free_Dee files (no header, no version number)
Worked out from the drawings in `../testdata/` and `../testdata/fine/`. Reader: `tools/read_freedee.py` (.ASC, .DEE, .CML, .GEM).

## .ASC (text)
- CR LF lines `X DEPTH HEIGHT FLAG` (`%.10lg %.10lg %.10lg %d`). DEPTH is the program's "Z", HEIGHT its "Y".
- FLAG 0 = move, anything else = line from the previous point. The program writes 0 and 1; typed 2, -1 and 7 were drawn as lines and written back unchanged.
- Very small values are written with an exponent (`1e-08`), and `1.5e2`, `1e-3` are read. Words after the four numbers are skipped.
- A number with a leading `+` ends the reading: that line and everything after it is lost (`+120 50.250 0090 1`). The last line needs no CR LF.
- An empty model is a file of 0 bytes, which loads as an empty drawing.

## .DEE (binary)
- 26-byte records: three big-endian IEEE doubles (offsets 0, 8, 16: X, depth, height), then a big-endian **signed** 16-bit flag (offset 24; -1 is FFFF).
- 52 ASC/DEE pairs agree to 5e-11 (the text form has 10 significant digits).
- An empty model is 0 bytes. **Loading a 0-byte .DEE crashes the program** (Bus error, EmuTOS 1.4).

## .CML (command list)
- Big-endian 16-bit words. Word 0 (offset 0) = repeat count offered on load = number typed when saving + 1 (1 → 2, 5 → 6, 0 → 1).
- Then one GEM key code per keystroke (scan code in the high byte, character in the low byte), up to the closing `i` (1769).
- One more word after the `i` with no meaning found (0F90, 0160, 0001 in different files).
- Codes seen: Right 4D00, Up 4800, Left 4B00, Down 5000, Insert 5200, Clr Home 4700, a 1E61, o 186F, y 1579, r 1372, t 1474, x 2D78, c 2E63,
  m 326D, e 1265, l 266C, p 1970, . 342E, , 332C, ] 1B5D, [ 1A5B, ' 2827, ; 273B, f1 3B00, f3 3D00, f4 3E00, f5 3F00, f9 4300, f10 4400.

## .GEM (File > Metafile, needs GDOS and a metafile driver, device 31)
- GEM VDI metafile, little-endian 16-bit words. Header: -1, header length in words (24), version 100, ...; words 6, 7 = 2291, 1175 (the window).
- Records: opcode, number of points, number of integers, sub-opcode, points, integers; the file ends with -1. Lines are opcode 6 with sub-opcode 99 here,
  each between escapes 5/80 and 5/81.
- x = across × 2291/360, y = 1175 − up × 2291/360, for the starting window and zoom, to within 3 units. "Across" and "up" are X and depth in Plan,
  X and height in Elevation, depth and height in Lateral Elevation. Perspective views are exported as projected lines.
- Coordinates are signed 16-bit and **wrap round** for points far outside the window (`line-large`).
- Large file: one 2-point polyline for each point followed by a joined point, and a 1-point polyline for each point that isn't, in point order.
  Small file: each run of joined points is one polyline.
- Paper "Sideways" gave a byte-identical file.

## Not saved
Cursor, centre, view, variables, block marks, paper size (`line-x` and `line-x-settings-changed` are byte-identical in .ASC and .DEE).

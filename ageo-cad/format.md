# AGeo-CAD 0.78b files (worked out from our own saves; reader: tools/taq.py)

## .Taq (project)
Text lines ending LF, then one binary record per object (point, marker, drill hole): 44 bytes, followed by a tail for
markers and drill holes. Line 13 counts the records. No end marker.

| line (from 0) | value in `main.Taq` | meaning |
|---|---|---|
| 0 | ` AGeo-CAD v0.78 B` | version (leading space). The shipped ENCOSTA.TAQ says v0.77 |
| 2 | empty | background image path (inferred: ENCOSTA.TAQ has an `.iff` path here) |
| 6, 7, 8 | `UNKNOWN`, `UNKNOWN`, empty | Place (seen by changing it), Survey by, Comment (order from the Project window) |
| 11 | 50 | "Taq.pts." maximum (matches the window) |
| 13 | 25 | number of records: points + markers + drill holes (25, 24 after erasing one, 7, 2; 6 = 5 points + 1 marker) |
| 14, 15 | 30, 40 | Rows, Cols of the grid (seen by changing to 15, 20) |
| 17 | 200 | Max Height |
| 20, 22 | 400, 300 | Dist. X, Dist. Y |
| 1, 3, 4, 5, 9, 10, 12, 16, 18, 19, 21, 23 | 0,1,1,1,1,1,0,10,0,0,0,0 | not identified (zeros probably include Min Height, Begin X/Y; 10 perhaps N Groups) |

Record (big-endian): byte 0 = `FF` (point, drill hole) or `00` (marker), byte 1 = 0; bytes 2-5 X, 6-9 Y, 10-13 Z as 16.16 fixed point (only whole
numbers were seen, so the fraction is inferred); bytes 14-35 zero in plain points (also in ENCOSTA's first records);
36-39 and 40-43 are the next and previous record's **memory addresses** (0 at the ends). They differ from save to
save, so compare files by the decoded points, not by bytes. Order is the order of the program's list (not always
the order of entry). **Groups are not in the file**: `seven-points.Taq` was made with two named groups.

### Markers and drill holes (`markers.Taq`, `drill-hole.Taq`, `markers-drill.Taq`; all saved and reloaded)
- **Marker:** byte 0 = `00`; bytes 20-23 a memory address (of the name); Z = 0. After the 44 bytes come 34 bytes: the
  name, NUL, padding (spaces, zeros). Record + name = 78 bytes.
- **Drill hole:** byte 0 = `FF`, Z = 0, bytes 24-27 a memory address (non-zero marks it). After the 44 bytes comes the
  log, 184 bytes with one sample. In the log: offset 4 the number 100 (meaning unknown), 8 an address, 26 the hole's
  name (`S-00`), 56 the sample's depth in cm (32-bit, 150), 60 its description (`Sand`), space padded. Probably 60
  bytes of hole data and 124 per sample, **inferred from one hole with one sample**.

## .bin (Export > Binary Array)
Rows x Cols signed 32-bit big-endian whole numbers, no header. Row by row, row 0 = Y 0, column 0 = X 0.
Cell size = Dist / Cols (10 m at 40x30, 20 m at 20x15).

## .asc (Export > Ascii Array): the export is faulty
Comma-separated decimals, LF after each line. Only Rows-10 lines of Cols values. Line k holds grid row 11+k,
columns 1 .. Cols-1, then `0`; the last line is all zeros. So grid rows 0-10 and column 0 are missing.
Seen on 40x30 (20 lines) and 20x15 (5 lines); values agree with the .bin to within its whole-number cut.

## Others
- Colour Ilbm: IFF ILBM, Cols x Rows pixels, 8 planes (40x30 for `main`).
- Vista DEM: starts `Vista DEM File`, `UNKNOWN` at 0x20; only 2048 header bytes were written before the crash.
- Theme chart Save IFF: a screen-size IFF picture (328516 bytes).

## PostScript (Project > Print)
`Ram:Ageo-CAD.eps`. The one file got (`../testdata/print-empty-project.eps`, 160 bytes, empty new project):
`%!PS-Adobe-2.0`, `%%BoundingBox: 0 0 400 300`, `%%Creator`, `%%Title: <project title>`, one page holding only
`0.1 0.1 scale`, `%%Trailer`, `%%Eof`. A Print from the menu with points loaded left no file.

## Binary import
Does not read back what Binary Export writes: see explored.md, "Import Binary Array".

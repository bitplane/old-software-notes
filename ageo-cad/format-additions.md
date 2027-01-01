# AGeo-CAD 0.78b files (worked out from our own saves; reader: tools/taq.py)

## .Taq (project)
Text lines ending LF (24 of them, counted from 0), then binary, big-endian. No end marker. Checked against 65 files in
`../testdata/fine/` (each line below was changed on its own).

| line | file offset | meaning |
|---|---|---|
| 0 | 0 | ` AGeo-CAD v0.78 B` (leading space; the shipped ENCOSTA.TAQ says v0.77) |
| 1 | | `-1` with a background picture (Import > Ilbm Map), else `0` |
| 2 | | path of the background picture. Left over after New: only line 1 says whether it is used |
| 3 | | Scale 1: as text (`1`, `1.5`, `500`, `.0005`) |
| 6, 7, 8 | | Place, Survey by, Comment (73 characters kept) |
| 9 | | Units: 1 Mts, 2 Cmts |
| 10 | | Show: 1 Heights, 2 and 3 the next two settings of the cycle |
| 11 | | Taq.pts. (maximum) |
| 13 | | number of records: points + markers + drill holes |
| 14, 15 | | Rows, Cols |
| 17, 18 | | Max Height, Min Height |
| 19, 21 | | Begin X, Begin Y (may be negative) |
| 20, 22 | | Dist. X, Dist. Y |
| 4, 5, 12, 16, 23 | | 1, 1, 0, 10, 0 in every file: not identified (16 is not Grid Div.) |

**Record, 44 bytes:** 0 `FF` (point, drill hole) or `00` (marker); 1 `00`; 2-5 X, 6-9 Y, 10-13 Z, signed 16.16
(20.5 = `00 14 80 00`, -5 = `FF FB 00 00`). X, Y are **relative to Begin X/Y** and before Scale. 14-35 zero in a
point; a marker has an address in 20-23, a drill hole in 24-27. 36-39, 40-43 next and previous record's address (0 at
the ends). Records are in the program's list order (order of entry here).
**A file with 0 records still has 44 bytes** after the header: zeros after a fresh start, else a stale record.

**Marker:** after the record, 34 bytes: name (12 characters at most) NUL, spaces up to byte 15, then 18 zero bytes.

**Drill hole:** after the record (its Z is the ground height), the log: 58 bytes, then 126 bytes per sample.
- Log header: 0-1 ground height, signed whole part; 4-5 thousandths (500 = .5); 6-7 the number 100 (unknown);
  10-13 address of the first sample (0 = none); 26-57 hole name, NUL, spaces.
- Sample: 0-1 depth in cm (u16); 2-62 description (NUL, spaces); 63-121 a second text, spaces here; 122-125 address
  of the next sample (0 = last). Number of samples = follow these addresses until 0.
- Sample type (Solo/Rocha), weathering W1-W5 and fracturing F1-F5 are **not stored**.

Not stored either: item colours, zoom, screen grid, Grid Div., groups, the height grid.

## .bin (Export > Binary Array)
Rows x Cols signed 32-bit big-endian whole numbers, no header. Row by row, row 0 = Y 0, column 0 = X 0.
Cell size = Dist / Cols (10 m at 40x30, 20 m at 20x15). The first four cells of row 0 can hold nonsense
(`point-base.bin`: 200, 200, 161, 74 where every other cell is 20).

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

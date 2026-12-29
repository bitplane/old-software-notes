# AI-CAD 1.13 files (from files the program wrote; reader: tools/aicad_read.py)

## NAME.XYZ, the survey (ファイル処理 → 登録)
Plain text, Shift-JIS, CR LF. No header beyond the point count.
- line 1: number of points, `%4d` (`   3`). An empty survey is 6 bytes, `   0` CR LF.
- one line per point, 58 bytes: name 12 bytes space-padded; X `%16.7f`; Y `%16.7f`; Z `%14.7f`.
- Point number = line order. X is the north coordinate, Y the east one (Japanese survey convention; seen in the plot: Y runs right, X up).
- No lines, areas, layers or settings are stored.

## NAME.ATZ, PE-CAD data (補助機能 → PE-CAD変換)
Comma-separated text, CR LF. Seen from one export (2 points, centre X=110 Y=250, A1, 1/500, tilt 0, no heights):
- `0,1,   500,2`: header; third field = scale denominator. Others unexplained (the last may be the paper size).
- `1,x1,y1,x2,y2,4,0,0.000`: line (here the 100 m grid).
- `2,x,y,  5.000,0.000,360.000,3,0,0.000`: circle (point mark): centre, radius, start and end angle.
- `4,x,y,0.000,500.000,625.000,0.000,0.000,5,0,12,"P1          "`: text: position, (angle, size fields: inferred), length 12, name.
- Coordinates are ground millimetres from the sheet's lower left corner:
  `x = (Y - Yc)*1000 + 421*scale`, `y = (X - Xc)*1000 + 297*scale` for A1 (checked on both points and the grid).
  Name text sits 250 below its mark. A0, A2, tilt and 標高 (heights) not tried.

## Other files in the program folder
- `file.dat`: name of the current file, 8 characters space-padded, LF. `drive.dat`: `C:` CR LF. `sp.dat`: `40` CR LF 1Ah.
- `xyz.dat`: state handed between the program's EXEs (point count and view values, LF text). A leftover one can leave the next start with a black screen (seen once); restoring the archive's copy cured it.

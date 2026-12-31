# AMX 3D Zicon files

Reader: `tools/zicon3d.py` (also renders .zsc). Source: the program's BASIC (ZICON+.RXM, unprotected), lines 760 and 1160-1190.

## .3d
ASCII from `PRINT#9`, CR LF, ends &1A, then junk to the 128-byte record. No AMSDOS header.
`ps` (points-1) / ps+1 lines of `x y z` / `ln` (lines-1) / ln+1 lines of `start end` / `D1 M3 Z5 A3 P2`
(distance, move step, zoom step, rotation step in radians = Rot*pi/360, perspective). y up; screen = coord*P2/(D1-z).
Loaded with `INPUT#9`, so any separators BASIC accepts will do.

## .zsc
`SAVE name,b,&C000,&3FFF`: AMSDOS header + 16K MODE 2 screen.

## .zgr
Meant to be `ox,oy / ln / a,b,c,d ...`; never written (line 1680 does `OPENOUT OU$`, unset). ZDRAW.BAS reads it.

## Seen in the test files (31 Dec 2026, testdata/fine)
- A file is text from offset 0: line 1 = points-1, then points, then one line = lines-1, then lines, then the settings line, CR LF each, &1A. No signature or version.
- Numbers as BASIC prints them: up to 9 digits, a leading space where a sign would be, E notation for large and tiny values (`7.5E+09`, `-4.47035E-08`). `-74.9999999` for -75 after sin/cos.
- **A count can be -1**: no lines (points only) or nothing at all (`-1`, `-1`, settings). Line indices can then be absent while points remain.
- Points no line uses are kept until Crush Data. Edit's added line goes last; a taken line is removed and the rest move up. Closing a sketch gives a second point, not a reused index.
- Two files saved as one: the first file's points and lines, then the second's with indices raised by the first's point count; settings from the first.
- Dist can be negative. Point numbers above 255 are plain text like any other.
- Offsets are not fixed: columns are padded and lines differ in length, so read by words, not by position.

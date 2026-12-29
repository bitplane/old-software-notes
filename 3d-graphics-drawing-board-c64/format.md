# Object files of 3D Graphics Drawing Board (C64)

A SEQ file on a 1541 disk. Its name is byte $D1 followed by the typed name, padded with spaces to 16 characters
(in c1541: `"Qname           ,s"`). All numbers are little-endian.

| Part | Contents |
| --- | --- |
| u16 L | length of the line table in bytes (2 per line) |
| L bytes | lines: two point numbers, one byte each, counted from 0 |
| u16 P | length of the point table in bytes (6 per point) |
| P bytes | points: x, y, z as signed 16-bit, in 1/16 of a screen coordinate unit. y is the negative of the y on the status line |
| u16 T | length of the subpart table in bytes (4 per entry) |
| T bytes | entries (u16 end offset in the point table, u16 end offset in the line table); the first is (0,0) |

There is no magic number. Subpart k lies between entry k and entry k+1. A box is stored as 8 points and 12 lines, even
when two corners coincide in one direction. Seen: files from `new/testdata` and the two from the save test.
Not examined: the sample files on the disk (`Qrobb`, `Q3dfelirat`), films, plotter output.

Reader: `tools/readobj.py FILE.seq [--svg]`.

Picture files: the koala icon writes a PRG `$81 "PIC B name"`, 10003 bytes, load address $6000 (Koala Painter).

Checked in the running program (second agent): the file's tables are the ones in memory (points `$C400`, lines `$CA00`,
subpart ends `$CF00`). Coordinates are stored absolute even with the temporary origin on; scale (3.4) and perspective (2.5)
do not change them; main-menu rotate, zoom and move do. Picture files (4.4) and printer output are not decoded.

File names on disk begin with one byte: $D1 data (SEQ), $D7 subpart (SEQ), $3C picture (SEQ, 7680 bytes), $81 `PIC B `
koala (PRG). A subpart file (seen once, `testdata/onepart.seq`) has the line and point tables, an empty third table
(`00 00`) and one byte $2F. The picture file's size is that of a 320 x 192 one-bit screen.

Plotter output (device 6): ASCII, Commodore 1520 style: `M x,y` move, `I` set origin, `R x,y` move, `J x,y` draw
(relative to the origin), `H`; numbers separated as seen in `testdata/plot-body-1520.bin`, y upwards.

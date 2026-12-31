# GeoCAD 1.0 `.MAP` (Atari ST)

A map file holds settings only, no coordinates. Always 4216 bytes: 184-byte header, then 48 records of 84 bytes. Big endian. From 70 maps in `testdata/fine/` that differ in one setting each. Reader: `python3 -I tools/readmap.py FILE.MAP|FILE.IMG`; check against what was set: `python3 -I tools/checkfine.py ../testdata/fine`.

| offset | type | meaning |
|---|---|---|
| 0x00 | word | magic 0x3456 |
| 0x02 | word | projection: 1 Mercator, 2 Plattkarte, 3 Zyl. flächentreu, 4 Az. mittelabstandstreu, 5 Az. flächentreu, 6 Stereo, 7 Zentral, 8 Parallel, 9 Kegel mittelabstandstreu, 10 Kegel flächentreu, 11 Lambert, 12 Hammer, 13 Sanson, 14 Winkel, 15 Stab-Werner (all confirmed) |
| 0x04 | text | "User", zero padded |
| 0x44 | 8 bytes | changes with every save and grows with time; 0x44..0x47 stayed the same through our session. Meaning unknown |
| 0x54 | long | continents: bit 0 Europa, 1 Afrika, 2 Asien, 3 USA, 4 Pazif. Inseln, 5 Australien, 6 Grönland, 7 Antarktis; 0xffffffff all, KEINE + Europa = 0xffffff01. Australien and Grönland are stored in the other order than the dialog lists them |
| 0x58 | word | screen filter (points skipped) |
| 0x66, 0x6a | long 16.16 | centre of the projection (Hauptpunkt), x and y; zero in new maps. In the sample EUROPA_2 the values fit radians/2 (lon 1.9°, lat 49.5°); not checked against a known point |
| 0x72, 0x76, 0x7e, 0x82 | long 16.16 | the section shown: x1, y1, x2, y2 in projected units. New map: -pi/2, pi/4, pi/2, -pi/4 |
| 0x8a, 0x8c | words | rotation, degrees and minutes |
| 0x8e..0x95 | 4 words | latitude lines: draw, automatic, degrees, minutes |
| 0x96..0x9d | 4 words | longitude lines: the same |
| 0x9e | word | draw equator |
| 0xa0 | word | draw polar circles |
| 0xa2 | word | draw tropics (Wendekreise) |
| 0xa4 | word | "Längen/Breiten gleich" |
| 0xa6 | 3 words | graticule line: pattern (16-bit VDI line style, ffff solid, 1111 the dotted default), thickness in 0,1 mm, colour |
| 0xac | 3 words | equator line: the same |
| 0xb2 | 3 words | line of tropics and polar circles: the same |
| 0xb8 | 48 x 84 | object types in the order of the Objekte dialog: 0 Ozean .. 6 Küste, 7 Insel .. 32 Textobjekt, then user objects and spare |

Colours are the number of the pop-up cell counted down the columns (0 white at top left, 1 = first row of column 1's next cell, 8 top of column 2), the usual VDI colour numbers. In mono all but 0 look black.

## Object record (84 bytes)

| offset | meaning |
|---|---|
| +00 | flags: 0x01 shown; 0x02 Art = Linie (cleared by choosing Symbol); 0x10 Muster chosen; 0x20 Text ein; 0x40 Umrandung ein; 0x04, 0x08 set in some default records, meaning not established |
| +02 | line pattern |
| +04 | line thickness, 0,1 mm |
| +06 | line colour (Küste default 12, Insel 2) |
| +08 | symbol: 0 leer, 1 Kreis, 2 Dreieck .. 5 Stern (order of the pop-up) |
| +0a | symbol size, 0,1 mm (default 20 = 2,0 mm) |
| +0c | unknown (0) |
| +0e | symbol "ab Größe" |
| +10 | Muster colour |
| +12, +14 | fill interior and style (GEM: interior 2 = pattern) |
| +16 | unknown |
| +18 | Muster "ab Größe" |
| +1a | writing mode: 1 repl., 2 transp., 3 xor, 4 invers |
| +1c | text colour |
| +1e | text size, points |
| +20 | unknown (0) |
| +22 | text "ab Größe" |
| +24 | font name, 48 bytes, zero padded ("SYSTEM 6x6") |

## Not stored

The sheet size (Parameter > ..Größe) and the window: GRSHEET.MAP, saved after changing the sheet size, differs from W0.MAP only in 0x44..0x4b.

## Exports

`.IMG` is standard GEM raster: header of 8 words (version 1, header length in words, planes, pattern length, pixel width, pixel height, width, height), then per line 00 n pattern / 80 n literals / solid runs, 00 00 FF n repeats a line. `readmap.py` decodes it. 2 colours = 1 plane, 4 = 2 planes. With 16 colours 1.0 here refused ("Nicht genügend Speicher"), even with 4 MB.

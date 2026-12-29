# GeoCAD 1.0 `.MAP` (Atari ST)

A map file holds settings only, no coordinates. Always 4216 bytes: 184-byte header, then 48 records of 84 bytes. Big endian. From pairs of our maps that differ in one setting.

| offset | type | meaning |
|---|---|---|
| 0x00 | word | magic 0x3456 |
| 0x02 | word | projection: 1 Mercator, 2 Plattkarte, 3 Zyl. flächentreu, 4 Az. mittelabstandstreu, 8 Parallelprojektion, 9/10/11 conic equidistant/equal-area/Lambert (all saved by us); 5-7 and 12-15 follow the dialog order (5 Az. flächentreu, 6 Stereo, 7 Zentral, 12 Hammer, 13 Sanson, 14 Winkel, 15 Stab-Werner) |
| 0x04 | text | "User", zero padded (to 0x43?) |
| 0x44 | 2 longs | unknown; the second differs between saves |
| 0x54 | long | continents, bit 0 = Europa; 0xffffffff all, 0xffffff01 Europa only |
| 0x58 | word | screen filter |
| 0x66, 0x6a | long 16.16 | centre of the projection (Hauptpunkt), x and y; zero in new maps. In the sample EUROPA_2 the values fit radians/2 (lon 1.9°, lat 49.5°) |
| 0x72, 0x76, 0x7e, 0x82 | long 16.16 | the section shown: x1, y1, x2, y2 in projected units. New map: -pi/2, pi/4, pi/2, -pi/4 |
| 0x8a, 0x8c | words | rotation, degrees and minutes |
| 0x8e..0x95 | 4 words | latitude lines: draw, automatic, degrees, minutes |
| 0x96..0x9d | 4 words | longitude lines: the same |
| 0x9e, 0xa0, 0xa2 | words | equator, tropics, polar circles |
| 0xa4..0xb7 | | probably "Längen/Breiten gleich" and the line styles of the three line kinds |
| 0xb8 | 48 x 84 | object types in the order of the Objekte dialog (33 named, Benutzerobj., spare) |

Object record: word 0 flags, bit 0 = shown (other bits are style choices, not worked out); words for line, symbol, pattern and colour; 0x24 font name (36 bytes from record start, "SYSTEM 6x6").

Reader: `python3 -I tools/readmap.py FILE.MAP`. Exports: `.IMG` is standard GEM raster (header of 8 words: version, length in words, planes, pattern length, pixel width, pixel height, width, height).

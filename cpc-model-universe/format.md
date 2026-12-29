# Model Universe model files

Reader: `tools/mu_read.py FILE|IMAGE.dsk [--obj|--svg]`. Checked against every test drawing and the sample models on side A.

## On disk
An AMSDOS file with a header: file type **&57** (not one of AMSDOS's own types), load address &943E, logical length =
the model's size. The name is exactly what was typed; no extension is added (the samples use `.3D`). Saving over a
file leaves the old one as `NAME.BAK`. The data fills 128-byte records, so a file is padded.

## Obfuscation
Everything after the header is XORed with a fixed 128-byte key that repeats (in `mu_read.py`). Derived by XORing the
sample `DISC.3D` with what the program holds in memory after loading it; all other files decode with the same key.

## Plain layout (little-endian)
| Offset | Size | Meaning |
|---|---|---|
| 0 | 2 | L = bytes of line list (2 per line) |
| 2 | 2 | V = bytes of vertex list (12 per vertex) |
| 4 | L | lines: two vertex numbers, counting from 1 |
| 4+L | V | vertices: x, y, z, 4 bytes each |
| 4+L+V | 22 | program state, below |

**Number** (4 bytes `a b c d`): mantissa = signed word `a b`, extended below by byte `d`; exponent = signed byte `c`.
value = (int16(a,b) * 256 + d) / 2^23 * 2^c. Example: `00 50 06 00` = 40, `00 b0 03 00` = -5, `00 00 00 00` = 0.
Values like 59.9999995 for 60 are normal.

**State** (22 bytes, offsets within the block): 0 number of lines, 1 number of vertices; 2-5 the program's end
pointers into its line and vertex lists (&3200 and &3400 based); 6-11 POSITION offsets x, y, z (signed words; already
applied to the vertices); 12 last ENLARGE factor times 10; 13-16 cumulative ENLARGE factor (number as above); 17 a flag
(0 or &FF, not understood); 18-21 where the next EXTEND starts (vertex count, line count, line pointer).

## Other outputs
See `testdata/README.md`: the printer (plotter) output, and `image.bin` of the MODEL2 loader (from its BASIC source:
8 bytes per screen line, x1 y1 x2 y2 as words, then &FFFF; not made here).

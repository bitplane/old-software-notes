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

**State** (22 bytes, offsets within the block; file offset = 128 + 4 + L + V + offset):

| Offset | What | Shown by (testdata/fine) |
|---|---|---|
| 0, 1 | number of lines, of vertices | every file |
| 2-5 | pointers to the last byte of the line list (&3200 based) and of the vertex list (&3400 based) | EXTUPD: &321F, &348F for 16 lines, 12 vertices |
| 6-11 | POSITION offsets x, y, z, signed words, already applied to the vertices; repeated moves add up | POSX20X2 (40,0,0), POSY-10 |
| 12 | last ENLARGE number as typed, signed byte (10 = never enlarged) | ENL15 &0F, ENL-20 &EC, ENL99 &63 |
| 13-16 | size of that number divided by 10, as a Number: always positive. Not cumulative: the model's size is this factor (byte 12 positive) or one over it (negative) times the unenlarged size | ENL20X2 2.0 with vertices x2, ENL-20 2.0 with vertices x0.5, ENL20M20 and ENLM20X2 x0.5 |
| 17 | &00 after an ENLARGE that multiplied, &FF after one that divided and in a model never enlarged (inferred from these files) | ENL15, ENL-20, SKEW |
| 18, 19 | where the next EXTEND starts: number of **lines**, then of **vertices**, to skip (both 0 = copy everything) | EXTUPD: 12, 8 |
| 20-21 | the same start as a pointer into the line list (&3200 + 2 x lines) | EXTUPD &3218 |

Colours and the display view (turning, D mode) are not stored: BGCOL and DISPTURN decode to the same bytes as a plain SKEW.

A model with no lines can't be saved: SAVE FILE goes back to the menu and writes nothing. A deleted line is gone from
the file (SQDEL1, SEPDEL). A line drawn twice is stored twice (RETRACE); a line of no length is stored as
vertex 1 to vertex 1 (ZERO). Coordinates typed with the cursor stay within -250 to 250.

## Other outputs
See `testdata/README.md`: the printer (plotter) output, and `image.bin` of the MODEL2 loader (from its BASIC source:
8 bytes per screen line, x1 y1 x2 y2 as words, then &FFFF; not made here).

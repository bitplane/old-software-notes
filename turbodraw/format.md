# TurboDraw .DRW (from our own drawings, EGA; reader: tools/drw.py)

Little-endian. A 16-byte header, then 16-byte records to the end of the file. `Write from sel` files are the same.
The manual refers to an Appendix B for the format; the supplied TBDRAW.DOC does not contain it.

## Header (eight u16)
| word | meaning |
|---|---|
| 0 | 0 |
| 1 | 0x000E in every file (unknown) |
| 2 | sheet code, as `PSIZE=` in READ.ME: 0 A, 1 B, 2 C, 3 D, 4 E, 5 W, 6 A', 7 B' ... (seen: 0, 1, 4, 6) |
| 3, 4 | 356, 457 in every file (unknown) |
| 5, 6 | 9, 7 (5, 4 on E): probably the screen pixels of a 1/8" step |
| 7 | 799 (A), 1049 (B, A'), 3199 (E): unknown |

## Records
`u16 link, u8 type, u8 style, 12 bytes data`. `link` is a memory segment (counts up by 1 per record, 0 in the
last): a leftover of the list in memory, no meaning on disk.

Style byte: bit 7 = first element of an object (a rectangle is 4 lines: 0x80, 0, 0, 0); bit 6 = a continuation
record follows; bits 3-5 = colour (0 white, 1 blue, 2 green, 3 cyan, 4 red, 5 magenta, 6 amber, 7 seen via the
colour toggle below); bits 0-2 = line type / font: 0 single/regular, 1 double/small, 2 triple/large, 3 dotted,
4 dashed.

| type | element | data (u16 x, y pairs) |
|---|---|---|
| 0 | continuation of the record before | 12 more bytes |
| 1 | line | x1 y1 x2 y2 |
| 2 | ellipse / circle | two corners of its bounding box |
| 4 | cubic Bezier | 4 points (8 words): spans two records |
| 5 | object name (Edit > edIt obj name) | 12 bytes of text |
| 6 | filled dot | centre |
| 7 | open circle (line end) | point |
| 8 | seen in library parts and DEMO.DRW; looks like the filled arrow head of the transistor (not checked) | 2 points |
| 10 | text | x y, then 8 characters; continuations hold 12 each; `\r` = new line, NUL ends |
| 13 | circular arc (see Additions) | start, end, signed sweep code |

Unused data words hold **leftover memory** (e.g. 0xFEBD, or parts of earlier text): ignore them.

## Coordinates
1/400 inch, x to the right and y **down** from the top left of the printable area (A: 10.5" x 8"). On screen
(EGA, view 1:1): x = (px - 64) * 5.565, y = (py - 1) * 7.143. The status line shows X = x/400 and Y = 8 - y/400
on A. E and E' are shown at half scale (see Additions).

## Compound drawings
Arrow = line + 2 short lines. Rounded rectangle = lines + Beziers. Circle from Draw = ellipse + 2 lines (the `+`).
Dimension = lines + a text record with the measured value: there is no dimension entity. Fill patterns leave
nothing in this copy.

## Other files
`.LBR` symbol libraries (manual: a small byte-code program), not decoded. `.PCX` 768x448 1 bit, `.TIF` 1664x1272 1 bit.

## Additions (finer test drawings, testdata/fine/)

Offsets are from the start of the file (header) or of the 16-byte record. These correct the text above where they differ.

### Header
| off | word | settled | evidence |
|---|---|---|---|
| 2 | 1 | 14 in every file, also from the CGA and Hercules drivers, so not the video mode. Still unknown. | all |
| 4 | 2 | sheet code: 0 A, 1 B, 2 C, 3 D, 4 E, 5 W, 6 A', 7 B', 8 C', 9 D', 10 E', 11 W', 12 W2, 13 W3, 14 W4, 15 W2', 16 W3', 17 W4' | SZ_*, old SIZE_* |
| 6, 8 | 3, 4 | drawing units per 64 screen pixels, x and y, of the display driver that saved: EGA 356, 457; CGA 356, 800; Hercules 291, 457 | VW_11, CGA_BOX, MGC_BOX |
| 10, 12 | 5, 6 | screen pixels of a 1/8" (50 unit) step, rounded up: 3200/word3, 3200/word4. EGA 9,7; CGA 9,4; Hercules 11,7. E and E' are shown at half scale: 5,4 | same, SZ_EP |
| 14 | 7 | printable height in 1/100 inch, less 1 or 2 | table below |

Word 7: A 799, B 1049, C 1599, D 2099, E 3199, W 1049, A' 1049, B' 1649, C' 2099, D' 3199, E' 4198, W' 1349,
W2/W3/W4 1349, W2' 2149, W3' 3249, W4' 4348. The status line's Y = (word 7 + 1 or 2)/100 - y/400.

Words 3-6 are written from the running driver and not taken from a file: CGA_BOX and MGC_BOX loaded under EGA appear
at the same inch positions and are saved again with the EGA values (RS_CGA, RS_MGC).
Zoom (view 1/2, X2) changes neither header nor stored numbers (VW_11 = VW_HALF = VW_X2).

### Units
Always 1/400 inch, on E and E' too (the earlier "twice the numbers": the screen there is half scale, so the same pixel
is twice as far in inches; SZ_EP x=2626 reads X 6.56). On other drivers, screen -> unit is x = (px - X0) * word3/64,
y = (py - 1) * word4/64, X0 = 64 (EGA, CGA), about 67 (Hercules).

### Type 13 is a circular arc, not a quarter/half ellipse
| rec off | |
|---|---|
| 4 | start x, y |
| 8 | end x, y |
| 12 | s, signed 16 bit: sweep angle = 4 * atan(abs(s) / 796) |

s < 0 runs clockwise on screen from start to end, s > 0 counterclockwise. No centre or radius is stored. 796 is a half
circle, 329 a quarter (796 * tan 22.5). Fitted value; s/796 = tan(sweep/4), the DXF "bulge".

- Half circle tool: s = -796 for every orientation (HC_T, _B, _L, _R, _DIAG).
- Quarter circle tool: s = -329, whatever the two points (QC_*; QC_BIG has unequal dx, dy and is still circular).
- Arc tool (centre, start, end): s = -(angle between the two rays): ARC_A30 -95, A60 -195, A90 -323, A120 -451,
  A180 -796, A270 -1942. The clicks are whole pixels, so the angles are a little off the nominal ones.
  The centre is not stored and the end is stored as clicked: if it is not at the start's distance from the centre,
  the arc drawn is the one from start to end with that sweep, not on the guide circle (ARC_FAR, checked on screen).
- "Curve" tool (column 3, row 1; three clicks) is TWO type 13 records meeting at the middle click, with about the same
  tangent there. It does pass through that point. s < 0 bulging up (CV_UP), s > 0 bulging down (CV_DN).

### Other curve tools are type 4 (cubic Bezier, points P0..P3 in order, x y pairs over two records)
- Curve with two tangents: the four clicks are P0..P3 (TANG).
- Rounded corner (elbow) A, C, B: P0=A, P1=A+0.8(C-A), P2=B+0.8(C-B), P3=B (ELBOW).
- Curve with arrow head: the same 0.8 rule for the three clicks; in the file two type 1 lines (the head) come first, then the Bezier (CARROW).

### Record types that only libraries make
| type | meaning | how known |
|---|---|---|
| 3 | circular arc through three points: start, a point on it, end | LIB_ALL (cylinder, gate symbols); hand-made probe PR8 |
| 8 | arrow head only, tip at point 2, pointing from point 1 to point 2; no shaft | LIB_ALL; probe PR8 |

Probes (files we wrote by hand with tools/probe.py and loaded; not test data): type 11 shows a single dot at point 1;
types 9 and 12 draw something (9: tiny text-like marks, 12: part of a very large curve) that was not worked out;
types 14 and 15 draw nothing. None of 9, 11, 12, 14, 15 was made by the program in any of our drawings.

### Style byte (record off 3)
- Colour 7 = blue+green+red toggled together (COL7: b8).
- Curves carry colour and line type like lines (ST_CURVE a4/24, ST_ARC 8a, ST_CIRC ellipse 83).
  A dotted circle's centre "+" lines are stored solid (80, 00) while the ellipse is 83.
- Bit 6 = another continuation follows: set on every record of a chain except the last.

### Text (type 10)
Always NUL-terminated. Up to 7 characters: one record (TXT7). 8 characters fill the first record and the NUL goes into a
continuation (TXT8). 20 characters = 8 + 12 and a third record for the NUL (TXT20). So records = 1 + ceil((n + 1 - 8) / 12).

### Loading
Loading onto an empty A sheet a drawing saved on E' leaves the sheet at 11x8.5: the sheet code does not switch the sheet.

### Loading and saving again (all 63 files of testdata/fine reopened after a restart and saved under another name)
Records come back byte for byte (bytes 2-15), except that type 13 records gain a second copy of s at record off 14
(0 in a freshly drawn file). Readers should take s from off 12. The header is rewritten for the running driver and the
current sheet.

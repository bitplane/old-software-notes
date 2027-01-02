# Landscape R2 file formats

## .GCD
Generic CADD 6 drawing: byte 0 = 3, label `GENERIC CADD Ver 6.1.1`, records of 10 bytes from offset 1258. It is the
same layout as in `programs/generic-cadd/new/notes/format.md`; `tools/read_gcd.py` (copied from there and extended, below)
reads all test files (`python3 -I tools/read_gcd.py --entities FILE.GCD`). The files shipped with the program are 6.1 too.

Entity types seen in our drawings (counts include what is inside definitions):

| Type | What made it here | Test file |
|---|---|---|
| 2 | line | all |
| 10, 11 | circle, arc | DRAW01, EDIT01 |
| 14 | Bezier (text glyphs, some symbols) | TEXT01, DIM01 |
| 20, 21 | text glyph definition start/end | TEXT01 |
| 24 | line of text | TEXT01, DIM01 |
| 30, 31, 32 | component definition start, end, placement (every menu symbol) | PLAN01, SYM* |
| 40, 41, 42 | fill definition and placement | SYM04, SYM05 |
| 50, 51, 52, 53 | hatch definition start, end, placement (52: 6 in SURF01, 1 in SIDE01), and 53 for the many pieces of hatch output | SURF01, SIDE01 |
| 62, 66 | 62 linear dimension (three in DIM01), 66 Point/Note leader (its words PATIO are in the record). The area figure is plain text (24) | DIM01 |
| 70-73 | attribute records (trees, shrubs and other symbols that carry a name for Shop List) | SYM02, SHOP02 |

Pairs: STYLE01/02 differ by a CHNG STYLE of the window (the definition of WS48E changes, 75 → 135 entities);
SIZE01 has one component at scale 1 and at scale 4.

## Fields settled with the one-of-each drawings (testdata/fine)

Each was typed in, so the expected value is known. Offsets: E = the entity's 10-byte header, P1, P2, ... = its
10-byte payload records. Numbers are little-endian; floats are IEEE binary32.

| Where | What | Shown by |
|---|---|---|
| E+5 | colour number (15 white, 10 contour, 12 brick, 6 wood and deck, 11 cinder block, 14 composite roof) | DRAW01, SF-*, SD-* against the colour in the menu macro |
| E+6 | line type (0 solid, 44 DASHED items, 127 Contour) | DRAW01 |
| 32 P1+2 | insertion x, y (inches) | TR-*, WL-* |
| 32 P2+2 | scale x, y. Tree 20' = 4, shrub 6' = 6, sprinkler 30' = 3; x = -1 after HELP ALIGN Swap | TR-DEC1L, SH-DEC6, SP-360R, YD-CARSW |
| 32 P3+2 | rotation in degrees (45, 180, 30) | YD-CAR45, YD-CARFL, CH-ROT30 |
| 32 P4 | name, length byte first | all |
| 52, 42 P1+2, P2+2, P3+2 | insertion, scale, rotation of a hatch or fill placement | SF-*, SYM04 |
| 24 P1+0 | text length (u16), then insertion x, y | TEXT01 |
| 24 P2+6 | text height (P2 starts "LM") | TEXT01 |
| 24 P3+2 | rotation in degrees (90, 45) | TEXT01 |
| 24 P5 | font name, length byte first (ARCHITEK, ROMANC, HELVET) | TEXT01 |
| 24 P7 onwards | the text, 10 bytes a record without tags | TEXT01 |

Behaviour seen in the files:
- A hatch (surface or siding) is a definition (50, many 53, 51) and a placement (52) at the first boundary corner.
  Aligning the pattern to an upright line does not set the placement's rotation (SF-BRICK and SF-BRKV both have 0 at
  (120,120)): the direction is in the 53 records of the definition.
- DXF: the same hatch is a block HCHn with an INSERT. Do not expect its insertion point to be a corner of the
  boundary without adding the block's contents.
- Erasing the only symbol leaves no definition behind: CH-ERASE.GCD is byte for byte EMPTY.GCD.
- CHNG STYLE swaps the definition for one with another name (DW36E -> DG36E glass, DL36E lite; GP16E -> GC16E cross).

Still not decoded by the reader: the contents of 40, 50, 53 (fill and hatch pieces), 62 and 66 (dimension and leader
points) and 70/72 (attribute definitions and values). Their records are printed as hex.

`tools/read_gcd.py` now also prints colour, line type, placement rotation, hatch and fill placements and text. On all
new drawings the top-level lines and symbol placements it reads (position, X scale, rotation) agree with the DXF to
0.02 inch.

## .DXF (DXF Save)
AutoCAD `AC1009` ASCII DXF, CR LF. Symbols and hatches are BLOCKs with INSERTs (hatch blocks `HCH1`...), symbols with
attributes add `ATTR_name` inserts with ATTRIB. Coordinates are inches. `tools/dxf_inserts.py` lists the inserts.
`HOMECVT.EXE -C` changes the conversion settings (READ.ME; not tried).

## .DWG (ACAD Save)
Binary DWG `AC1009`, one beside every test drawing. Not checked in another program.

## Other files
`.CMP` components (125), `.HCH` hatches, `.FNT` fonts, `.MCR` macros (text), `.MNU` menu (text), `INVOUT.DOC` the last
shop list (text), `3DTEMP.GCD` the copy handed to 3D Plan.

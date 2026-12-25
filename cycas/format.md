# CYCAS 2 drawings: how the files are laid out

Worked out from drawings only, by saving pairs that differ in one thing. We didn't take the program apart. The version is CYCAS 2.08, public version, for Linux, from August 2000.

- **Checked** means that we made a pair of files for it. The pair stands in brackets, by number.
- **Seen** means that it's in the files, but no pair shows it.
- **Guess** means what it says.

The drawings are in `tests/data/cycas/` in oldcad, with a list of what is in each. `tools/cycas.py` in `old-software-notes/cycas/` reads every byte described here and complains about anything else. It has no complaints about our 148 drawings, the maker's 16 samples, the 33 symbols that come with it, one symbol of ours and the settings file.

## Where the program comes from

- [DiscMaster item 21649](https://discmaster.textfiles.com/browse/21649), `Pce25cd1.iso/Utilitarios/Outras Plataformas/Linux/Cycas 2.08/cycas2_en-2.08-1.i386.tgz`, 1,674,211 bytes, sha256 `e40575fe9e94733ffd928d4c2e773e9436605c6865a1230098917e831fb88d0e`
- An older demo for the Amiga, 1.78, is on DiscMaster item 4769. We didn't open it.
- The samples are all from version 2.08. The symbols that come with it are from versions 1.93 and 2.00, so those show the older layouts.

## Recognising a file

There's no file ending. A drawing, a symbol and a settings file all start with the letters `CYCV`, then the length 0, 4. A drawing goes on with `PSNP`, a symbol goes on with the first shape. Checked (01, own symbol).

## The whole file

- Chunk after chunk. Each has 4 capital letters or digits, a length of 2 bytes, and that many bytes. No filling to an even length, nothing inside anything else. The file ends with the last chunk. Checked on every file.
- The length doesn't count the 6 bytes in front. As it has 2 bytes, one element can't be longer than 65,535 bytes. We don't know what the program does with a bigger one.
- All numbers have the high byte first, also on a PC.
- `u8`, `u16` and `u32` are whole numbers without a sign. `d` is an 8-byte floating point number.
- Lengths are metres in real size. Angles are radians, counter-clockwise from the x axis. y goes up, z is the height. Checked (02, 17, 131).
- Exceptions: the sizes of texts, pens, line types and gaps are millimetres on paper, paper is in centimetres, and the angles of cameras and lights are degrees. Checked (50, 05, 183, 111, 115).
- Texts have a fixed length and end at the first zero byte. What stands after it is left over from an earlier text and means nothing. Letters are Latin-1. Seen in the samples, which have umlauts.
- Colours are three `d` from 0 to 1, red, green, blue.

Loading a drawing and saving it again gives the same file, byte for byte. We did that with all 148 drawings after a restart. So nothing is worked out again on loading, and there's no date, name or path in a drawing.

## The order

| Chunk | Length | How many | What |
|---|---|---|---|
| `CYCV` | 4 | 1 | version |
| `PSNP` | 40 | 1 | snapping |
| `PPEN` | 113 | 8 | pens |
| `PLIN` | 138 | 8 | line types |
| `PPO2` | 392 | 1 | ray tracer |
| `PPR2` or `PPRI` | 192 or 188 | 1 | printing |
| `PHPG` | 1068 | 1 | plotter |
| `PDXF` | 16 | 1 | DXF import |
| `PFLT` | 12 | 1 | filter for choosing |
| `PVIW` | 20 | 1 | view switches |
| `PROD` | 88 | 1 | units of rooms |
| `PMSC` | 32 | 1 | scale, units, dimension switches |
| `PCOL` | 72 | 1 | colours of the screen |
| `LAYR` | 96 | 0 or more | one for each layer that has something on it |
| elements | | 0 or more | in drawing order, the last on top |

An empty drawing has 4,106 bytes and no `LAYR` (01). An element that was changed goes to the end of the order (68, 74). All layers come first, then all elements of all layers. Seen in the samples with 3 and 9 layers.

## Settings

Offsets are from the start of the data, after the 6 bytes.

**`CYCV`.** u32, the version times 100, so 208.

**`PSNP`.** u32 the size of the snap circle in pixels (187), then nine u32 switches: ends, crossings of lines, middles, texts, circle centres, ends of arcs, crossings of circles, polygon points, measured points. The second and the fifth are checked (188). The others follow the order of the buttons.

**`PPEN`.** One for each pen.

| At | Type | What |
|---|---|---|
| 0 | u8 | number, 0 to 7 |
| 1 | 80 bytes | name |
| 81 | d | width in mm |
| 89 | 3 d | colour |

Width and colour are checked (171).

**`PLIN`.** One for each line type.

| At | Type | What |
|---|---|---|
| 0 | u8 | number, 0 to 7 |
| 1 | 80 bytes | name |
| 81 | d | length of the whole pattern in mm |
| 89 | u8 | sections used, 0 for a full line |
| 90 | 3 times 2 d | line and space in mm |

Checked (172).

**`PPO2`.** Settings for the ray tracer.

| At | Type | What |
|---|---|---|
| 0 | u32 | size, 2 is 640x480, 3 is 800x600. Checked (202) |
| 4 | u32 | keep the picture. Checked (200) |
| 8 | u32 | picture format, 0 is packed Targa, 1 is Targa. Checked (201) |
| 12 | u32 | 1 ray tracing, 0 preview. Checked (203) |
| 16 | u32 | antialiasing. Checked (204) |
| 20 | u32 | sky. Checked (205) |
| 24 | u32 | clouds. Checked (206) |
| 28 | 80 bytes | command, `x-povray` |
| 108 | 256 bytes | name of the picture |
| 364 | 3 d | background colour |
| 388 | u32 | ambient light, counted from 0. 2 is shown as 3. Checked (207) |

**`PPR2`.** Printing. `PPRI`, in the samples, is the same without the colour switch.

| At | Type | What |
|---|---|---|
| 0 | 2 d | paper width and height in cm. Checked (183) |
| 16 | d | scale, 100 is 1:100 |
| 24 | 4 d | margins left, right, top, bottom, cm |
| 56 | u32 | 1 sideways. Checked (182) |
| 60 | u32 | 1 colour, 0 black and white. Checked (186). Not in `PPRI` |
| 64 or 60 | 128 bytes | command, `lpr` |

**`PHPG`.** For the plotter, which the public version doesn't have, so this is only seen: three u32, paper size 2 d in cm, scale d, step d in cm, then four texts of 256 bytes, which are file, start, end and command.

**`PDXF`.** Four u32. Import is locked, so we don't know them.

**`PFLT`.** u32 what to filter by, 0 pen, 1 line type, 2 both. Then u32 pen, u32 line type. Checked (189).

**`PVIW`.** Five u32 switches: lines with their real thickness, all black, patterns, guide points, room outlines. Checked (173 to 177).

**`PROD`.** u32 the area unit, 40 bytes its text (`QM`), u32 the volume unit, 40 bytes its text (`CBM`). Checked (181).

**`PMSC`.**

| At | Type | What |
|---|---|---|
| 0 | d | scale of the drawing. 100 is 1:100. **Texts, dimensions and symbols of openings need it.** Checked (170) |
| 8 | 2 u32 | not known, always the same |
| 16 | u32 | angles typed in degrees 1, radians 0. Checked (180) |
| 20 | u32 | lengths typed in m 0, cm 1, mm 2, inches 3, feet 4. Checked (179) |
| 24 | u32 | dimensions follow points. Checked (70 and 78) |
| 28 | u32 | move the figures of short dimensions. Checked (178) |

The units are only for typing. The numbers in the file stay metres and radians.

**`PCOL`.** Three colours: background, chosen elements, guide lines. Checked (184, 185).

**`LAYR`.**

| At | Type | What |
|---|---|---|
| 0 | u32 | number, from 0 |
| 4 | 80 bytes | name. Checked (190) |
| 84 | u32 | 1 for a background layer, which shows and can't be changed. Checked (191) |
| 88 | 2 u32 | always 0 |

The public version has one layer, but it reads the samples with 3 and 9 layers, shows the others as background, and keeps them when it saves. Seen.

**The settings file** `prefs/default.prefs` has the same settings chunks, and two more. `PLOP` is six paths of 256 bytes, and `PASR` is 2 d, the shape of a screen pixel. Both are only seen.

## Elements

Every element starts with the same 6 bytes. Its own data starts at 6.

| At | Type | What |
|---|---|---|
| 0 | u16 | layer number. Seen in the samples |
| 2 | u16 | group number, 0 for none. Checked (120 and 122) |
| 4 | u8 | pen 0 to 7 (03). 99 is a guide line (152) |
| 5 | u8 | line type 0 to 7 (04). Patterns of points have 100 and colour fillings have 101 (91) |

Groups can't be inside each other. Pen and line type are always numbers. Nothing takes them from the layer.

**`LINE`, 38 bytes.** x1, y1, x2, y2. Checked (02).

**`LIN3`, 54 bytes.** Two points of 3 d. Checked (101).

**`CIRC`, 62 bytes.** Circles, ellipses and arcs. Checked (06, 130 to 135).

| At | Type | What |
|---|---|---|
| 6 | 2 d | centre |
| 22 | 2 d | radius along the first and the second axis |
| 38 | d | how far the arc goes round. A whole circle has 2 pi |
| 46 | d | where it starts |
| 54 | d | how far the ellipse is turned |

A whole circle can have a start too, after a cut that takes nothing out (137). For a turned ellipse, start is measured from its own first axis. A mirrored arc keeps a positive sweep and gets a new start (134).

**`SPLI`, 70 bytes.** Four points of a Bezier curve. We drew it over the program's screen, and it lies on top. Checked (06).

**`TEX2`.** One line of text. A text of two lines is two elements. Checked (50).

| At | Type | What |
|---|---|---|
| 6 | 2 d | place, on the foot line |
| 22 | 20 bytes | name of the font. The letters themselves aren't in the file |
| 42 | u8 | 0 |
| 43 | u8 | 0 left, 1 right, 2 centred, 3 justified |
| 44 | d | angle |
| 52 | d | height in mm on paper |
| 60 | d | width, 1 is normal |
| 68 | d | space between letters |
| 76 | d | line spacing |
| 84 | d | width of the block, for justified text |
| 92 | | the text and a zero byte, to the end of the chunk |

**`WALL`.** A finished block with corners. The file has no middle line, no thickness, no height as a number, and no side that was used for drawing: walls drawn along their middle and along one side give the same record with other corners (10 and 16).

| At | Type | What |
|---|---|---|
| 6 | 4 times 3 d | lower corners |
| 102 | 4 times 3 d | upper corners |
| 198 | u32 | lines of the plan |
| 202 | u32 | openings |
| 206 | 40 bytes | name of the material |
| 246 | u8 | 1 for a gable (102) |
| 247 | 2 times 3 d | the two ends of the ridge, or 0 |
| 295 | 32 bytes each | the plan's lines, x1, y1, x2, y2 |
| then | 227 bytes each | openings |

The plan's lines are stored on their own, and not worked out from the corners. Joining walls takes out the shared pieces (20, 22), and an opening cuts the two long lines (34). So draw the plan from the lines, and the model from the corners.

An opening:

| At | Type | What |
|---|---|---|
| 0 | 4 times 3 d | lower corners |
| 96 | 4 times 3 d | upper corners |
| 192 | u8 | 1 opening, 2 door, 3 window |
| 193 | u8 | sign, see below |
| 194 | u8 | for doors: bit 0 the hinge is at corner 1, bit 1 it opens past the corners 0 and 1 (44) |
| 195 | d | base, as it was typed |
| 203 | d | height, as it was typed |
| 211 | d | width of the stop |
| 219 | d | depth of the stop (45) |

- Corners 0 and 1 are on the outer side that was shown when the opening was made.
- The corners are real places, not distances along the wall. Base and height are only a note: after "Alter height" on a window the corners changed and the two numbers didn't (145). Use the corners.
- Signs, checked with 33. Openings: 0 none, 1 a line on the outer side, 2 a middle line, 3 both edges, 4 both edges and the middle line, 5 both edges dashed, 6 dashed and the middle line. Doors: 0 none, 1 one leaf, 2 two leaves, 3 two leaves that open opposite ways, 4 a glazed frame with a dashed leaf, 5 a glazed frame with two leaves, 6 a glazed frame with a leaf. Windows: 1 and 2 one pane, 3 and 4 two, 5 and 6 three. The even ones also have the inner line.
- The sign's lines aren't in the file. A reader has to draw them.

**`ROO2`.** A room. Checked (60 to 69).

| At | Type | What |
|---|---|---|
| 6 | 2 d | place of the text |
| 22 | 20 bytes | font |
| 42 | u8 | 0 |
| 43 | 5 d | angle, height in mm, width, space, line spacing |
| 83 | 128 bytes | name |
| 211 | 40 bytes | number |
| 251 | d | factor for the area, such as 0.97 for plaster |
| 259 | d | height of the floor |
| 267 | d | height of the ceiling, not the height of the room (66) |
| 275 | 4 u8 | show area, volume, name, number (69) |
| 279 | u32 | number of points, end marks included |
| 283 | 16 bytes each | points. (999, 999) ends an outline |

- The area isn't in the file. It's the area of the outlines times the factor. The volume is the area without the factor, times ceiling minus floor.
- Parts that were taken away go round the other way, so the signed areas add up (63, 64).
- The text goes name, number, area, volume, one under the other.
- There's no link to walls.

**`DIM3`.** Every kind of dimension. Checked (70 to 82).

| At | Type | What |
|---|---|---|
| 6 | 20 bytes | font |
| 26 | u8 | 0 |
| 27 | u8 | how the figure is written: 0 architects', 1 m, 2 cm, 3 mm, 4 inches, 5 feet, 6 to 11 feet and inches to 1/2, 1/4, 1/8, 1/16, 1/32, 1/64 (80) |
| 28 | u8 | end marks: 0 line, 1 circle, 2 arrow |
| 29 | d | angle |
| 37 | 4 d | figures: height in mm, width, space, gap above the line |
| 69 | u8 | pen of the figures |
| 70 | u8 | line type of the figures |
| 71 | d | length of the upright lines, by its name in the window |
| 79 | u32 | number of points |
| 83 | u8 | 0 chain, 1 radius, 2 diameter, 3 heights, 4 angle |
| 84 | 80 bytes each | points |

A point has 10 d: place on the dimension line x, y, the place that was measured x, y, the length to the point before it, a typed figure instead of it (0 for none), a second figure below the line (0 for none), always 0, and how far the figure was moved x, y (76, 81).

- **Chain.** The points in order. The first has length 0.
- **Radius.** Centre, point on the circle, end of the line.
- **Diameter.** Centre, then the two ends of the dimension line. Their distance is the diameter.
- **Heights.** The zero point, then one or more points.
- **Angle.** Centre, start, end, counter-clockwise. The start is drawn at the radius of the end (82).

Only chains use the last eight numbers. The architects' figure has centimetres below one metre and metres above it, and the millimetres stand high and small behind it: 3.527 m is written as 3.52 with a high 7. The word for a typed figure starts with a star, such as `*3.55`.

A dimension follows a wall because the numbers of its measured point are the same as those of a corner. The file has no link (74, 75, 79).

**`PAT2`.** Hatching, points or a colour in an outline. Checked (90 to 93).

| At | Type | What |
|---|---|---|
| 6 | u8 | pen of the second lines |
| 7 | u8 | line type of the second lines |
| 8 | 2 d | a point that the first lines go through |
| 24 | 2 d | the same for the second lines |
| 40 | d | angle of the first lines |
| 48 | d | their spacing in metres |
| 56 | d | angle of the second lines |
| 64 | d | their spacing |
| 72 | u32 | number of points, end marks included |
| 76 | u8 | 0 one set of lines, 1 two sets, 2 points, 3 colour |
| 77 | 3 d | colour |
| 101 | 16 bytes each | outlines, each ended by (999, 999). The later ones are holes |

Points are a square grid, turned by the first angle, with the first spacing. `PATT`, in older symbols, is the same without the kind and the colour. It's two sets of lines if the second spacing isn't 0. Seen.

**`OBJ3`.** Everything solid except walls: ceilings, beams, pillars, steps, prisms, cuboids, tubes, and the bars and panes of a window. Checked (100, 103 to 106, 118).

| At | Type | What |
|---|---|---|
| 6 | 40 bytes | name of the material |
| 46 | u32 | points |
| 50 | u32 | faces |
| 54 | u8 | 1 for a flat polygon, which has its face twice, once from each side |
| 55 | u32 each | corners of each face |
| then | 3 d each | points |
| then | u32 each | the faces' corners, numbered from 0 |

Which tool made it isn't in the file. A flight of stairs is a loose row of blocks.

**`OCAM`, 66 bytes.** Eye 3 d, target 3 d, angle in degrees d, u32 1 for the camera in use (110 to 114).

**`LIGH`, 96 bytes.** Place 3 d, target 3 d, u8 0 lamp or 1 spotlight, u8 shadow, colour 3 d, size d, angle in degrees d (112, 115).

## Materials

The file has only a name of up to 39 letters. What it looks like is in a small text file of that name in the program's own folder `dia/mat`. A reader needs a colour of its own for a name that it doesn't know.

## What isn't stored

- Storeys. The big samples use a layer for each.
- Which walls meet, which room is between which walls, and which wall a dimension measures.
- The lines of the signs of doors and windows, the letters, the figures of areas and volumes, and the lines of hatchings.
- Symbols. A placed symbol is copied into the drawing with a group number (120).
- The place that was in view.

## Not worked out

- `PMSC` at 8 and 12, the last 8 bytes of `LAYR`, `PDXF`, and the three numbers at the start of `PHPG`
- the eighth number of a dimension point, always 0
- what the program does with an element that is longer than 65,535 bytes
- the layouts of versions before 1.93 and after 2.08

## The other files that it writes

- **EPS.** Strokes in points, with a line of the form `spN` for the pen and `ltN` for the line type before them. Letters are strokes too. The title is the whole path of the file.
- **Print to a file.** The same PostScript on a whole page, with the title `cyc.ps`.
- **POV.** Text for POV-Ray 3. x stays, y is the height, z is the plan's y. Walls are prisms, or crossed planes for joined and gable walls, with the openings cut out. Solids are polygons. The materials are written out with their colours.

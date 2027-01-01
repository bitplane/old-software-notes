# MI files (ME10 11.00, MI version 2.80)

Worked out from our own drawings in `../testdata`; reader `tools/mi_elements.py`. "Seen" = in those files; the rest is unexplained.

## Container
- `STORE MI ALL` writes plain text, CRLF lines. `STORE ALL` (no `MI`) writes the same text gzip-compressed (`1F 8B`), also named `.mi`; apart from name and time the two are identical. 11.00 compressed files can't be read by older ME10 (readme). `STORE_250/260/270` write older versions (help, not tried).
- One value per line. Sections start with `#~N`, the file ends `##~~`. Records end with a line `|~`.

## Sections seen
`#~2` leading counts and `Top`; `#~3` header: file name, blank lines, date `29-Dec-2026`, time, blank, `CoCreate ME10 Release 11.00  14-Dec-2001`, `2.80`, `2D`, **extents xmin, xmax, ymin, ymax** (line1: 10 90 10 60), ..., `mm`, `RAD`, tolerances. No user or machine name. `#~31` `PXMAP`: preview picture named `preview`, 248 x 148 (24-bit, run-length text such as `2211X1`, `2X2`). `#~41` attributes (`PSTAT`, `ASSP` id, count, text: `PD_ZONE`, `Z_LEVEL: 0`, `LAYER: 1`, `PDP ...` parametric data after fillet/chamfer-like commands; `HAPP` with hatch). `#~42` `ATNS` id, name (`SYS:HL_SCOPE`, `SYS:LAYER_SCOPE`), attribute ids. `#~5` `ASSE` the part (`Top`), `#~6` its name, `#~61` points, `#~62` edges and curves, `#~63` contours, `#~71`/`#~72` hatch and other annotation, `#~81` `PFA` faces, `#~82` `CENL`.

## Records
Point: `P / id / x / y` (mm, angles in radians).
Element: `TYPE / id / colour / linetype / 0 / 0 / n / n attribute ids / data`.
- colour: 0 black, 1 red, 2 green, 3 yellow, 4 blue, 5 magenta, 6 cyan, 7 white (bits red=1, green=2, blue=4). Other colours not looked at.
- linetype: 0 solid, 1 dashed, 2 dotted, 3 dot-center, 5 long dashed, 6 dash-center, 7 phantom, 10 center-dash-dash.

| type | data |
|---|---|
| LIN | point id 1, point id 2 |
| CIR | centre point id, id of a point on the circle |
| ARC | centre, begin, end point ids, 0; counter-clockwise |
| FIL | as ARC (a fillet; here order centre, begin, end) |
| CLIN | point id, direction dx, dy (unit) |
| CCIR | centre point id, radius |
| PMA | point element: count (1), point id. Its linetype field was 6 |
| SPL | number of points, type (1 natural, 4 cyclic), start angle, end angle, then per point: damping, point id (cyclic repeats the first) |
| BSPL | (ellipse, parabola, hyperbola) order (3 for ellipse/parabola/hyperbola, 4 for `BSPLINE`), closed flag (0, -1), t start, t end, begin point id, end point id, n, n control point ids, k = n+order, k knots |
| HAT | reference point x, y, angle (rad), line distance |
| COC | hatch contour: attributes, 1, 0, element count, element ids |
| PFA | face: attributes..., hatch id, contour id, 0 |
| CENL | centre line: its two LIN ids, count (1), circle id (no `0 0 attributes` checked: record is `id, lin, lin, 1, circle`) |
| SYML | symmetry line record: id, symmetry LIN id, the two source LIN ids (like CENL, no attributes) |

ASSE (`id, n, n ids, Top, 1,0,0,10,10,0`): the part; the trailing numbers were not examined. Records within a section come newest first.

## Other exports
DXF and DWG: AC1014 (R14). IGES: from the "IGES 2D Translator Release 11.00 (build 186)"; its header names the output path. The translators also write `NAME.log` beside the file (not kept: names a temp folder of the account).

## More records: parts, attributes, dimensions, text (ME10 11.00, MI 2.80)

From our files in `testdata/`; reader: `python3 -I notes/tools/mi_elements.py FILE.mi` (plain or compressed; `--dump` for the raw text). "Seen" means read off one or two files; meanings of unnamed numbers are not known.

### Container
- `STORE` without `MI` writes gzip (`1F 8B`) of the same text; `STORE MI` writes it plain. Lines end CR LF, one value per line, `|~` ends a record.
- Sections start `#~n`: `#~2` part index (names as ``plate`~S``, `Top`), `#~3` header, `#~31` preview picture (`PXMAP`, run-length), `#~41`, `#~42` shared attribute records, `#~5` parts (`ASSE`), then for each part `#~6` name, `#~61` points, `#~62` geometry, `#~71` leaders, `#~72` annotation (texts, dimensions). The file ends `##~~`.
- `#~3` holds the file name (no folder), date, time, `CoCreate ME10 Release 11.00  14-Dec-2001`, `2.80`, `2D`, extents minx maxx miny maxy, later `mm` and `RAD`.
- `STORE_250/260/270` write the same drawing with `2.50`, `2.60`, `2.70`. For PMIX they differ from MI 2.80 only in the header: the version line and two fewer lines of `#~2` (`TC42`, `TC5` entries). The three differ among themselves only in the version (and file name). `diff PMIX.mi PMIX250.mi`.

### Records (fields after the type word)
| record | seen as | meaning |
|---|---|---|
| `P id x y` | `P 14 0 0` | point |
| `LIN id colour.. n a.. p1 p2` | `LIN 20 7 0 0 0 3 2 3 4 18 14` | line; `3 2 3 4` = count then attribute ids; two point ids |
| `CIR id .. n a.. p_on p_centre` | `CIR 24 7 0 0 0 3 2 3 4 17 16` | circle: a point on it and the centre |
| `ASSP id 1 text` | `ASSP 4 1 LAYER: 1` | an info text. Layers are these; `ADD_ELEM_INFO` adds another (`material steel`), and the element lists its id |
| `ATNS id name? count ids` | `ATNS 14 SYS:LAYER_SCOPE 1 10` | named sets of infos |
| `ASSE id .. name ...` | see below | a part and its subparts |
| `LED id .. n a.. 1 1 arrow .. x y ...` | `LED 16 7 0 0 0 4 2 3 4 5 1 1 3 8 0 0 25 15 0 45 15 0` | leader line: vertices as x y z (8,0), (25,15), (45,15) |
| `TEX` | `TEX 11 7 0 0 0 4 .. 0.866 -0.5 10  0.5 0.866 10  0 0 1 0 0 hp_i3098_v hp_kanj2_c 0 0 3.5 3.5 0 2.2 0 1 Plain drawing 123 0` | text: 3x3 matrix by rows (rotation and x, y), fonts, height, width, line count, then each line |
| `DSGL` | one straight dimension | linear (also with tolerance) |
| `DDIA` | `DDIA 18 4 8 9 10 7 17 1 40 35 ...` | diameter: element id 17, text place 40,35 |
| `DTA DTF DAF DDA DLA DTV` in `#~41/42` | | dimension settings: text (fonts, height 3.5), format, arrows, ...; `DTV 11 7 0.1 0 1 20.1  3 1` carries the `0.1` tolerance (PDTOL against PDHOR) |

### Parts
`ASSE id 1 n Top 1 0 0 0 0 <children> [ per child: inst 0 0  k attr-ids  part-ASSE-id  a b tx  c d ty  0 0 1  part-number ]`
- PSHARE2: `ASSE 10 1 1 Top 1 0 0 0 0 2  0 0 0 3 2 3 4 9 1 0 80 0 1 0 0 0 1 4  11 0 0 3 2 3 4 9 1 0 0 0 1 0 0 0 1 2`: two placements of the same `ASSE 9` (plate), one moved 80 in x, part numbers 4 and 2. A shared part is stored once. (The split between the per-child leading numbers is a reading, not certain.)
- A subpart is listed in its parent's `ASSE` the same way. Geometry is in the part's own coordinates.

### Units
- The `#~3` header carries the unit after the extents: `A1 1 mm RAD` (PMIX) against `A1 25.4 in RAD` (PINCH): millimetres per unit, then its name.
- Coordinates, sizes and text heights are written in that unit: PINCH (typed after `UNITS INCHES`) has points `2 0.9999999999999998` and a text height `0.1377952755905512` (3.5 mm). Its dimension reads `50.8`: the dimension unit is separate and stayed mm. A reader must apply the factor.
- Angles in records are radians (`RAD`).

## From the finer drawings (testdata/fine/, 31 December 2026); these correct what is above

- **Element record**: `TYPE / id / colour / linetype / width / 0 / n / n attribute ids / data`. `width`: 0 none, positive = pen size (`PENSIZE 0.5` gives `0.5`), negative = line size (`LINESIZE 0.7` gives `-0.7`).
- **Colour**: 0..7 are the eight basic colours. Any other is `65 + (r<<2) + (g<<12) + (b<<22)` with r, g, b 0..255 (seven colours checked, e.g. 0.2 0.4 0.6 = 642146573).
- **Polyline** (`POLYELEM`): a `COC` record in `#~63` naming its elements: `... / kind / 0 / count / ids`. kind 1 = hatch outline, 2 = open polyline, 3 = closed. The elements stay ordinary LIN and FIL records.
- **Hatch pattern** (`HAPP` in `#~41`): `HAPP / id / n / n times (offset, distance, angle, colour, linetype)`. Offset and distance are multiples of the hatch distance, the angle is added to the hatch angle. `HAT` names it as its attribute; `HAT` carries the reference point, angle and distance.
- **Face**: `PFA / id / n / n attributes / HAT id / outer COC id / number of holes / hole COC ids`.
- **ASSE**: `ASSE / id / n / n ids (PSTAT) / name / drawing scale / 0 / 0 / x / y / number of subparts`, then for each subpart `shared-with part id or 0 / 0 / 0 / n / n attribute ids / part id / 3x3 matrix by rows / part number`. x y was (30,20) after moving the part by that and (40,0) after a mirror, else 0 (meaning not settled). `PSTAT / id / 0 / 1` marks a symbol part. A shared part is named `name\`~S`, two unshared copies `name\`~1`, `name\`~2`.
- A move, turn, scale or mirror of a single placed part (`MODIFY PARTS`) changes the coordinates inside it; the matrix stays unit. Only placements of a shared part carry the turn in the matrix.
- **TEX** (after the attribute ids): adjust point 1..9, 3x3 matrix, font, two-byte font, id of the frame record or 0, 0, character width, height, slant (rad), line spacing, filled 0/1, number of lines, then `text / 0` per line. Text is **HP Roman-8**, not Latin-1 (`Ä` is `D8`; the DXF export converts it to Latin-1, except µ, which came out as ø; the IGES export loses accented letters). Symbol-font characters stay between `0E` and `0F`.
- **Frame** (`BAL` in `#~71`): four corners as x y after `0 0 0 0`-style fields, then two numbers: box `2 0`, balloon `2 3.5`, flag `3 4.9985`.
- **LED**: first number after the attributes is the terminator (1 arrow, 2 dot), then 1, the number of vertices and x y z of each. The terminator size is not in `LED`: it is the last number of the `#~3` header (3.5, or 7 after `LEADER_ARROW 7`, in the drawing's unit). This is the number read above as a text height.
- **BSPL**: after the knots comes the number of interpolation points (0 for a control spline), then 7 values per point: point id, curve parameter, five zeros.
- **Not stored**: a layer switched off (`SHOW INFOS ... OFF`) and `HIDE_PART` leave no mark that was found; both show again on loading. A deleted line or part is not in the file. An empty drawing stores and loads.
- The reader now gives colours, widths, layers and info texts, polylines, texts, leaders, hatch patterns and the part tree. Dimensions (`DSGL`, `DDIA`, `DT*`) and `BAL`, `PFA` are still listed as raw fields.

## 1 January 2027 (the last eight drawings in testdata/fine/, and a check of all of them)

- **Covering face** (`HL_GENERATE_FACE`): a `PFA` record with no hatch (`HAT id` = 0), `PFA / id / n / n attributes / HAT id or 0 / outer COC / holes / hole COCs`. Its colour is an info text among the attributes: `ASSP / id / 1 / FACE_COLOR: v`, v decimal. As generated `v = 0x002F2F64` (drawn 47,47,100); after `HL_SET_FACE_COLOR` it is `0x01RRGGBB` (red 33488896, blue 16777471). The hidden-line view that shows it (`HL_REDRAW_MODE`) is not stored. DXF, DWG, IGES and HPGL carry only the outlines.
- **Bitmaps** are inside the MI file, in `#~31` after the preview: `PXMAP / id / 1 (preview: -1) / name / width / height / bits / x1 y1 x2 y2 / 9 numbers / colour count / r g b ... / runs COUNTxINDEX`, index from 1, rows from the top, ending `|~`. The preview is the same record (id 1, name `preview`). Loading `LOAD "file.bmp" 'name' x,y` placed 40 x 20 pixels as 6.77 x 3.39 mm (150 dpi). The exports drop it.
- **Element URL** (`ADD_ELEM_URL`): one more info text, `URL: http://...`. Exports drop it.
- **Scaling unevenly** (`MODIFY AFFINE`) turns a circle into a `BSPL` of order 4, closed, with no interpolation points (on the ellipse within 0.01 % of its radius).
- **ASSE x y** after two `MODIFY PARTS MOVE`, (30,20) then (5,7), is (35,27): the moves add up in it. What it was after a mirror is still not explained.
- A line on another layer lists both `LAYER: 2` and `LAYER: 1`; the `LAYER: 1` is the one that `ATNS SYS:LAYER_SCOPE` names.
- `DSGL` (straight dimension), fields after the attribute ids, from 0: 0..3 point ids, 7 8 place of the number, 20 measured value, 21 value shown (2.362 for an inch dimension).
- An ellipse from `BSPLINE CLOSED` through three points is stored with order 3, not 4.
- A new drawing's `Top` can keep the x y of an earlier one in the same session (seen as -2.517 -14 after `DELETE ALL`); restarting ME10 gives 0 0.

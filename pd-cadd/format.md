# PD CADD 2.1A demo DWG and BLK

The checked program is the 1992 DOS demo by Sundtec Software Systems. The archive is `pdc21a.zip` under `programs/cad_gen` on DiscMaster item 10958. Archive SHA-256 is `8fffa371116126439c27ed65a8e7f3fd7e8bc2170119d07f5a21172014859c0e`. Executable SHA-256 is `a6c68c8cd31551a6ce9be98b8272c269e6c9247d967edf787fca9aed58235d52`. No other version was checked. [Source disc](https://discmaster.textfiles.com/browse/10958)

`tools/pd-cadd.py` decodes the delivered fixtures and all four supplied vendor DWGs to their last byte. The fixtures are in [testdata](../testdata/README.md). The vendor drawings stayed in the workshop source collection.

## DWG recognition and byte order

The file is an uncompressed stream of IEEE 754 binary32 values in little-endian order. This includes the counts, ASCII codes, layer numbers and decimal-places setting. There is no text signature. Use the first three floats, `24000, 4, 1`, as a candidate signature, and check the unit string, bounded counts and exact final length. The first 12 bytes are `00 80 BB 46 00 00 80 40 00 00 80 3F`. The meaning of those three floats is unknown. This is a check for the observed demo layout.

### Header

Offsets are bytes from the start. The names of the three unknown values are deliberately left open.

| Offset | Value | Evidence |
| --- | --- | --- |
| `00` | Observed constant 24000 | All files from the demo and four vendor drawings |
| `04` | Observed constant 4 | Same |
| `08` | Observed constant 1 | Same |
| `0C` | Text width factor | `WIDTH` versus `HEIGHT` changes 1 to 1.75 with `TW` |
| `10` | Text line-spacing factor | `SPACING` versus `BASE` changes 1 to 1.75 with `TL` |
| `14` | Line count `N` | `BASE` and `TWO`. Includes line geometry produced by other tools |
| `18` | View extent minimum X | `BASE`, `ENDX`, `ROUND2`, `HIDE17` |
| `1C` | View extent maximum X | `ENDX` changes the largest X from 93.75 to 111.5 |
| `20` | View extent minimum stored Y | `BASE`, `TWO`, `ROUND` |
| `24` | View extent maximum stored Y | `BASE` and `TWO` |
| `28` | Current text size divided by eight | `SPACING` has size 9 and field 1.125. `HEIGHT` has size 17 and field 2.125 |
| `2C` | Decimal places | `BASE` and `PREC6` differ only here, 3 versus 6 |
| `30` | Length `U` of unit label | `BASE` has 3. `MM` has 2 |
| `34` | `U` successive character codes as floats | `BASE` has 70, 73, 70 (`FIF`). `MM` has 109, 109 (`mm`) |

A hidden-only view stored `32000, 0, 32000, 0` for the four bounds. `HIDE17` uses those bounds while retaining geometry. Text bounds can extend beyond the ink. Fit the decoded geometry if a saved extent is unusable.

**Coordinates checked.** Values increase rightward and downward. The reader keeps them for SVG. For a usual CAD coordinate frame with Y up, negate each stored Y. `BASE` has DI points `(17.25,23.5)` and `(93.75,51.25)` at origin `OR;0,0` and stores `(17.25,-23.5)` and `(93.75,-51.25)`. The stepped outline of `TAB` confirms orientation at a glance. The inch display `FIF` uses inches as its underlying unit. `BASE` and `MM` keep the same magnitudes while their unit labels differ, so the reader must retain the label. The maker's notes say arbitrary unit labels are possible. There is no stored Z coordinate.

### Tables after the unit label

The first table starts at `L = 52 + 4*U`. Fields are columns. The offset of field `j` of entry `i` in an array of `K` entries is `table_start + 4*(j*K+i)` with zero-based indices.

| Location | Table |
| --- | --- |
| `L` | Six columns of `N` floats each for line marks, X1, Y1, X2, Y2 and signed layer |
| `L + 24*N` | One float with text stroke count `T` |
| `L + 24*N + 4` | Five columns of `T` floats each for X1, Y1, X2, Y2 and signed layer |
| `L + 24*N + 4 + 20*T` | One float with circle count `C` |
| `L + 24*N + 8 + 20*T` | Four columns of `C` floats each for centre X, centre Y, radius and signed layer |
| `L + 24*N + 8 + 20*T + 16*C` | End of complete file. No terminator or padding seen |

- **Lines, checked.** `TWO` proves the column arrangement. `BASE` versus `COLOR` changes the mark from 7 to 4 with colour only. `BASE` versus `DASH` changes 7 to about 7.204. Several vendor drawings have the same .204 suffix on other colours. Retain the colour number. The reader uses an approximate VGA palette and an approximate dash pattern. `TWO` reverses the points of the line entered right-to-left. Preserve the file order of points, and avoid using point order to infer how the line was entered.
- **Layers, checked.** `BASE` and `LAYER` use layers 1 and 17. `ROUND` versus `CIRCLAY` confirms the same layer field for circles. `WORDS` versus `WORDLAY` proves the stroke field. `CIRCLAY` versus `HIDE17` changes both 17 values to -17 and changes the saved bounds. On reopening `HIDE17`, both objects were hidden and `LH 500` restored them. Negative text-stroke layers are inferred from the common convention and have not been checked independently.
- **Strokes, checked.** `WORDS` and `WORD2` differ by a single letter and have 31 and 30 strokes. `TURN` stores the turn in the points. `MULTI` stores two lines of lettering in one stroke table. The text itself and the original text anchors were absent from these files. The renderer draws grey strokes directly.
- **Circles, checked.** `ROUND` and `ROUND2` differ in radius, 26.5 versus 31.25, at the same centre. `TWOROUND` proves column order with two centres, two radii and two layers. The circle table has no colour field. The tested circles were grey.
- **Generated geometry, checked.** Relative to their starting drawings, `BOX` adds four line records, `POLY` five, `ARC` 24, `CURVE3` and `CURVE4` 41 each (including an initial zero-length segment), `DOUBLE` four, and `PLACED` four. The dimension `DIM` adds seven ordinary lines and 18 text strokes. The number and arrows survive as finished graphics. No separate curve controls, block link, dimension association, generated-line tags or angle fields were found in these files.
- **Drawing order.** File table order is lines, strokes, circles. Line order matched DI command order in `TWO` and `TAB`. The reader paints in table order. The program's overlap precedence between tables remains untested.

### Incomplete saves

An empty drawing and a circle-only drawing both produced error 83 at Save. After the program exited, each file consisted of a 64-byte header with zero lines and neither trailing count. Loading the empty header displayed a blank drawing in the program. The reader reports missing counts for those failed saves. Keep one ordinary line if the test requires only lettering or a circle.

## BLK symbol library

The successful `STOP.BLK` is a 89-byte ASCII file with CRLF endings. One decimal line count is followed by two text rows per segment. The first row has the line mark. The second has four space-separated coordinates in X1, Y1, X2, Y2 order. Leading or trailing spaces are present. There is no footer, layer column or embedded name in this example. The geometry is local to the picked reference point. In `STOP` the rectilinear local bounds are X 0 to 18, stored Y -11 to 0, despite the rectangle having a nonzero origin in `PREBLOCK`. `PLACED` contains the resolved rotation and position as lines.

The block reloaded after a restart from the program's default `BLK` subdirectory. The drawing was shown with the rectangle placed. Circle-only block save produced a separate unusable result, and the four-line block gives no evidence of a way to store circles as native block records. `DASHPART.BLK` adds a confirmed ASCII dash line mark of `10.204` and loaded as dashed after restart. The two BLK fixtures use the same layout.

## Data Out coordinate list

`DO` writes `SCRIPT\basename.DO` in the private installation. `OFFSETS.DO` is an original 32-byte example with DOS CRLF line endings. Its `OR 25 /-25` header reports the selected origin using internal Y down. The next two rows `40  0` and `50  11` are the relative offsets to points (65, 25) and (75, 36), with Y up. The space padding and the slash in the header are present in the original program output. The example was read back as text in the program's DOS shell. It contains points without line connectivity. The DWG/BLK reader handles the geometry files.

## Checks and remaining questions

The reader's previews match the reopened screen for the orientation, the plate's unequal holes, the arc, the lettering and the dimension. It renders a line-only block at its local origin. Its framing and dash pattern are preview choices. The format still has unknown header constants, unknown record count limits, and untested overlap rules. Hidden stroke sign and other encodings in other versions remain to be checked.

Survey examples are 1 (circle versus faceted curves), 2 (flat coordinates), 3 (units and downward Y), 5 (indexed colour), 7 (stroke lettering), 8 (external block library), 13 (finished dimension graphics), 16 (layer number and sign for visibility), and 30 (keep the unassigned header values). The double-line tool leaves finished lines, so this does not provide a native double-line example for 18. No additional model point was found.

# Dizzy and TDIZZY file formats

Paul Kunkel’s July 1994 DOS executables in the October 1994 Simtel archive were used for these fixtures. The four Dizzy source files are documented in the shipped `DIZZY.TXT` and `TUTOR.TXT`. The layouts of the exports and the behavior below come from new controlled files. In the geometry descriptions, X is easting, Y is northing, plan angles are counterclockwise from X and survey azimuths are clockwise from north. The files have no unit or coordinate system fields.

## Read a file

[read_dizzy.py](read_dizzy.py) uses the Python 3 standard library and prints JSON. It does not modify its inputs. Run these commands from the `new` directory.

```sh
python3 notes/read_dizzy.py testdata/base/ROAD.SEQ
python3 notes/read_dizzy.py testdata/base/ROAD.RD5 --start-point 19
python3 notes/read_dizzy.py testdata/transfer/ROAD.PL5
python3 notes/read_dizzy.py testdata/field-unordered/DIAG.CR5
python3 notes/read_dizzy.py testdata/corner/ANGLE.SEQ --start-station 500
```

The reader dispatches by extension. Use `--format asc` for another coordinate filename extension and `--format roadline` for a Geodimeter roadline without `.RL`. For SEQ and PL5 it searches for a same-stem ASC or CR5 in the same folder or accepts `--points FILE`. Those formats can still be read as references when a coordinate file is unavailable. For RD5, give `--start-point ID` with a companion file to use the actual XY starting point. The default is a local origin of 0,0. For a SEQ reconstruction the default starting station is zero. For RD5 it uses the first template assignment station if present. Override either with `--start-station`.

Records are decoded before plan segments are inferred. RD5 keeps its original string fields in order. Geodimeter keeps all label/value records, including unknown labels. PL5 preserves unknown whole records and does not infer a connecting line across them. The reader handles the record types Dizzy wrote in the tests. In particular, it does not solve newer TDS files with spiral alignments, road templates or widenings. Parsing those unknown RD5 records as raw fields retains them for inspection. Reconstructing from SEQ assumes that a signed PT chooses the long arc, with a CCW tie for exactly 180° and a positive PT. A semicircle supplied only as start, centre and end needs an incoming direction or a separately verified direction to resolve that tie. In the test data all arc directions are determined by the geometry.

## Source files (DIZZY.EXE)

### ASCII coordinates, commonly `.ASC`

CRLF-delimited comma-separated records. Each row is `point,northing,easting,elevation,description`. IDs are positive and below 1,000,000. `-9999` is the missing elevation sentinel. The reader exposes this as JSON `null`. North comes before east. Dizzy's rewrite keeps up to eight fractional places in northing and easting and up to five in elevation. Trailing numeric zeroes are suppressed. The descriptor is space-padded or truncated to 20 bytes. New coordinate labels contain a rounded station, a literal backslash, `Rt` or `Lt` and the magnitude of the horizontal offset. An example is `1+30.00\Lt10.00`. The label is descriptive and is not an exact station/offset encoding.

The initial input is routinely handwritten and the delivered ASC files are the program’s rewrites. The coordinate table includes both the control and generated points in one namespace. Reuse original IDs for SEQ. A missing point number is a gap in the ASC rows. The paired files contain no units, station-origin setting, line selection, operation sequence or offset expression. Save that context separately when needed.

### SEQ (horizontal geometry)

`.SEQ` uses the coordinate file’s stem. It can hold more than one ordered baseline. A period begins a baseline, an asterisk expands an ascending range of IDs and `@` terminates the useful portion of a line. Contiguous physical line ranges select one baseline. A plain positive ID after another endpoint gives a tangent. Read `PC,-RP,PT` as an exact circular curve around the point `RP`. A negative PT selects greater than 180°. Continue the sequence from that endpoint. Radius points are construction points, not travelled vertices. Under a reverse traversal the sign of the turn changes even when the shape in XY is unchanged. The same points can appear in many paths.

Length increases by tangent distance or by radius times absolute sweep. The runtime station of the first point is separate. `corner` was opened with station 500, `field-unordered` with 12.5 and the others with zero. The same file can have distinct coordinate IDs at one location, and at a horizontal angle point the two normals can create two points at the same station and nominal offset.

### PVI (vertical geometry)

Each CSV row is `station,elevation,length` with station in plain numerical units. The elevation is on the intersection of the entering and leaving grade tangents. If length is nonzero, let `s` be the PVI station, `z` its elevation, `L` its curve length, and `g1` and `g2` the adjoining slopes in rise/run. The curve starts at `s-L/2` with elevation `z-g1*L/2`. At distance `d` from that start the elevation is `z-g1*L/2 + g1*d + (g2-g1)*d²/(2*L)`. Outside the curve, use the appropriate tangent. Interior zero-length PVIs preserve an angle. Two increasing-order rows with identical stations can preserve a vertical jump and should stay as two distinct ordered events.

In `base`, station 100 has PVI elevation 110, entering grade 10%, exit grade 0%, and 40 units of curve. The calculated point has elevation 109.5. In `drop`, station 50 has approach elevation 54 and departure elevation 49. Odd stations returned 54 at the break. PL5 exported both elevations at exactly the same XY. The samples at stations 0 and 100 in that case are outside PVI coverage and have the missing elevation sentinel.

### SUP (cross slope)

The stem is the PVI stem. A CSV row is `station,slope,side`, where slope is a signed rise/run and side is 1 for right or −1 for left. Each side has an independent sequence of stations with piecewise linear interpolation. Positive slopes rise outward. Scale the slope by the magnitude of the offset on that side. A vertical-offset command can grade one side while locating the point on the other. The files store the source slope rules and the resulting points, but no formal relation that identifies the operation behind an arbitrary saved coordinate.

`base` and `slope` differ in one source rule. The station 160 right-side slope changes from 0.04 to 0.07. This changes station 130 right-side slope from 0.01 to 0.025. Point 8, placed ten right and graded there, goes from 110.10 to 110.25. Point 10, placed ten left and graded ten right with an additional 0.5, goes from 110.60 to 110.75. The plan coordinates, left-slope point 9 and fixed-slope point 11 are identical. The RD5 right transition records change, the left ones remain equal.

## TDS coordinates (TDIZZY.EXE), `.CR5`

The 1994 executable reads and rewrites 38 header bytes followed by 45-byte point records. Offsets below are zero-based. The 32-bit integers and IEEE binary64 floats are little-endian. The published TDS-48 manual describes the same record size and fields but the starting-point header span in that copy is ambiguous. For TDIZZY, changing the two words and then reading and saving with the executable verified the order here. [TDS-COGO48 User’s Manual, Appendix B](https://www.manualzz.com/doc/4228495/tripod-data-systems-tds-cogo48-cogo-card-user-s-manual)

| Offset | Bytes | Field |
| --- | ---: | --- |
| 0 | 10 | Job name. ASCII in the tested files. |
| 10 | 20 | Other header bytes, preserved by TDIZZY in these files. |
| 30 | 4 | Last or highest point number. TDIZZY reads this for its next point default and updates it. |
| 34 | 4 | First slot for a sequential file, or −1 for a non-sequential file. |
| 38 onward | 45 each | Points, in either ordered slots or physical record order. |

| Point offset | Bytes | Field |
| --- | ---: | --- |
| 0 | 4 | Point number. −1 is a vacant slot. |
| 4 | 8 | Northing. |
| 12 | 8 | Easting. |
| 20 | 8 | Elevation. −9999 for unknown in the samples. |
| 28 | 17 | Descriptor bytes. TDIZZY output can end with spaces or NUL characters. |

`field-sequential/GAP.CR5` has lowest slot 7, highest 13 and an explicitly vacant slot 8. `field-unordered/DIAG.CR5` has highest 23, flag −1 and record order 19, 7, 20, 21, 22, 23. In both cases the coordinate seed was made from scratch and the fixtures are the files updated and saved by TDIZZY. The sequential slot rule and non-sequential ID lookup were confirmed by reading those files and computing from their original controls after a DOSBox-X restart. A version of Survey Pro using a JOB file or a different HP calculator layout may need conversion.

## PC working file, `DIZZY.MT`

This is an internal fixed-width numeric text file, despite the descriptor and NULs in its sparse slots. It is distinct from the binary CR5. The PC executable uses it during a job and truncates it after normal exit. Copying it while writes are pending can leave an incomplete last record. `ascii-gap/DIZZY.MT` is a complete snapshot taken after importing the finished GAP.ASC in a new session. It has a 140-byte header, 70-byte point slots and one trailing space. The header starts with `2CORD`, then a six-character high ID, comma, five-character first ID and comma. It carries the text `COORDINATES IMPORTED FROM ASCII` and a descriptor-width field of 20. CRLF closes the header. The point’s record offset is `140 + 70*(ID-first)`.

Each point has a 17-character N field, comma, 17-character E field, comma, 11-character elevation field, comma, 20 descriptor bytes and CRLF. Implicit empty slots in the example are either spaces and NULs or zero XY, −9999 Z and a blank descriptor. Check both. The particular last space is preserved in the fixture and reported by the reader. It is outside all coordinate slots.

## TDS point lists, `.PL5`

DOS text, no header in the tested files. The copy is only meaningful together with the COGO file used when it was made. Two syntaxes were tested with byte-identical coordinate tables in `base` and `transfer`.

| Kind | Direct copy, PC answer N or TDIZZY | TDS transfer, PC answer Y |
| --- | --- | --- |
| Point | `PT,12` | `PT 12` |
| Curve | `CR,14,15,40,S,L,5,.0000000000000003,0` | `CR 14-15,40,L,S,5,.0000000000000003,0` |

A curve row has a start ID, end ID, radius, horizontal sweep size (`S` short, `L` long), horizontal turn (`L` left, `R` right), and three numerical fields. The transfer form reverses the order of the two flags and hyphenates the IDs. The first two numeric tail fields are entry and departure grades in percent, tested by a change from 10% to zero across the vertical curve. The last field was always zero. The reader keeps it without assigning a meaning. An onset of vertical curvature on a tangent can use a CR row with radius `-1` for a straight line in plan. Its default direction flag has no plan effect. [TDS-48GX Survey Pro User’s Manual, road layout example](https://literature.hpcalc.org/community/tds-48gx-surveypro-um.pdf#page=131)

A PT row continues the chain after the previous endpoint. Redundant PT references at a following CR start are expected. The point list splits the alignment wherever it needs to describe a different combination of horizontal and vertical geometry. Arc pieces retain their radius. In `base` the PL5 adds stations 80 and 120 for the vertical curve limits, uses consecutive arc records for the plan between 100 and 162.831853, and includes the grade break at 220. `major` has one `CR,17,18,50,L,L,0,0,0` for the 270° curve. `right` uses `S,R` for its clockwise short curve. `drop` has adjacent coincident XY points with separate elevations at the discontinuity. Linking them is useful in profile views. No spiral record was emitted.

## TDS roads, `.RD5`

Text sections each begin with a two-letter key and 50 plus signs. Dizzy writes HR, VR, XR, XL, WR and WL in the no-superelevation cases, and additionally SR and SL when the loaded file contains both sides. A later Topcon specification requires eight headers even when unused. Preserve what Dizzy actually wrote. No original instrument was used to check whether every later reader accepts that omission. [Topcon TopSURV Reference Manual, TDS Road](https://www.hgf.vsb.cz/export/sites/hgf/544/.content/galerie-souboru/gpt_7001/TopSURV.pdf#page=235)

| Section | Dizzy records |
| --- | --- |
| HR | `HL,azimuth,length` for a tangent. `HC,azimuth,radius,length,L-or-R` for an arc. Direction is supplied per element. |
| VR | `VG,length,grade`. `VC,length,entry_grade,exit_grade`. Grades are in percent. |
| XR / XL | `RT,hundreds,remainder,TDS_RT` and `LT,hundreds,remainder,TDS_LT`. The starting template station is split into its major and minor fields. |
| SR / SL | `RS` or `LS`, two fields each for start and end stations, start percent, end percent and a final zero. Keep the last field as observed. |
| WR / WL | Empty widening sections in all samples. |

HR azimuths use packed sexagesimal angles written as decimal text. In `DIAG.RD5`, `36.52116315250384718638` means 36°52′11.6315″. Its 50-unit tangent therefore moves 30 east and 40 north, which agrees exactly with the CR5 endpoints, up to floating precision. The later Topcon example shows `-1` where a heading carries forward. This reader supports that on the observed line/arc records, although Dizzy emitted explicit headings. Curves store length along the arc, not chord length.

The TDS solve needs a separate starting point with XY and, for a profile, Z. The final point created in the corresponding coordinate fixture is the starting point for each included RD5. The program writes no road name or start ID into these RD5 files. RT and LT locate the first template assignment in station units. In `corner` the fields `5,00` are station 500, and in `field-unordered` the fields `0,12.5` are station 12.5. The stock template names are references and no template shape is included.

Vertical coverage is not guaranteed by the export. In `base` and `slope`, the VR lengths are 80 + 40 + 100 = 220, although the original PVI data extends to 400 and the plan ends at 262.831853. In `field-unordered` the correctly computed CR5 elevations of 75 to 95 exist while the VR section is empty for a two-PVI grade. In `drop`, the program explicitly warned about a profile that began after the alignment and about the vertical drop. After continuing, it saved a horizontal-only RD5. A reader should retain the reported coverage and avoid assuming a final grade from the PVI unless it is consuming the PVI as a separate source.

## Geodimeter roadline, chosen name such as `.RL`

The exported file contains one `label=value` per line, including its own file name. `15` is that name, `80` is station, `37` is northing and `38` is easting. The `64` signed radius, when present, belongs to the element **leaving** the vertex at which it appears. Negative is left and positive is right. No radius means tangent in the Dizzy output. Vertices are three-decimal text and the precision of distances recomputed from them is limited by that rounding. The Geodimeter manual also specifies label 81 for spiral A. Dizzy produced none and the reader keeps that label if encountered. [Geodimeter CU User Guide, P39 RoadLine](https://manualzilla.com/doc/5669850/geodimeter-cu-user-guide-part-2)

The arc can be reconstructed from the end coordinates, radius and directed turn, with successive station values giving its travelled length to rounding tolerance. `major` shows the writer splitting a 270° arc into two 135° arcs with the same negative radius, inserting an intermediate station. `right` shows a positive radius. Unlike RD5, this file includes the absolute plan coordinates. It has no profile or coordinate-point references. ROADOUT and GEO recognized the local file and asked for a destination name. Successful instrument upload or decoding by instrument firmware was not tested.

## From the one-of-each set (`testdata/fine/`, made 1 January 2027)

- **ASC import truncates.** The PC program loads records into `DIZZY.MT` at offset `140 + 70*(ID-first)`, and each record discards every earlier point with a higher number. Inputs in the order 7,3,12 saved as 3,12. The order 3,12,7,5 saved as 3,5. The order 5,6,2,9,1 saved as 1. Files the program wrote are ascending, so this affects only handwritten input. `fine/records-out-of-order` keeps the input beside the result. The header's first ID was 1 in the runs that were looked at, including `ascii-gap` whose lowest point is 7.
- An empty elevation field in ASC input is saved as 0. A comma inside a description survives, so split a record on its first four commas only. CP437 letters survive in both ASC and CR5. CR5 keeps 17 description bytes, and computed labels there end with NUL, space, NUL.
- TDIZZY left the CR5 record order as it found it (`cr5-arc-left-unordered`: 5,3,1,4,2 for the five controls) and new points followed.
- **180° arcs** in SEQ: positive PT is counterclockwise, negative PT clockwise.
- **Full circle**: `.1 -2 -1` is accepted and computed counterclockwise. RD5 has `HC,180.00000,100,628.3185307179587,L` and is right. PL5 has `CR,12,13,100,L,L,0,0,0` with coincident ends, so the centre cannot be recovered. RL has vertices at stations 0, 314.159 and 628.319, but the middle one is 90° round from the start, not 180°. The reader marks such elements with a `warning`.
- **RL** writes the final vertex record twice when the alignment ends with an arc, once when it ends with a tangent.
- **PL5 CR grades** are filled for pieces of a vertical curve. A full circle on a constant 5% grade had `0,0`, so zeros there do not mean level.
- **RD5 VR** leaves out the tangent after the last vertical curve or grade break. With PVI stations 0,100,200 and a break at 100 it wrote `VG,100,10` alone. With two PVI rows it wrote no record. `everything` stops at station 330 of 500.
- The PC and TDIZZY exports add their points to the coordinate file: the PL5 nodes are labelled `Baseline Point` and the RD5 start point `0+00.00\Rt0.00`, both with zero offsets.

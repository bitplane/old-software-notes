# Softree Terrain 3.111B drawing files

## Evidence and reader scope

The native file is binary `.TER` with a same-basename text `.TLT`. The version word in this distribution's files is 9. The [reader](../tools/read_ter.py) recovers the main feature and point tables, ordinary point comments when the label indexes agree, the breakline flag and spacing, and the calibrated bitmap record variant in the new fixture. It decodes all eight new TERs and the feature/point tables in all 23 TERs installed from this release, including the 10,585-point cable example. Installed files were used privately for comparison.

Run the reader with Python 3. It emits JSON and uses only the standard library.

```sh
python3 tools/read_ter.py testdata/BREAK7.TER
python3 tools/read_ter.py testdata/RASTER.TER --layout testdata/RASTER.TLT
```

The reader does not yet recover the TIN, label formatting (size, angle and whether labels show: NOLABEL, LBLSIZE and LBLANG differ visibly, but the field was not found), curve properties, global style settings, Undo state, or background-terrain and volume relationships. Its full picture is therefore limited to the decoded positions and the known associated records. Keep original files if extending the layout. It does not rewrite TER files.

## Structure checked with known drawings

Offsets are zero based; multibyte quantities below are little endian.

| Offset | Type | Interpretation |
| --- | --- | --- |
| `0x00` | u16 | Version word 9 in every supplied TER tested here. |
| `0x02` | u32 | Size word `0x587`. The first feature record starts at `0x26 + 0x587 = 0x5AD`. |
| `0x06` | u32 | Bytes in the feature table, a multiple of 64. |
| `0x0A` | u32 | Bytes in the point table, a multiple of 32. |
| `0x0E` | u32 | Bytes in the label/feature extension table, a multiple of 64. |
| `0x12–0x25` | five u32 | Additional size words associated with later parts of the file. One consistently reads 52. Some others vary with model data or different saves. Their sum must not be treated as a file-length check; for example, some label or bitmap tutorials report a size bigger than the file. |
| `0x26` | NUL-terminated text | Internal title, e.g. `RIDGE`. |
| `0x45` | repeated records | Early text includes feature/style descriptions such as Sml Stream. Names are 34 bytes apart in these headers. |
| `0x487` | 6 × f32 | Observed drawing extrema X min/max, Y min/max, Z min/max in the new fixtures. |
| `0x4A7` | text | Directory written by the application at save. The new specimens were reopened with this directory blanked. |

The feature table, point table and label table follow one another directly. For the known files, summing the feature point counts consumes exactly the entire point table. Feature names are byte strings compatible with Windows-1252 in the examples. Some bytes following a string's terminator change with editing or saving, even when the drawn data is identical.

### 64-byte feature records

| Offset within record | Type | Interpretation |
| --- | --- | --- |
| 0 | u32 | Number of point records belonging to this feature. Points are in feature-table order. |
| 8 | char[9] | Base name, up to eight characters and a NUL (NAME8 uses all eight). |
| 17 | u32 | Sub-ID, the number in `line-0` (SUBID, BREAKPT, DUP). NAME8 has 7. |
| 21 | u8 flags | `0x01` not connected (NOCONN), `0x02` no elevations (NOELEV; the Z values are still stored), `0x04` breakline, `0x08` hidden (HIDDEN), `0x20` negative area (NEGAREA). |
| 23, 24, 25 | u8 × 3 | Line colour R, G, B. COLOUR is 0,128,0 and NAVY 0,0,128. |
| 27 | u16 | Line type code: 0 solid, 1 dash (LTDASH), `0x0417` for the entry the list calls "47 - Triple" (TRIPLE). |
| 33 | f32 | Plan length. In RIDGE this reads 71.62278 for segments of 40 and √1000 project units. |
| 37 | 6 × f32 | X min/max, Y min/max, Z min/max. |
| 61–63 | 3 × byte | State flags, kept raw by the reader. The last seems to hold selection (0 for a feature that was not selected at save). |

The order of the feature table is the display order: after **Shuffle Display Order, To Back** the moved feature is first (TOBACK against OVERLAP). Reverse rewrites the points in reverse order (REVERSE). Close appends a copy of the first point without a comment (CLOSECMD). A deleted feature leaves the tables (DELETED); its data can remain in records with negative owner.

### 32-byte point records

Offsets 0, 4 and 8 are X, Y and Z as f32, **relative to the `offset=X,Y` line of the .TLT** (section `[Datum]`). Z `-9999` is undefined. Offset 12 is another f32, `point_extra`, meaning unverified. Offset 16 is a u16, the one-based index of the point's comment record; offset 18 is a u16, the one-based index of its attribute record (PTSYM). Zero means none. The final 12 bytes remain unresolved.

UTM.TER holds (0.3, 0.7), (50.1, 0.2), (50.1, 40.6), and UTM.TLT says `offset=500000,5.5e+006`. So a TER without its TLT gives local positions only. The offset is written with six significant digits.

### 64-byte label or extension records

In the checked live records, offsets 0 and 4 are signed i32 indexes for feature and local point. A point of -1 can designate feature-level data. The u16 kind is at offset 8.

- **47** (point index -1) holds a feature's symbol and fill, **48** holds one point's: u16 symbol number at offset 10 (0 none, 1 Square, 7 Circle) and u16 hatch number at offset 12 (`0xFFFF` none, 0 Horizontal, 2 Forward Diagonal, 1117 "stripes 5 (Opaque)", 1118 "stripes 6 (Opaque)").
- **11** is a text label, such as DXF text (DXFENT): i16 angle in degrees at offset 10 (30), text at offset 16.
- **7** is an ordinary point comment in the new files. Text starts at offset 16, in a 26-byte field: at most 25 characters and a NUL (LONGCOM, typed with 62). Text is Windows-1252 (ACCENT). The bytes after the NUL are leftover memory. The reader checks the label's owner and point against the point-table reference before using it.
- **13** is breakline spacing when attached to the feature with point index -1. It is f32 at offset 10, 10 in BREAK and 7 in BREAK7. Each specimen also has an inactive copy of the spacing in a record with negative owner and point. The reader takes the live copy.
- **15** and **16** are two bitmap metadata chunks in RASTER. Concatenate bytes 10 through 41 of kind 15 with the corresponding bytes of kind 16, then stop at the first NUL. The combined fields are X and Y pixel size, reference X and Y, rotation, width and height in pixels, three additional settings, and filename. RASTER reads `1.25000,2.50000,100.0000,200.0000,15.00,80,60,1,0,1,GRID.BMP`. The last three numbers are retained raw; this experiment did not vary corner, washout and display separately. This is an external-image link. The point table contains the footprint including edge midpoints and a final point equal to the first.
- Records with negative owners may contain previous edit state, including feature-name copies, old image placement, and `Undo N`, `Undo C` and `Undo P` markers. Do not turn them into visible labels or active bitmap links. The active geometry can remain the same while the file grows or shrinks after saving again.

### Layouts, print, and interchange

TLT and ILT are Windows-style text with CRLF, bracketed sections, and comma-separated settings where appropriate. Typical TLT sections include `[main]`, `[enabled]`, `[backgrd]`, `[plan]`, `[Status]`, `[multi]`, label and font sections, and named/numbered style sections. In the tested plan, `scale` begins with the scale denominator and `start` is the XY centre of the view; moving the window and saving updates its layout. `TriCalcParms`, `VolumeFile`, and `VolumeTotals` occur in the text layout even on some drawings without a computed terrain. Their presence alone does not establish that the computation was run. Keep dependencies for background terrain and image sub-views where present.

Symbol and linetype libraries use similar text sections. `MARKS.SYM` has numbered `[SymbolN]` sections with a `SymbolDesc` and `SymbolItemN` fields. `STYLES.LIN` has `[LineTypeN]` sections with `LineDesc` and `LineItemN`; styles can also have symbol and text items. The main items contain lists of numeric parameters and geometry. The editor's displayed style number can differ from the section index. The test linetype was saved as `[LineType2]` and displayed as style 26.

The print sample is device-generated PostScript from Windows PSCRIPT via Apple LaserWriter on FILE:. It is a paper view. `GROUND.PS` contains the plan and page annotation. The device-level `0x04` delimiters were kept in the file and stripped from a temporary copy for Ghostscript rendering.

Help defines the Softree Terrain ASCII exchange row as ID (base name and sub-ID), horizontal station, X, Y, Z and comment. ASCII import into GROUND and RAISED verified grouping by consecutive ID and preservation of XYZ and comments. Help says the enabled exporter also replaces delimiters inside a comment with `~`. DXF and Terrain ASCII export are demo-only groups in the tested freeware; the native Save As filter contained only TER.

## Changes needed in the shared drawing model

See the [survey findings](survey.md). The controlled breakline and image cases are representational evidence even without decoding the final TIN or survey calculations. Published fixtures have the path fields treated as described in the [drawing inventory](../testdata/README.md).

## The 2026-12-31 set

The [fine set](../testdata/fine/README.md) has 51 drawings. The reader matches the typed coordinates, names, sub-IDs, comments and attributes in 48 by script; the two circles and the DXF import were checked by their centres and radii. Plan scale, rotation, grid and north arrow are in the TLT (`scale=1000.0,-1.00,-1.00,0,30` for a 30° plan), not in the TER. An empty drawing cannot be saved ("Nothing to save."); deleting every feature and saving gives a TER with empty feature and point tables (ALLGONE).

# Home Builders CAD native projects

Later findings (roofs, labels, free-form surfaces, coverings, column 7) are in [format.md](format.md),
which corrects this page where they differ.

Home Builders CAD 2.0 by Dale Scott-Morris saves a project as four sibling
files with the same basename. The files in [testdata](../testdata/README.md)
are direct 2.0 saves. Each was reopened in a new FS-UAE session. The earlier
two-disk edition uses the same extension family and numeric record width.
The earlier `house1` and `garage` projects were used privately to check
compatibility. They are absent from the fixture set.

## Project set

| Suffix | Contents |
| --- | --- |
| `.COORDINATES` | One comma-separated row of 11 signed decimal integers per item or internal record. Drawing-level item order follows the file order. |
| `.CUSTOM` | Eleven integers per row. Free-form surfaces use this stream for relative shape records. |
| `.TEXT` | Item ID, stored text length and label, one entry per line. Split at the first two commas. |
| `.TYPES` | `0` followed by LF in every sampled project, including a project with nonempty `.CUSTOM`. Keep the stream separately. |

There is no magic prefix or version field in these streams. Newline is byte
`0a`. Empty sidecars in these saves are true zero-byte files. Keep them when
copying a project back into the Amiga. `.uaem` files from the directory mount
are FS-UAE metadata. A project basename can contain hyphens. The Open and
Save As dialogs take the basename without a suffix and a separate Amiga path.

The 2.0 application directly opened the earlier `house1` with all four
files. The earlier `garage` came with only `.COORDINATES` and `.TYPES`.
The 2.0 chooser listed it and the open failed. A copy with zero-byte
`.CUSTOM` and `.TEXT` was opened successfully. The reader preserves the
difference between a missing stream (JSON `null`) and an empty one
(JSON `[]`).

## Coordinate rows

Column numbers below start at 1. These meanings come from controlled saves,
the rulers, the displayed item codes, and comparisons with the earlier disk.
The layout has type-specific exceptions.

| Columns | Interpretation |
| --- | --- |
| 1 | Part or record code. A horizontal 3½-inch wall is `10`. A 24 × 40-inch casement is `35026`. |
| 2–5 | Usually X1, Y1, X2, Y2 in plan, with X to the right and Y down from the reference origin. For symbols and helper rows these can be insertion points or auxiliary bounds. |
| 6 | Size or thickness for the tested elements. `210` is 3½ inches for the wall. `360` is 6 inches for the pad. The actual value can depend on the code. |
| 7 | Parent or reference. `-1` on the stand-alone wall and pad. Both window-related records point to the supporting wall's ID. |
| 8 | Auxiliary type-specific value. Retain it as supplied. On the free-form pad parent it is `1`. |
| 9–10 | Lower and upper elevation for the wall, window and pad. Other types can reuse these slots. |
| 11 | Record ID. IDs can begin above zero and can be sparse. Use the saved ID for joins. |

Distances use 60 units to the inch, or 720 to the foot. For example the
wall spans `18601 - 7141 = 11460` units, which is 15 ft 11 in. 2.0 wrote
the axis-wall positions with a one-unit offset from exact multiples of 60.
Its free-form pad wrote exact multiples of 60. Preserve the stored integers
for round trips. The wall height from the saved row is 97½ in. The
initial view panel separately shows a 0–110 in. viewing interval.

The window adds two rows to the unchanged wall. Code `30000` spans the
24-inch cutout. The symbol record `35026` shares the opening's start and has
equal X/Y endpoints. The vertical interval `2730,5130` is 45½–85½ in.,
a 40-inch difference. The two children both refer to wall ID `16`.
Code `10003` is a label placement in the text fixture. Its tag `19`
joins to the first field of `.TEXT`. The writing code saved `19,7,SAMPLE`
for six visible characters. An extra box-like glyph appeared after the
label on reopen, also seen in the earlier project. It is absent from the
saved label bytes.

### Custom geometry

The free-form pad has a `391` anchor and a `392` child in
`.COORDINATES`. The child refers to ID `0`. The custom stream begins with
`1,0,0,10320,660,0,0,0,-360,0,4`, followed by two rows sharing shape key
`1`. Relative to the anchor `7020,4620`, the saved offsets describe
the next two vertices at `17340,5280` and `13560,11880`. In this case the
first custom row uses code `4` in the last column and gives two points.
The subsequent rows use `5` and give one vertex each in columns 2–3,
with columns 4–5 zero. The display closes the last edge back to the anchor.
The second row repeats the end of the first row. Keep that row and keep
the order. The fields of other custom shape types and the exact role of the
`392` bookkeeping coordinates need more samples.

### Reader

The standard-library [read_hbc.py](../tools/read_hbc.py) accepts a basename or
one companion filename. It looks for its siblings case-insensitively,
preserves all numeric columns, joins no records implicitly, and keeps the
stored label byte count. It decodes labels as Latin-1 to preserve arbitrary
8-bit bytes in JSON. The project text encoding for non-ASCII labels has
not been checked.

```sh
python3 tools/read_hbc.py testdata/wall-window/wall-window.COORDINATES
python3 tools/read_hbc.py testdata/triangle-pad/triangle-pad
```

The reader deliberately exposes the raw `.TYPES` lines for future examples.
It can also read the seven-column `Estimate.file` CSV with `--estimate`.

## Cost and screen files

The stock `cadease.library` is a numeric parts drawing library in the program
folder, despite its Amiga library-like name. `cost.lib` is the separate
editable price table. Its rows contain a leading integer, part number,
material, labor, overhead and units per day as decimal fields, then the
description. The ending codes such as `_LF`, `_SF` and `_EA` describe
the unit of measure. `auditheader` contains the headings for the
printed audit. The disk's example `Estimate.file` has seven columns. They are part
number, description, quantity, material subtotal, labor subtotal, overhead
subtotal and total, in that order. The last four fields are
money in the program's units. This format differs from the editable
price table and the printed report.


**Print Item Cost** wrote a fixed-width, LF-terminated pricing sheet to
`RAM:item.file`. The [wall report](../testdata/wall/wall-item-report.txt)
is a copy of this generated file. Open it as fixed-width text.
The observed item print did not overwrite the supplied `Estimate.file`.
Its example CSV was used only to verify the estimate reader.

The included ScreenSave utility writes Amiga IFF `FORM ILBM` with an
Amiga icon sidecar when it can create one. This is a raster screen
capture. The native project holds the editable object records.

The `wall-window.iff` fixture is a 640 × 200, two-bitplane ILBM with four
palette entries and a ByteRun1-compressed `BODY`. Its chunks are
`BMHD` (20 bytes), `CAMG` (4), `CMAP` (12) and `BODY` (1102).
Its separate Workbench project icon names `:ViewILBM` as the tool.
The IFF was decoded with FFmpeg to confirm the wall and casement.

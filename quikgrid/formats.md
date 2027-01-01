# QuikGrid 3.1 and 5.4 file formats

[Original fixtures and reopen pictures](../testdata/README.md) · [Python reader](read_quikgrid.py)

The fixture bytes were written by QuikGrid, except the metric, geographical and
outline inputs used to create them. The verification covers 3.1 Standard Data in
Windows 3.1 on DOSBox-X and 5.4 in Wine 11 WoW64. A fresh process reopened a native
save from each edition. The other edition also opened each of those metric native
saves. 5.4 reopened its own ER Mapper pair. It rejected 3.1's RAW ER Mapper
definition in its ER Mapper loader. The Python reader opens both variants.
Neither edition has a Surfer or VRML grid-loading command. The DXF and VRML
readback verified the exported entities and meshes as geometry.

## Native QG

The file is ASCII text. The first line is `nx ny [offset [LatLonData]]`.
The counts are numbers of node coordinates, including both endpoints.
If omitted the Z offset is zero. The geographic flag was verified in 5.4.
Each of the X and Y axis lists is explicit. After the header, newlines and empty
lines act as whitespace. Read these numbers in order:

1. Exactly `nx` X positions.
2. Exactly `ny` Y positions.
3. Exactly `nx × ny` stored Z values, with X as the outer loop and Y as the
   inner loop. With zero-based indices the index in this stream is
   `x_index * ny + y_index`.

Mark negative **stored** Z as undefined, then subtract the offset from the
other stored values. Both editions wrote `-99999`, with an exponent in 3.1
(`-9.9999e+04`). The bundled help treats any negative stored value as undefined.
A stored zero can be a valid height. `rise.qg` has offset 2, and its first
stored Z is 0, so southwest is −2. Its centre is stored as 11 and means 9.
The reader checks the declared counts and returns `z_rows[y_index][x_index]`
in the order of the explicit Y and X axes. The generated metric axes in the
fixtures increase east and north. Axis lists are written even if the spacing
is uniform. Keep the lists when converting, since the structure can express
arbitrary coordinates.

3.1 writes scientific notation for floats and blank lines between axis lists.
5.4 uses compact decimal or scientific formatting and extra precision for
coordinates where needed. Both use CRLF in the samples. There is no magic
string. Identify an unknown `.qg` by the header and numeric body counts.
There is no independent unit field. With `LatLonData`, X is signed decimal
longitude, Y is signed decimal latitude, with negative west and south.
`site.qg` and `sitegeo.qg` differ only in that flag. Preserve it independently
of the numeric axes and preserve the raw coordinate sign. The 5.4 display
showed a minus sign with an E suffix at the eastern end of this western grid.

The file holds only the axes, height state, offset and optional geographic
mode. It carries no raw measurements, generator parameters, layer rasters,
title, view, outlines, ramp, labels or contours. When opening the native
file, QuikGrid chooses contour settings again. Stored missing values can
produce a blank surface if no cell has four valid corners. The 5.4
`cutoff.qg` still contains five valid nodes even though its reopened
grid view shows only axes.

## XYZ and auxiliary input text

The metric export is one X Y Z triple per line, in the same X-major, Y-fastest
order when saving a grid. 3.1 wrote scientific notation, 5.4 compact decimal
numbers. Undefined nodes were skipped by default. The 5.4 output options
can include them with a chosen value and can switch from spaces to tabs.
A generic XYZ row has no markers that distinguish an actual measured point,
an interpolated node, a filled gap or a user-selected undefined value.
The file does not describe missing rows, the planned grid shape or the unit.

**Save data points to a file** in 5.4 writes the source measurements in their
existing input order, with the rest of the line used for any point comment.
Neither XYZ format can reconstruct an unobserved node. A new gridding pass
on these triplets can change the results. The reader treats metric XYZ
as points and retains a comment if present. It does not infer a grid from
those points or parse the special geographical text formats. The `.ll` and
`.out` in the sample set are imports, described in the [guide](../guide.md).

## Surfer DSAA

5.4 writes the ASCII variant beginning with `DSAA`. Then come the two
counts, X minimum and maximum, Y minimum and maximum, Z minimum and
maximum, and exactly `nx × ny` elevations. Each row goes west to east
and rows go south to north. This is **X-fastest**, opposite the native
QG stream. It uses the actual heights and has no QG offset. In the 5.4 fixture it
writes more significant digits for interpolated heights than the QG export. The 5.4
default for an undefined value is −99999. Use the chosen marker when
reading a grid exported with a different value. The reader exposes this
through `--grd-null`. Whitespace in the body can include blank lines.
There is no explicit axis list or geographical flag. The fixture is
uniform on each axis. The reader is for the QuikGrid DSAA export, and
does not implement Surfer binary grids.

## ER Mapper raster

The `.ers` is a text header with nested sections of named values. It
names `ERStorage`, a single band of `IEEE4ByteReal`, and `LSBFirst` in
both fixtures. The data is adjacent under the same stem, with no suffix.
There is no header in the payload. It holds exactly 4 bytes per node
as little-endian IEEE single-precision floats. Each row goes west to
east, with the north row first. The null is an actual −99999.0 float.
There is no QG offset to subtract from the raw data.

| | QuikGrid 3.1 | QuikGrid 5.4 |
| --- | --- | --- |
| Coordinate space in the header | RAW / RAW / RAW | WGS84 / LOCAL / EN |
| Registration keys | MetersX, MetersY | Eastings, Northings |
| Test registration | (10, 20), original southwest node | (7.5, 36.875), northwest pixel corner |
| Node coordinates | For these RAW exports, use the registration as the southwest node and step by the two cell dimensions | Add half a cell in X and subtract half a cell in Y to find the northwest node centre |

For the RAW export the 3.1 header writes the step sizes to six decimal
places, so reconstructed coordinates can differ by a few millionths from
X and Y in QG. 5.4 WGS84/LOCAL is the program's generic metric export
header. It does not establish an earth location for arbitrary input
coordinates. Keep the names and raw placement instead of interpreting
LOCAL as a real projection with a known origin.

In both comparisons **the southwest node had −2 in the native file but
0 in the ER Mapper raster**. Except for that node, the defined elevations
match QG to the precision of the text/floats, and the null positions
match exactly. The 3.1 payload even includes other negative heights as
negative floats. It is unsafe to repair this from an ERS pair alone:
one cannot tell whether any particular zero was the true height.
Preserve the emitted value, and prefer native QG for comparison.

## Geometry exports

The DXF fixtures are ASCII pair streams. A group 999 comment precedes
`SECTION/ENTITIES`; the files terminate with `ENDSEC` and `EOF`. There is
no `HEADER` section or stated DXF release. The output coordinates are raw
X, Y, Z, without the camera transform. The 3.1 DXF uses `LINE`. The ordinary
5.4 DXF adds label `TEXT` where applicable. Their groups are model
coordinates, with separate layers `GRID`, `CONTOUR<elevation>`, and
`OUTLINE`. The documented point layer is `SCATDATA`, with optional
suffixes corresponding to contour bins. It is not present in these
exports because the point overlay was off. Decimal points and plus
signs in the elevation suffix are replaced by underscores, and
minus signs by `m`. Read the actual elevation from the entity Z
values when available. The sign replacement also occurs in exponents.

The polyline option in 5.4 emits a `POLYLINE`, its `VERTEX` records,
then `SEQEND`. The 3D flags in the fixture are 8 on the polyline and
32 on its vertices. Some contours retain groups 39/40/41 for
thickness or width. Default labelling leaves gaps and separate
TEXTs. A polyline may contain coincident vertices, and the two
exports can differ at degenerate contours. Preserve the records.

The 5.4 DXF 3DFACE exporter writes two 3D triangles per complete
four-node cell (18 triangles in the fixture), duplicating the third
vertex as the fourth. There is no surface face through a missing node.
The tested scale factor of zero kept the original DXF Z values.
Individual copied grid samples and regular axes cannot always be
recovered from this triangulation. Isolated valid nodes have no faces.

The VRML 1.0 file carries a `Coordinate3` array followed by material
changes and indexed sets. Its indices are zero-based and `-1` ends
a face or an outline stroke. For the fixture the first 25 coordinates
are the grid in X-major order, followed by four axes coordinates and
five outline coordinates. Missing nodes have zero placeholders,
but no face refers to them. Valid grid points are written with the
minimum subtracted even with the scaling factor at zero, so the
same centre reads **Z 9 in 3DFACE and Z 11 in VRML**. The outline Z
values in this export have the same shift. The optional quad output
has nine faces instead of 18, preserving the material and outline
scheme. Read what is emitted and keep QG alongside when original
height datum matters.

## What the second set added (5.4)

Files are in [testdata/fine](../testdata/fine/README.md).

- **QG offset** (third number of line 1) is minus the lowest *input* height as seen
  in every case tried: 0 where the lowest was 0, 25 for a lowest of -25, -0.125 for
  0.125, -7 for a flat surface at 7 (all stored values 0), -40.971 for the scattered
  set (no node is stored as 0 there, since the low input point is between nodes).
  So it can be negative, and `value - offset` still applies.
- **Lat/lon QG** axes carry float noise (`-73.3999999985` for a typed -73.4).
- **ERS: a node stored as 0 in the QG is written to the raster as 0.0**, not as its
  height. This explains the southwest -2 becoming 0 above. In `z-flat.ers` all 20
  nodes are 0 instead of 7.
- **GRD and ERS cannot hold uneven axes** (`axes-uneven`: X 0,1,3,7,15). GRD stores
  the two extents only; ERS takes the first spacing as `Xdimension`.
- **XYZ with View as LatLon on** is `N450 W7330 z`: latitude first, degrees followed
  directly by minutes with no zero padding (`N456` is 45 deg 6 min, `S346` is 34 deg
  6 min, `W7330` is 73 deg 30 min, `S3360` is how -34.0 came out). It cannot be
  split safely, so the reader returns the two tokens as they are (`lat`, `lon`).
  QuikGrid's own Lat/Lon import stopped with `Error interpreting "Lat/Lon number"
  "W7330" at line number 1`; padded `N4506.00 W07330.00` loads.
- **XYZ options:** undefined nodes written with `-99999` or the value typed (`-1`
  in `xyz-tab-null`), tabs in place of spaces. GRD uses the same typed value.
- **DXF:** with grid lines displayed, layer `GRID` holds one LINE per node-to-node
  edge. Displayed data points are `POINT` on `SCATDATA`. Bold contours as polylines
  carry groups 39, 40, 41. A custom label keeps its quotes in group 1 (`"zero"`).
  No colours, outline vertex titles or drawing title are written.
- **3DFACE** heights were not scaled with vertical scale factor 60 and the Output
  Options scale box ticked; the VRML of the same drawing was.
- **Flat surfaces** crash both the 3DFACE and VRML exports under Wine, leaving
  truncated files (`z-flat.3df` is 75 bytes, which the reader rejects).

## Using the reader

From the `new` directory:

```sh
python3 notes/read_quikgrid.py testdata/5.4/rise.qg
python3 notes/read_quikgrid.py testdata/3.1/RISE31.ERS
python3 notes/read_quikgrid.py testdata/5.4/rise.wrl
```

It uses the Python standard library. Numeric grids are returned as
explicit axes and a row matrix with JSON null for undefined nodes. XYZ
returns point records. DXF returns entity types and their ordered values
by group (including separately listed polyline headers and vertices);
it is not a general DXF document reader. VRML returns the exported
coordinates, indexed faces and strokes with RGB, for QuikGrid's one-array
dialect. Both geometry readers consume the original exported records
rather than reconstructing them from the QG.

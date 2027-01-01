# Sailcut CAD 1.2.4 file formats

The specimens came from the Debian i386 executable under Qt 4.8.7. Descriptions were checked against the 1.2.4 source, especially `saildoc.cpp`, `sailworker.cpp`, `panel.cpp` and the `sailwriter-*` files, and against the bundled Handbook's file-format chapter. Lengths and sampled coordinates are in millimetres. The local sail axes are X aft toward the clew, Y up and Z out of the XY plane. On a developed panel Z is zero, and X/Y are in the plane of the cloth.

## XML common structure

`.saildef`, both kinds of `.sail3d`, and `.sailrig` start with `<!DOCTYPE Sailcut>` and have a `CSailDoc` root. The root contains one named object with the kind in the tag. There is no version or units field in these specimens. The writer uses Qt's DOM serialization and emits real values with the default `QString::number` precision (six significant digits, with exponent notation where appropriate). Do not round tiny nonzero values to zero in the reader. Use an XML parser rather than comparing attribute order or whitespace.

Records are grouped by parent. Basic members are `<real name="…" value="…"/>`, with variants `int`, `string` and typed enumeration tags. Points are `CPoint3d` objects with real `x`, `y` and `z` children. A `vector` has a decimal `size` and children whose `name` is their zero-based index as decimal text. The application searches by tag and name. A consumer should use indices rather than XML element order for vectors.

### Sail definition `.saildef`

The only object is `CSailDef` named `saildef`. There are no finished edges, mesh, flattened outlines or preview. Sailcut calculates them when opening the file. These are the stored inputs.

| Members | Meaning |
| --- | --- |
| `sailType`, `sailCut` | Enum tags `enumSailType` and `enumSailCut`. Types `MAINSAIL`, `JIB`, `WING`. Cuts `CROSS`, `TWIST`, `HORIZONTAL`, `VERTICAL`, `RADIAL`, `MITRE`. |
| `LOA`, `foreI`, `foreJ`, `tackX`, `tackY`, `rake` | Overall boat length, fore-triangle height and base, tack distance from stem, tack height and luff rake. |
| `luffL`, `gaffL`, `leechL`, `footL`, `gaffDeg` | Chord lengths of the edges and gaff angle from luff in degrees. |
| `luffR`, `gaffR`, `leechR`, `footR` | Signed maximum edge rounds. |
| `luffRP`, `gaffRP`, `leechRP`, `footRP` | Integer percentages placing the maxima along the edges. The dialog only offers the luff and leech positions in 1.2.4. |
| `clothW`, `seamW`, `leechHemW`, `hemsW` | Cloth width, seam width, leech allowance and other edge allowance. |
| `twistDeg`, `sheetDeg` | Twist and sheeting angles in degrees. |
| `mould` | A `CSailMould` with integer `vertpos` in percent and a `profile` vector of three `CProfile` objects, in bottom, middle, top order. Each has `depth` as a fraction of chord, `kluff`, `kleech`. In the Handbook formula these shape coefficients are AV and AR. The Leech shape control displays 50 times AR. |
| `sailID`, `nbSections`, `nbGores`, `nbLuffGores`, `dihedralDeg` | Identifier, three radial counts and the wing dihedral in degrees. The source reads these added values in one guarded sequence, so an absent earlier item can leave later ones at their defaults. |

Derived area, diagonal, rating widths and corners are calculated. Window sizes and recent paths are in the separate `.sailcutrc`. Its root object is a `CPrefs` named `prefs`. Preferences and print metadata are outside the editable sail definition.

The Mould dialog initializes integer widgets and then copies those values back to the profile. Simply confirming it changed the test sail's bottom `kluff` from 0 to 1 and top `kleech` from 0.03 to 0.02. Opening a definition and exporting it directly leaves those source values intact. Keep the stored real values when decoding.

The original solver is in `sailworker.cpp` with edge, mould and flattening helpers in `sailcalc.cpp`, `sailmould.cpp` and `panel.cpp`. The reader decodes the definition; redraw from it with Sailcut's solver. Distributing the seams changes the sampled 3D panel edges even when the original design surface stays the same.

### Sampled sail `.sail3d`

A `CSail` named `sail` contains a `sailID` and `panel` vector of `CPanel` records. Each panel has `left`, `top`, `right` and `bottom` `CSide` records with a `point` vector. The finished loop goes left forward, top forward, right backward, bottom backward. Corner samples repeat at side joins, and degenerate sides can also repeat points. Samples show 7 points on each short side and 21 on each long side. Use the stored size. There is no stored spline, face table, panel label or explicit neighbour-ID record in this XML.

An integer `hasHems` controls the presence of a second four-sided contour `cutLeft`, `cutTop`, `cutRight`, `cutBottom`. In the tested 3D files its value is 0; it is 1 in the developed files. Developed panels have local origins based on the cut bounds. Stacking or nesting the panels for display is a separate arrangement. Both commands write `.sail3d`; the exported sail IDs carry `(3D)` or `(flat)`, but keep the saved structure and coordinates as the evidence for geometry.

### Rig definition `.sailrig`

A `CRigDef` named `rigdef` has a `rigsail` vector of `CRigSail` objects. Each entry stores a string `filename`, `enumRigSailType` with `SAILDEF` or `SAIL3D`, a point `origin` and a complete nested `CSail` named `sail`. The nested panel points are local and the rig adds the origin once for display. A definition entry keeps the sampled result in the rig. Its editable parameters remain in the original `.saildef`. `Open` uses the nested result. `Reload` rereads the named external source. Preserve both the cached geometry and the source type and filename. The fixture uses basenames in its two source references.

## Plain panel text `.txt`

Both the 3D and flat writers begin with the sail identifier on its own line. Each `===== CPanel : n ====` begins a zero-based panel. Records such as `== CPanelLabel : name ==` introduce a value on the next line. Label values are `name` (string), `height` and `color` (integers), `origin` and `direction` (XYZ triples). Direction is a vector. The generated 3D example uses a zero vector. A `== CSide : left ==` marker introduces point rows `#index<TAB>x<TAB>y<TAB>z`, with the index restarting on every side. The other side names are the same as XML, including the optional four `cut*` sides.

This build uses LF and writes identifiers in the runtime local encoding. The supplied fixtures use ASCII. Both Hand-plotting and TXT use the same values and markers. For the matched four-panel files the byte difference is exactly one extra blank separator after each TXT panel, including the last. The Hand-plotting writer is a placeholder in this release. The coordinate tables for manual plotting come from **Print → development**.

## Carlson plotter `.sp4`

CRLF text. The first line is the fixed phrase `Sailcut Carlson plotter development: Test1`, independent of the sail title. `panel, name, color, x, y, angle, height` supplies a panel label. Rotation is written as zero by this exporter. A `draw` line and then a `cut` line each have a point count and are immediately followed by that many XY pairs. The first column of point rows uses a minimum 16-character left-aligned field. Each circuit is the four sides concatenated in the same traversal order as XML, with repeated join points. The final line is `EOF`. Counts are 56 points per draw or cut circuit in the fixture. There is no Z coordinate.

## ASCII DXF

Each group code and value occupies its own line. In the tested outputs the `HEADER` section is empty, so the writer supplies no `$ACADVER` or units. The numeric layer names start at 1 and correspond to zero-based panels plus one. Layer tables currently contain fixed advertised counts (16 for 2D and 6 for 3D), so find the actual records by `ENDTAB`. Both files end in `0/EOF`.

- **Development DXF** contains a finished `POLYLINE` (ACI 5, blue) and a cut `POLYLINE` (ACI 1, red) per panel. Each has `VERTEX` rows with XY followed by `SEQEND`, with the start point repeated at the end. The writer has already rotated and shifted the panel for the onscreen staggered arrangement and suppressed near-duplicate vertices. Thus this file's positions differ from the local panel coordinates in TXT, XML and SP4.
- **3D DXF** contains `3DFACE` entities, with the third vertex repeated as the fourth for triangles. The exporter tessellates strips between the sampled top and bottom curves, then fills in around the sides. It omits degenerate faces. This is the sampled panel surface, without the deck reference displayed in the main Sailcut views. The four-panel fixture has 208 triangles, 52 on each layer. To preserve seams, group faces by panel layer rather than globally welding all coincident vertices.

## Qt printing

The Qt 4 print dialog in this run offered **Print to File (PDF)** and **Print to File (Postscript)**. These are finished paper views. The examples include the data sheet, projected drawing, and development pages with plotted contours and point-coordinate tables. PDF and PostScript use their standard renderers; the Sailcut reader targets editable and exchange drawing files.

## Seen in the finer set (`testdata/fine/`, 38 definitions, 9 rigs)

- **Placeholder panels.** The wing sails write 23 panel records, of which 13 (indices 5 and 11 to 22) have every coordinate zero. They are in 3D and flat `.sail3d`, TXT and Hand-plotting. In the flat XML they have `hasHems` 0 and no `cut*` sides, while SP4 gives them a zero cut circuit and the flat DXF a polyline pair each (46 polylines, layers 1 to 23, more than the 16 the table advertises). The 3D DXF writes no faces for them (layers 1-5 and 7-11). Skip them, but keep the indices.
- **Cut allowances, cross cut.** The cut line lies `leechHemW` outside the leech (right), `hemsW` outside the luff (left), `seamW` outside the top of a panel and nothing below it, with `hemsW` at the foot and head. Confirmed by changing each value alone.
- **Cross-format agreement.** Per panel, XML, TXT and Hand-plotting hold the same points, and SP4 `draw`/`cut` equal left, top, reversed right, reversed bottom. Flat DXF loops have the same lengths (moved and rotated). The 3D DXF can add an interior vertex that is not a sampled point, used to fan a panel with a degenerate side.
- **Numbers.** Six significant digits everywhere: a typed 1000.123456 is saved as 1000.12. Large values appear as `4e+06`, tiny residues as `1.96027e-13`.
- **Names.** ` (3D)` or ` (flat)` is appended to `sailID` on export. `< > & " '` are escaped by the XML writer and come back intact; non-ASCII text is UTF-8 in XML, and in TXT under a UTF-8 locale.
- **Rigs.** `filename` is the full path picked in the file dialog. Sail order in the `rigsail` vector is the tab order. Origins can be negative. An empty rig is a `rigdef` with an empty vector. A flat `.sail3d` can be added as a source, and its cut sides are stored in the rig.

## Reader

`read_sailcut.py FILE` returns structured JSON. `--summary` gives the record kind and counts. `--svg` previews sampled XML, panel text, SP4 or the two DXFs. The preview stacks panel-local flat outlines for legibility, preserves DXF arrangement, and uses an oblique view for 3D. XML and TXT retain four separate sides including join duplicates. SP4 retains the flattened draw and cut circuits. DXF preserves entities, ACI colours where present and panel layers. No third-party Python packages are needed.

```sh
python3 read_sailcut.py testdata/main.saildef --summary
python3 read_sailcut.py testdata/main-rig.sailrig --summary
python3 read_sailcut.py testdata/main-flat.sail3d --svg > main-flat.svg
```

The fixture README identifies inputs, file origin, reopen method and the separate picture for each file.

## The sail's surface, worked out from a definition (1 January 2027)
Measured from the exported panels of all 38 definitions. Exact for simple sails, within about 2 mm on a full one 3 m tall.

- **Corners, main sail:** tack at (`tackX`, `tackY`). The luff is `luffL` long and its head is `rake` further aft. The gaff leaves the
  head at `gaffDeg` from the luff. The clew is where a foot of `footL` and a leech of `leechL` from the peak meet.
- **Jib:** the tack is on the stay from (0, 0) to (`foreJ`, `foreI`) at the height `tackY`, and the luff runs up the stay. `tackX`, `rake` and
  `gaffDeg` do nothing: its head always rises 10 degrees (checked in the program with three other jibs).
- **Rounds:** two halves of a parabola that meet at the round's position.
- **Depth at a height:** chords are level, from the luff to the leech, both extended past their ends. With t the distance from `vertpos` (0 there,
  1 at the end; heights from tack to peak), the depth is middle + (end - middle) t^2, and `kluff` goes evenly with t. `kleech` stays
  close to the middle one above `vertpos`, and goes with about the root of t below it. That last part is a fit, not a rule.
- **Along a chord:** the second derivative is -((1 - x)^kluff + kleech x), 0 at both ends, scaled so that its greatest height is the depth. The
  gaff itself is straight.
- **Twist:** each chord turns about its luff end by `sheetDeg` + `twistDeg` times its height from clew to peak.
- **Wing:** the half above leans by (180 - `dihedralDeg`) / 2 about the line y = `tackY`, and the other half is its mirror in y = 0.

The rig window opens panels with no width, so any line can be one: its top goes along the line and its bottom comes back. The sides of a panel
can have any number of points.

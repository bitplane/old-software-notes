# Native files and exchange formats

These observations are from the Amiga 2.04.04 writer, its bundled tutorials and the drawings in [testdata](../testdata/list.md). The [reader](../tools/read_dynacadd.py) can dump the measured entity subset as JSON. It accepts `.DPT`, `.PRT`, `.FIG` and the simple DEF 3.0 exports. It stops at unsupported native types. It does not read view settings or older record layouts.

## A part and its sheets

A part named `Marks` has `Marks.PRT` and a `Marks` directory. That directory contains `Sheet.DWG` and `Sheet.DPT` for a sheet named `Sheet`. The `.PRT` holds 3D objects common to the part. The `.DPT` holds objects placed on the 2D sheet. The empty part and sheet streams were both 38 bytes. Adding lines and a circle changed the `.DPT` to 200 bytes and left the `.PRT` unchanged. Adding a face and a sloping line changed the `.PRT` to 338 bytes and left the `.DPT` unchanged. In the mixed drawing, four projections showed the same two 3D objects.

The new `.DWG` files were 19,704 bytes and start with `02 04`. The shipped 19,608-byte default and tutorial settings files start with ASCII `20`. The empty and three-object 2D sheets initially produced identical `.DWG` data. Changes in layer definitions and views change the settings file. The extension is DynaCADD's sheet settings, independent of AutoCAD DWG. No full settings layout was recovered.

## Entity stream

Both the new drawings and bundled tutorials begin with `DYNACADD200`. The first entity offset is 36 and the empty stream ends there with `ff ff`. In the tested `.FIG`, two big-endian doubles starting at offset 12 give the figure origin. The figure retains the source positions of the geometry. Ordinary empty and populated sheet streams had zeroes in that origin space.

The tested records are big-endian and use eight-byte IEEE doubles for geometry. A fixed-size record has a two-byte type and one repeated low type byte, followed by a layer, colour, line style and width index. The last three attribute bytes before the group number remain unassigned here. The group number is two bytes, followed by two more bytes of unknown purpose. The fixed prefix totals 14 bytes. The Curve fixture changed from colour 1, style 0 and width index 0 to colour 3, style 1 and width index 1. The label in the Plate drawing used layer 2. The dimension's seven primitives shared a nonzero group number. The group number was renumbered the next time the drawing was saved.

| Type word | Tested entity | Payload after prefix |
| --- | --- | --- |
| `0001` | 2D point | X, Y |
| `0002` | 2D line | Two XY pairs |
| `0003` | 2D circle | Centre XY, radius twice, rotation, start and end angle |
| `0004` | 2D circular arc | Same as circle, with its own angles |
| `0006` | 2D ellipse | Centre XY, two radii, rotation, start and end angle |
| `0007` | 2D elliptic arc | Same as ellipse; DEF calls it `2D_Ell_Arc` |
| `000b` | 2D filled quadrilateral | Four XY pairs, with the first point repeated for the arrowhead triangles |
| `0066` | 3D line | Two XYZ triples, then four slots of 32 bytes |
| `006f` | 3D face | Four XYZ triples, with the third repeated for a triangle |

Coordinates in the binary stream are in inches even on a centimetre sheet. Multiplication by 2.54 matched the corresponding DEF coordinates within the export's eight-decimal precision. Angles in the binary conic records are radians. The circular arc example has an end angle past a full turn in both the binary and DEF representations.

The four 3D line slots each hold two projected XY pairs when all views are active. A one-view save had recognizable memory-like data in the three unused slots. Creating four views and using Save As made all four slots meaningful without editing the file. The four-view file was reopened after a fresh boot.

For 2D Bézier (`000a`) and B-spline (`0009`), two bytes after the type give a pair count, followed by the repeated type byte and attributes. Two more bytes at offset 16 repeat the count. The XY pairs start at offset 18. Both four-control-point examples have count 5. The final pair in each has a nonzero first value and zero second value and is omitted from the DEF control points. Its purpose is unconfirmed.

For 2D text (`0008`), two bytes after the type give the NUL-inclusive length, then the repeated type byte and attributes. Fifteen doubles start at offset 16. The first six are anchor X, anchor Y, character width, character height, slant and rotation, in that order (slant at offset 48, rotation at 56). The next eight are the four corners of the text box (lower left, lower right, upper left, upper right) and the last was zero. Justification is not stored: centred and right-justified text differ from left text only in the anchor and box, and the anchor is where the lettering starts. A text of several lines is written as one record per line. After the doubles are four bytes, a ten-byte NUL-terminated font name field and a repeated two-byte text length. Then come the text, its NUL and a small trailing field. For the tested strings of 5 and 6 characters the total record size was `153 + 2 * length`, with length including the NUL. The size of the font name slot is fixed and its bytes past the terminator varied in a fresh import and resave of the same label. The reader ignores the padding. The plate fixtures are DEF and DXF because the native writer stored those unused bytes. No font definition was embedded in the tested text records.

## DEF and DXF

DEF 3.0 from this build is LF-delimited text. It starts with a comment and includes a `Version` field of 300. Parameters, views, layers and styles precede the entity blocks. The geometry records have one value per line and are closed by `End`. The file ends with `EOF`. A change from cm at 1:1 to mm at 2:1 changed the two unit digits and the two scale fields in the `***:SB:` comment. It also changed `Units` from 6 to 5 and `Scale` from 1 to 2. The actual model coordinates are converted by ten between these two exports. The `SB` digits agree with the unit and scale settings in both files.

DEF preserves separate circle, arc, ellipse, Bézier and B-spline records. The dimension was exported as four lines, two solids and a text object in one group. The hatching was exported as grouped lines, and the inserted symbol as another group of lines. The DEF included the font's name for text. It did not embed the outlines of the glyphs. DEF import restored the mixed 2D and 3D objects and view layout. The bundled specification says DEF 2.0 is also accepted. A 2.0 exchange drawing was unavailable for a run-time check.

DXF output is ASCII with section and group-code pairs. The tested files have no `$ACADVER` field. The 2D and 3D options export different geometry. The 2D option in the mixed part gave the same entity section as the 2D export before the model was added. Its header had larger `$EXTMAX` coordinates. The 3D DXF had a `3DFACE` and `LINE` from the model. The plate imported through the 2D option with its outline, circles, label and dimension. The 3D DXF imported with a newly framed 3D view showing the triangle and sloping line. Both imports asked about colour conversion. **KEINE** kept the imported colour indices.

## Render formats

The four-disk build also wrote the model face to five formats listed in the transfer dialog. Imagine output is IFF `FORM TDDD`, with extension `.OBJ`. Sculpt output is IFF `FORM SC3D` and uses `.scene`. LightWave output is IFF `FORM LWOB` and uses `.LWO`. VideoScape output begins with ASCII `3DG1` and uses `.GEO`. Caligari output begins with `CALASOBJVERS001` and uses `.sobj`. Vertex data in the VideoScape and LightWave output accounted for the triangle. There is no corresponding import button for these five outputs. Separate render applications were outside the run.

The original disk files were used as reference only. The reader walked both bundled tutorial `.DPT` streams to their terminators. The 2D tutorial has 128 lines, 27 solids, 14 text objects, eight arcs and two circles. The 3D tutorial's sheet adds four 2D lines. Its model part starts with seven readable 3D lines, then reaches an unsupported type at offset `0x556`. Other editions with 10-byte floats, reported in the workshop survey, remain outside this reader's scope.

## Plot, raster and point outputs on Amiga

The [Surfaces fixture](../testdata/list.md#filled-geometry-a-hole-and-device-output) covers output commands outside **Datei-Transfer**. The plotter setup uses a driver with a `.PLT` extension and produces a spool file with `.PFL` on Amiga. The HP-7580 output starts with HP-GL setup and uses `PU` and `PD` paths. DMPL42 uses `U` and `D` records. The Calcomp 907 driver uses STX/CR framing. GEM.PLT writes a `.GEM` VDI metafile with a little-endian version-101 header and a terminal `ffff` opcode. The LaserJet and Epson printer drivers also use the `.PFL` extension, with device-specific raster streams. File extension alone does not determine the spool language.

**OUTPUT PRINTER** with ILBM072 writes a one-plane IFF ILBM with no colormap in the checked file. IMG072 writes a one-plane GEM IMG with a big-endian version-1 header. Both had a 512 × 723 raster. Inverting the palette interpretation of the IFF output made the decoded pixels byte-identical to GEM IMG. **OUTPUT POSTSCRPT** writes direct PostScript instructions in PS mode. EPS adds the EPSF header, a bounding box and a title, and omits `showpage`. The published EPS uses a simple title in place of the emitted Amiga path. Image contents matched after rendering. **OUTPUT POINTFILE** writes `.PTF`. It carries selected point-object coordinates in decimal drawing units with comma delimiters and LF endings. The fixture has exactly three XY rows.

The [offset pair](../testdata/list.md#one-offset-with-native-lettering) retains a native `0008` text record. Its ten-byte font field is `4c 45 52 4f 59 5f 52 00 1b 58`. The final two bytes are outside the NUL-terminated font name. The two sheets have identical settings and the after stream differs only by an appended 70-byte circle record before the terminator.

## Sheet settings (`Sheet.DWG`)

19,704 bytes, starting `02 04`. Two sheets with the same settings are byte for byte the same, so each offset below was found by changing one setting and comparing ([fine](../testdata/fine/README.md)). Big-endian. `read_dynacadd.py` reads these.

| Offset | Type | Meaning |
| --- | --- | --- |
| 2092, 2100 | 2 doubles | page origin X, Y in inches (0, 0 until moved) |
| 2200 | u16 | units code as in DEF: 1 inch, 5 mm, 6 cm |
| 2202, 2210 | 2 doubles | sheet width and height in inches |
| 2218 | double | drawing scale (2.0 for 2:1) |
| 2578 | double | drawing units per inch: 1, 2.54, 25.4 |
| 2708 | u16 | active layer |
| 2718 | u16 x3 | units code, then the two scale numbers (`6 1 1`, `6 2 1` at 2:1) |
| 13678 | text | name of layer 5 (the only layer renamed in the tests) |
| 18286 | 256 bytes | one per layer, 1 = locked |
| 18542 | 256 bytes | one per layer, 1 = on |

`EDITLAYER SELLAYER n` makes n active and clears the "on" byte of every other layer, as the program's help says.

## More from the one-change set

- Style byte: 0 continuous, 1 `HIDDEN`; the long strokes of a `DIMCLINE` centre mark have 60. Width byte: 0, 1, 2 for the buttons 1, 2, 3 (2 tested). Colour byte: the number of the colour button.
- The last two bytes of the 14-byte prefix differ between identical lines in different files; treat them as unused.
- Deleted entities are not kept in the file.
- `BOX`, connected `LINE` and `SOLID` are separate ungrouped records. `POLYGON`, dimensions, hatches (plain lines) and placed figures are groups. A nested figure is flattened: each insertion is one group. `INSERT POLYFIG` gives no group.
- Circle and dimension arrowheads are three concentric small circles at each end (filled dot), ticks are one line, open heads are three lines.
- Angles: an arc from 90 to 360 degrees is stored as 1.5708 and 6.2832; -45 to 45 as -0.7854 and 0.7854.

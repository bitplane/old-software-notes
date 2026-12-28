# Drafix Windows CAD 1.00 file notes

These observations use the files made in the October 1989 editor, with its bundled format-80 and format-100 files as additional checks. The 1990 demonstration disk is a distinct DOS slideshow.

## Native CAD and symbol libraries

The tested writer uses format **100**, tagged **FLOAT** and **SHORT**. This is a 2D, little-endian binary format. Coordinates of the simple geometry below are binary32. Horizontal dimension geometry in the same file is binary64. In the plain inch fixtures the stored coordinates match the model inches. The original CAD and SLB files in the test set retain all bytes emitted by the editor.

The outer envelope is an 8-bit tag and a little-endian 32-bit length **including the five header bytes**. Chunk lists can terminate with five zero bytes. The header at offset zero starts with tag 0A. Its payload is a series of one-byte field codes, one-byte string lengths and string bytes, ending with code zero. Field 0B holds the version as text, 0C the program build, 0D the build date, 0E the program name, 13 the precision indicator, and 14 the integer indicator. These codes are hex. Check the name and header before trusting the extension.

| Tag | Contents observed |
|---|---|
| 0A | File header. In the generated files the whole chunk is 122 bytes. |
| 28 | Drawing settings container. It contains 29 (drawing variables), 2A (layers), 2C, 35 and 2B (database field dictionary among its contents). Retain settings you cannot decode. |
| 50 | Symbol definitions container in CAD. The empty form is 10 bytes including its five-byte end marker. |
| 52 | One symbol definition. Within 50 in CAD, or at the top level in PLATE.SLB. In PLATE, a byte-length name is followed by three zero bytes, then the entities relative to the picked base point. General symbol metadata needs more fixtures. |
| 64 | Drawing entity container. |
| C8 | Entity stream inside 64, grouped by layer. Each begins with a byte-length layer name and ends with a single zero byte. The stream is bounded by the chunk length. |

Layer table entries in the tested 100 files start with kind 1, or kind 2 when a description is present, then a u16 index, a 15-byte fixed name slot, one state byte, and three u16s for default color, width and style. Kind 2 then has a byte-length description. In LAYERLN the original layer has state 04 (active) and DETAIL has 02 (current), color 5, width 3 and style 1. The name slot can contain nonzero bytes after the first NUL. Use the text up to the first NUL for identity, and preserve the rest for a byte-faithful copy. The per-layer streams refer to the names.

### Entity subset

The stream records have type and flags, followed by a property mask and the fields governed by that mask. They are packed consecutively without a general per-entity length. Within the decoded subset mask 01 carries a u16 color value, 04 a u16 style value, 08 an auxiliary u16, 10 an entity-type word, 20 a fill-method word and 40 a pattern word. Interpret the optional words in that order and by record type. The **presence** of a pattern word alone does not establish a fill. Entity flags and property words outside the reader's tested combinations can affect record length.

| Tag | Verified body and caveats |
|---|---|
| 66 | Line. A general line contains start X/Y and end X/Y as four floats. Flags 12 and 22 in the checked files omit the repeated X for a vertical line or repeated Y for a horizontal one. See ONE and the added DETAIL line in LAYERLN. |
| 67 | Arc. Center X/Y, radius, start angle and sweep, all floats. The verified half circle stores start 0 and sweep pi. Keep start and sweep separately. |
| 68 | Circle. Center and radius as three floats. |
| 69 | Point stream with u16 count, then X/Y float pairs. The type word distinguishes open/closed and curve modes. RECT uses 1 (closed), the fitted open control-point record in CURVE uses 16, and SPLINE uses 8 (open spline). HATCH stores type word 3, fill method 2, and pattern 1. ELLIPSE is a closed point stream, with the selected ellipse already polygonized. |
| 6A | Text. LABEL contains position X/Y, height, aspect, angle slot, six more bytes of options, then a u16 byte length followed by the text. |
| 6B | Dimension. DIM's default horizontal annotation stores its two picked reference points and the two dimension-line points as doubles, followed by further values and options. The checked points are (1.5,1), (5.5,1), (1.5,0.5), (5.5,0.5). The on-screen 4.00-inch measure is generated. Some tail bytes vary or have no interpretation yet. |
| 6C | Object placement. PLACED has two instances with insertion X/Y and a byte-length definition name, both at default scale and orientation. XFORM adds a flags-0A instance with two scales, a rotation in radians and an extra four-byte zero field, between X/Y and the name. The untransformed geometry is stored once in the 52 chunk. |

TAGGED and TAGVIS differ by one byte in the tested entity records. The entity-flag bit 04 adds attribute information after the pen fields. The line has a u16 display code, u16 field count, and a byte-length name and value for each field. A display code of 0 became 1 using **Make Visible**, while CODE and A12 remained the same. The dictionary entry in settings gives the field definition. Preserving just the displayed text would lose this association.

The reader prints JSON for the checked early format and emits any undecoded remainder of an entity stream with its exact file offset and bytes in hex. It does not try to resynchronize inside unknown entities. It is an inspector and geometry reader for this fixture set, with a partial layout for older and more varied files. Unknown chunks are indexed by offset and size. It does not convert newer DOUBLE files or infer missing transforms, hatch styling or dimension layout information.

    python3 read_drafix.py ../testdata/ONE.CAD
    python3 read_drafix.py ../testdata/PLATE.SLB

## Exchange and report files

- **POR** is CRLF text. The tested export contains the literal lines header, the output pathname, the save operation, vendor/application lines and two blank lines. Then it has an entity keyword and its numeric row, ending with eof. For ONE, that is line followed by 0 7 0 2 1.5 6.5 4. The last four values are the two endpoints. Only the output pathname line was shortened to a basename in the supplied fixture. Drafix 1.00 reopened that copy.
- **DXF** is CRLF AutoCAD interchange text with group code/value pairs. ONE's output includes HEADER with extents, TABLES, BLOCKS and ENTITIES with one LINE. The file reopened in Drafix, which brought the geometry in on layer 0. Opening POR or DXF gives the document a CAD title in Drafix. Use explicit Save As to choose the next output format.
- **XLS** is a raw Excel 2 BIFF2 sheet. TAGGED.XLS starts with record 0009, length 4, payload 02 00 10 00. Record 0004 carries label cells CODE at row 0 column 0 and A12 at row 1 column 0. The stream ends in record 000A with length zero. The bytes use little-endian record identifiers and lengths. There is no OLE compound-file wrapper.
- **CSV and SDF** are CRLF text. With one Character field, both exports are byte-identical in this test, with the field descriptor CODE C,8.0, a blank line, and the quoted A12 value.
- **DGL** is DOS text for the macro interpreter. The Macro Editor's Save As created empty files on Windows/286 2.11 and Windows 3.0, including when re-saving a loaded macro on Windows 3.0. The drawing Text Editor likewise created an empty .TXT on Windows 3.0. An externally authored DGL source ran and produced MACLINE.CAD. Printer output is delegated to Windows drivers.

## Differences relevant to the shared drawing model

The scroll and screen behavior alone does not identify the native entity class. In the version-100 files inspected here, the fitted curve and spline retain different curve selectors and control points, while an Ellipse - Normal becomes a polygon. Rectangle and patterned hatch share the same point representation, with a fill mode and numbered pattern added to the polygon. The layer description, per-entity dictionary fields, dimension definition points and named reusable symbols all fit capabilities already in the survey. Keep the attribute visibility flag apart from the value. The general survey had not yet recorded these Drafix curve and hatch examples. The examples add verified format coverage for existing concepts. No additional drawing-model requirement was established.

## Slideshow disk

Both images in the downloaded ZIP have identical bytes. The FAT12 disk holds CHOOSE.COM, DEMO.BAT, DEMO.PR2, FXSHOW.EXE and SHOWPART.SLB. DEMO.BAT calls the DOS slideshow runtime FXSHOW with DEMO as its parameter. The SHOWPART.SLB starts with a 240-byte index of little-endian 32-bit offsets, including the file size as the last entry. The first resource begins with GX2 and contains the string wincap. This SLB is a slideshow resource, separate from the CAD editor's 0A/52 symbol library.

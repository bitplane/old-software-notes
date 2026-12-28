# WinRail 5.0 Demo file formats

The [fixtures](../testdata/README.md) come from the German 2001 shareware build. The [reader](read_ral.py) emits one JSON object per RAL, with offsets, placed objects, supported straight primitives and connectors, and the terrain lattice. It uses the Python standard library.

```sh
python3 notes/read_ral.py testdata/LINEBOX.RAL testdata/SLOPED.RAL testdata/TERR2.RAL
```

## RAL container

Little-endian binary, with the signature `SWVer323 1a 00 cd ab` (the eight characters followed by four bytes). Millimetres are model-board units. On the German canvas the ruler y increases downward. Object coordinates and DXF use y upwards. Terrain axes are stored with the canvas y convention.

| Location | Finding |
| --- | --- |
| `0x1e`, `0x22` | Width and height as u32, 4000 × 2000 mm in the default plan and 800 × 700 in SHED3D. |
| `0x193` | 256 layer-name strings. Each starts with a u32 byte length, followed by that many single-byte characters. The reader uses Windows-1252. Default names are 000 through 255. |
| After the layer names | Area record, tag `0x2af8`, followed by a u32 absolute end offset. Two u32 fields follow. The first is 3 in the fixtures. The next is 4 in our plans and 147 in the example. Meaning unresolved. A u32 count of placed objects follows, then the records. |
| Each placed record and recognised child record | Tag u16 and absolute end u32, then the body. Offsets count from byte zero. The length of a record includes its body and any inline child records. Unknown tags can be retained as referenced spans. |
| After the placed records | A 20-byte region in the tested files, the terrain data beginning with the ASCII marker `vers`, then printer-related data. A read-only comparison of the bundled example verified the 123-object run and terrain header on the same layout. |
| Area record's end to EOF | An additional settings suffix. The ordinary flat-plan files have 60 bytes after the declared end. Some of its strings include the flex-track default label and layer. |

Within the common `0x0a14` object revision, `+6` is the u16 revision, `+8` is a u32 object ID, `+20` and `+30` are the 10-byte x and y origin, and `+48` is the count of immediate 2D primitive records starting at `+52`. Other fields include style, labels and properties with several layouts. IDs start at 2 in these tests. Link indices use object order.

### Elements and numbers

| Tag | Checked content |
| --- | --- |
| `0x2725` | The line/wire object. LINE contains one child segment. The rectangular chain in LINEBOX contains four. |
| `0x2713` | A straight primitive. In the 49-byte revision-1 record, extended values at +8, +18, +28, +38 are local start x/y and end x/y. |
| `0x2717` | A placed stock track part. TRACK embeds article Fl-6101, its outline/track primitive and two connector records. The part library does not have to be consulted to get those saved coordinates. |
| `0x2719` | Track primitive within the stock piece. Contains extended numbers and individual i32 drawing coordinates. The reader lists the span. Full decoding is open. |
| `0x271e` | A label record. The tested examples start with revision u16 and byte length u32, then a single-byte string such as Black, Fl-6101 or Shed. Remaining fields differ by label role. |
| `0x2716` | Structure. SHED contains five plan lines, labels and additional data for the 3D object. |
| `0x2729` | Flex track. EASEMENT has one placed record with this tag. The manual describes cubic Bézier control points for flex track. The generated plan embeds a large body, and the curve controls and cached points are still unassigned. |

Extended numbers are little-endian x87 80-bit values, an explicit u64 significand and u16 sign/exponent with exponent bias 16383. A zero has a zero significand. For the horizontal line in LINEBOX, the object origin is (252, −201) and its child runs from (−2, 1) to (398, 1) in local coordinates. The world points are (250, −200) and (650, −200). The box origin is (252, −349). Its closed path runs through (250, −350), (650, −350), (650, −650), (250, −650), and back. The 2D DXF blocks and INSERTs give the same points.

### Track connectors

In the controlled straight track records, the 82-byte `0x2711` revision-8 connector records form a run before a 35-byte suffix. Offsets below are relative to the connector tag.

| Offset | Field |
| --- | --- |
| +8, +18, +28 | Local x, y and outward heading (radians), each x87. Flat Fl-6101 has x = 0 and 200 and headings π and 0. |
| +38, +42 | Mate's endpoint and object, each i32. Both −1 for open ends. The first piece's right connector in JOINED has (0, 1) and the second piece's left connector has (1, 0). |
| +58 | Endpoint z in millimetres, extended. JOINED and INSULATE are 0 at all ends. RAISED is 20 at all ends. SLOPED is 0/10 then 10/20. |
| +69 | Electrical isolation code. Both records of the centre joint change from 0 to 1 in INSULATE and both mate indices are retained. Code 1 draws the two-rail cross. The next two clicks produce complementary single-rail codes (3, 2) in ISOLA and (2, 3) in ISOLB, measured in object order at the joint. |

The two records in JOINED start at `0x8a5` and `0xafb`. Both are 598 bytes. The mirrored references use zero-based file-order index and connector index, not the object ID. A reader should keep the references independently of coincident positions. Put the model-space xy of rotated parts through their placement transform before using them for geometry. This reader reports local connector positions and does not reconstruct arbitrary rotations.

SLOPED illustrates a second relationship. WinRail shortens each **plan** projection to approximately 199.749843554 mm when the z difference is 10 mm, so the nominal 200 mm piece remains 200 mm along the grade. The second part's x origin becomes 599.749843554 mm. A reader can use the stored projection and heights to display the result, and preserve stock shape and length independently when modifying it.

### Terrain, part prices and printer data

At `vers` there is a u32 x-count, that many i32 x positions, a u32 y-count, and that many i32 y positions in canvas coordinates. Then each intersection has a 12-byte cell of i32 z in mm, u32 Windows COLORREF (the low byte is red), and u32 flag. Cells are **column-major**. All y positions in one x column come before the next column. The reader presents them transposed as rows ordered by y.

TERRAIN inserts x = 680 and y = 550 into the board axes, making a 3 × 3 lattice. Its new point has z = 120, colour `0x00008000` (dark green) and flag 0. TERR2 inserts x = 1200 on the same y = 550 row. Its point has z = 60, colour `0x00000080` (dark red) and flag 0. The other new intersections have z = 0 and flag 1. This pair establishes the axis order, colour byte order and cell order. In the editor the colours and heights are interpolated on the rectangular grid. The flag's general meaning remains open.

SHED and PRICE contain identical 2D geometry and the same article `SHED01`. The first changed object byte is at absolute `0x9d5`, in the x87 value starting at `0x9ce`, which changes from 12.50 to 14.50. The rest of the observed differences are after the object record. The object stores a price independently of later edits to the library or the stock file.

The terrain block is followed in these saves by a length-prefixed printer name (Archive), then Windows printer state. It includes the generic printer name again, `Letter`, other DEVMODE-like data and the driver's font list. Bytes in this section can vary across equivalent saves, including several values shaped like in-process addresses. Parsing geometry by differences that run into this block gives false positives. No paths or personal identifiers were found in the submitted saves. Preserve the opaque data for archival use and treat it as untrusted, environment-dependent metadata.

## Companion files

- **BLB**. Compiled component library. SHED.BLB begins with the text `Shareware-Bauteilbibliothek V 3.0` and an end-of-text byte. The following fixed fields include a length-prefixed 16-byte library name `Plain structures` and later a body with the part name and article. The application loads the one-item library and places its separate 2D/3D shapes. Its record bodies and 3D opcodes have not been fully mapped.
- **BDF**. Plain text compiled by PCC or PartComp. SHED.BDF is original ASCII text with CRLF. It declares the library, a building with a rectangle and central line, price 12.50 per package of two, and an 80 mm-high box. The compiler's RTF documents geometry, arcs, connections, prices, parts per package and 3D commands.
- **BESTAND.DBF**. A dBASE III-style file beginning with byte `03`, with a 161-byte header and one 141-byte record in this sample. Field descriptors are ARTNR C(63), BEZ C(63), BESTAND N(6,0) and PREIS N(8,2). Record data begins with an active/deleted marker (space for active), then the four fixed-width values. This row is SHED01, Shed, 3, 14.50. Currency is taken from the Windows setting in the stock dialog. Changing this database had no effect on the old RAL until the Apply Prices command wrote a changed object price.
- **GPL**. Earlier board outline imported as linework, by the manual. No GPL writer was offered in 5.0.
- **HLP**, **CNT**, **RTF** and **TXT**. Help, help table of contents, manuals and release/update or registration notes. They are program resources.

## Exchange and printing

The same RAL was the source for all seven LINEBOX exports. Their selected types came from **Datei → Speichern unter**.

| Type | Observed output |
| --- | --- |
| BMP | 152 × 171 Windows bitmap, 32 stored bits per pixel. |
| PCX | 152 × 171, header starts `0a 05 01 18`. It declares one 24-bit plane and 456 bytes per scanline. Decoding standard PCX byte runs from offset 128 gives 77,976 bytes of RGB pixels, identical to the PNG. WinRail inserted it. Pillow and ImageMagick rejected this one-plane 24-bit variant. |
| JPG | 152 × 171, baseline 3-component JFIF JPEG. |
| PNG | 152 × 171, RGB8. The decoded RGB pixels match BMP. |
| WMF | Placeable Windows metafile with units-per-inch 96 and bounds 0,0 to 260,293. |
| EMF | Windows Enhanced Metafile. |
| DXF | CRLF-delimited text, HEADER with no version declaration, TABLES, BLOCKS and ENTITIES. The line and box are two blocks inserted on layer `000`. Layer colour index 1 renders red in a conventional DXF viewer. The lists contain LINE, TEXT and zero-radius CIRCLE entities. The tested LINEBOX opened with ezdxf. |

Raster cropping cuts the box's last stroke and second label at the bottom of the export. The reopened RAL and DXF show the closed box. Both metafiles carry the active RAL path in the UTF-16 description if the drawing has been named. For these fixtures, WinRail added LINEBOX to an unnamed plan with **Datei → Hinzufügen**, then wrote both metafiles with the description `Unbenannt.ral`. A comparison DXF from the unnamed plan exactly matched the original DXF byte for byte. LibreOffice Draw reopened both metafiles and produced the same picture, including an oversized clipped label in that renderer. The original files and their reopen pictures retain these behaviours.

The Windows FILE: driver route emits PostScript when the default printer is the configured Archive PostScript printer. This output is driver-dependent and can include the RAL pathname and embedded fonts. The labelled scratch print triggered a glyph interpreter error in Ghostscript. PRINT.PS is the unlabelled shed printed from an unnamed plan. It reopened as one Letter page and its job title is `Unbenannt.ral`. The 3D viewer exposes Print and Copy to Clipboard.

## What a CAD interchange model needs to carry

- **Electrical cuts belong to a joined track endpoint.** The survey's points 50 and 68 cover electrical networks and end connections, while point 85 covers turnout paths. WinRail has an additional insulating state on a connection with a specific rail side or both sides. Keep that state next to the endpoint links and, when the two ends have opposite headings, interpret side relative to the corresponding end. INSULATE, ISOLA and ISOLB verify both-rail and both single-rail states. Ordinary DXF lines and circles cannot carry the electrical interpretation.
- **Separate track stock length from installed projection.** Point 67 already covers a climbing curve, and point 68 covers the connected endpoints. SLOPED adds evidence for two quantities on a fixed stock piece. Its nominal length is invariant while its xy projection changes with the endpoint heights. Preserve the stock article, intrinsic geometry and projected positions.
- **Terrain axes can be shared independently of point identities.** The survey's surface and measured-point entries cover general meshes and points. These files carry a rectangular lattice with nonuniform axes, colour and elevation per intersection, plus a cell flag. The two test edits show that a point can introduce a whole column. Preserve both axis arrays, matrix values and the unresolved flags. A triangulated surface can show the result but does not preserve its editing grid.
- **Article quantities can be reported in packs and compared with independent stock.** The survey's parts/price points 86 and 87 cover item costing. Here a single article can have packaging quantity, price per pack and a separate owned quantity keyed by article code. Retain those quantities and currency rather than storing one unqualified price and count.
- The paired 2D/3D parts are another use of point 64. Part geometry, terrain, purchasing data and printer state can all survive in the editable plan or its companion files even when a graphical export contains only strokes and labels.

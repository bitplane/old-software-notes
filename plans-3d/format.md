# Plans native CAD and output formats

The samples on Gary Hale Development's Plans 3D 3.1 demo disk were inspected as bytes and opened in the demo. They are the evidence for the native layout below. The native writer returned the demo notice, so the four native drawings and three fonts used to check the reader are all supplied files. Original drawings in this job were made by Plans itself and are represented by its print and bitmap outputs.

## Native container

All four drawings, including `Exhibit.3d`, and all three stroke fonts have the same IFF `FORM CA2D` envelope. The extension is optional. The samples have no dependable explicit authoring version field. Each chunk starts with a 4-byte ID and a big-endian unsigned 32-bit size excluding the 8-byte header and any odd-length pad byte. A `FORM` size includes its 4-byte form type. In the seven checked files the outer length accounts for the entire file. Geometry uses big-endian IEEE binary32 coordinates. In 2D, X is rightward and Y upward. The tested starting setup and sample labels indicate inches, but the reader exports native coordinates and the file's raw settings without assuming a unit.

| Child of CA2D | Contents |
| --- | --- |
| `FORM PENS` | Shared palette. `DHDR` is a flag word followed by optional 16-bit values. All drawings have four `DPEN` entries with named colours Green, Yellow, Orange and Red, at indices 4–7. Built-in pens can be absent from the saved palette. |
| `FORM LYRS` | Layer header and layer records. Older drawings use `LAYR`, while `Exhibit.3d` uses `ITEM`. Both use the same observed name/index/state field arrangement. |
| `FORM UVAR` | Settings. Chunks seen include `DIRS STYL LTXT LDIM UMSC USNP UEDT UFLG USER DISP PLOT POST PRNT VR3D`. The same ID can mean different things in different forms. |
| `FORM QLST` | Drawing root. `LLST` describes it, then entity and group forms follow in saved order. Nested `QLST` forms can have names or a saved layer even when their children carry no layer of their own. |
| `PFNT` | A stroke font when this is the only chunk in CA2D. The first fields are a 32-bit mask, a counted font name, then glyph data. All three stroke fonts read to their declared payload boundary. Glyph records are opaque to the reader. |

A recurring string layout is a big-endian 32-bit byte count, data including a terminating NUL, then an extra byte when the count is odd. The in-chunk pad is distinct from IFF's chunk padding. Source text uses single-byte characters. The reader decodes them as Latin-1 to preserve positions and degree signs and retains the bytes in hex.

### Palette, layers and groups

- `DPEN` starts with a 32-bit field mask, a name, a 16-bit pen index, then red, green and blue bytes. The extra trailing byte is retained. The palette can be quantized by Amiga screen depth.
- `LAYR` or `ITEM` starts with a 32-bit mask. Bit 0 supplies the name in every observed record, bit 1 supplies a 16-bit layer index and bit 2 a 16-bit state code. An omitted index corresponds to layer 0. State code 2 corresponds to the hidden rows in the native Exhibit layer dialog. `Floorplan` is layer 0 and `3D` is layer 1 in that file.
- `LLST` has a 32-bit mask. Bit 0 supplies a name, and bit 1 a 16-bit layer number. Root names usually match the file name. A name repeated in several node records does not imply shared geometry. The example `BigBranch` contains separate path records for each leaf copy.
- `STYL` starts with a 32-bit mask. The low bits select optional 16-bit layer, pen and pattern values in that order. Observed bit `0x200` selects a binary32 line-width field. Another observed style has `0x10` for an extra 16-bit field and `0x1000` for a float. Their meanings need an isolated save. Preserve styles without filling absent appearance fields until their defaults and inheritance are known.

### 2D geometry

| Form and payload | Layout from the samples |
| --- | --- |
| `QLIN/LINE` | u32 flags, u16 vertex count, then that many XY float pairs. All 986 observed records have flags 2. A repeated first vertex closes an outline. |
| `QLIN/PATH` | u16 path kind, u16 point count, u32 flags, then XY float pairs. `Exhibit.3d` has 265 kind-0 chains and eight kind-1 records with four or five points. Keep kind 1 as control data until its interpolation and end conventions are verified. |
| `QPNT/LPNT` | u32 flags, XY binary32 position and a further float if bit 1 is set. |
| `QCON/LCON` | u32 flags, XY centre, radius, then binary32 fields for bits `0x04`, `0x08`, `0x10`, `0x20` and u16 fields for `0x40`, `0x80`, in ascending order. The first two optional floats behave as start and end angles in radians. Full circles commonly use mask `0x0b` and a final float near 2π. Extra angular/radius and option meanings need controlled samples. |
| `QTXT/LTXT` | u32 flags, XY origin, optional binary32 width, height and slant for bits `0x02`, `0x04`, `0x08`, then the counted text for bit `0x100`. The reader retains the raw string payload and any alignment bytes. |
| `QDIM/LDIM` | Observed records contain a u32 mask, two measured XY points, optional size/format fields, and a trailing pair of XY points on the dimension line. The format variants and angular construction need independent fixtures. `UVAR/LDIM` is a shorter drawing-defaults record. |
| `QLIN/ARWS`, `QCON/ARWS` | Optional arrow metadata. Observed sizes are 6, 14, 16 and 18 bytes. The payload is retained. |

### Meshes and views

Each `FORM QOBJ` in `Exhibit.3d` contains a `STYL` and a `LOBJ`. All 26 mesh records have the following layout.

| Offset in LOBJ payload | Value |
| --- | --- |
| 0 | u32 flags, 7 in the sample. |
| 4 | u16 kind, 1 in the sample. |
| 6 | u16 vertex count. |
| 8 | XYZ binary32 triples. |
| After vertex triples | u32 byte length of the face list. |
| Face list | Repeated u16 face flags, u16 corner count and that many u16, zero-based vertex indices. |

The face list ran exactly to the end in every observed mesh. It contains 429 faces, including triangles, quads and caps with up to 120 corners. Every vertex index is in bounds. One 140-byte record has six vertices in two horizontal rings, two triangular caps and three rectangular faces. These are finished polygon meshes. In the sample the extrusion parameters and a link from the 3D object to an editable 2D source outline were unobserved.

`UVAR/DISP` has a 32-bit mask and three binary32 values for 2D centre X/Y and view scale. `UVAR/VR3D` in Exhibit has a mask of 15 and four floats. The first three are consistent with distance 1000 and two angles in radians. The final zero's role is unresolved. The usable UI controls are distance, theta and phi. The app also produces editable 2D linework from the 3D projection. `UVAR/DIRS` contains drawer and font strings and can preserve original disk paths, so treat it as metadata.

## Reader

Run `python3 read_plans.py PATH` to get a JSON tree. Each node records its location and declared size. Known geometry, pens, layers, groups, views and basic font identification have decoded fields. Unknown chunks, unknown payload parts and IFF padding are retained. A failed field decode is reported on its node. The reader checks chunk boundaries and mesh face indices, and retains nesting and object order. It performs no flattening, rendering or writing.

Checked to the end of all seven supplied files. The four drawing files have 176, 818, 2,257 and 1,382 chunk nodes for BigBranch, SalesRoomElevation, QuadraTrike and Exhibit respectively. The font files each have one PFNT child. No decoded chunk reported a field or bounds error. The most important gaps are glyphs, style inheritance, nonzero PATH kinds, full conic and dimension options, and the external-reference record. The executable recognizes additional chunk IDs that were absent from this set.

## Demo output and imports

The Project and ARexx native save commands, Block Save as, Layers Save, Save drawing as font, Plot, DXF/Draw/DR2D export and 3D DXF/GEO export were tried by their normal UI or documented command. The demo notice prevents those saves. Project → Export → ILBM bitmap opens **Save Screen as IFF**, the same output family as `SaveScreen`. Options → Global Setup → Save rewrites the program’s separate plain-text `Plans-Setup` configuration file.

- **PostScript, Print file** writes a DSC 2.0, page-oriented print job with its own prolog. **EPS** writes an EPSF-2.0 header and prolog. Both records describe paper-space paths. **Illustrator** writes EPSF-1.2 with Illustrator operators and no operator prolog. The three write paths at 72 points per inch at scale 1. In the test rectangle the vertices are on the paper at X=306 and 522, Y=396 and 540. The wider example exceeds the default right boundary and is cut at about X=576, so the right edge is missing.
- **ILBM** is a 640 by 512, 3-bitplane, ByteRun1-compressed IFF screen bitmap in the tested setup. It has `BMHD`, `CMAP` and `BODY`. The CMAP may include more RGB entries than the bitplane count can address. It includes the application chrome, status row, crosshair if shown, and red origin when it is drawn.
- **Read-back** confirmed Plans imports its own screen ILBM as a background. Minimal ASCII AutoCAD R12 LINE and 3DFACE inputs, a small pen-up/pen-down HPGL plot, and a one-face VideoScape `3DG1` GEO also loaded. These independent probes are not native drawing fixtures. PostScript and its variants were checked as print streams, outside Plans.

## Comparison with the shared drawing model

The sample adds evidence for existing points rather than a new survey item. Nested groups and container-level layers fit points 9 and 16. Separate measured and placed dimension lines fit 10 and 13. Named external stroke fonts fit 7 and 8. Finished, indexed polygon meshes fit 22 and 61. Preserve the 2D and 3D view settings separately when retaining program state. Mixed 2D drafting and polygon objects in one drawing is confirmed, but no saved relation between paired 2D outlines and 3D meshes was found. The program can calculate visible linework while retaining the model in memory. There is no native save from this copy to show how a finished hidden-line projection and its source are associated on disk.

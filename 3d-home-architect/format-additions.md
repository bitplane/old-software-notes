# 3D Home Architect 1.1 file formats

These observations use the retail 1.1 editor, its Read Me, the controlled [test plans](../testdata/README.md), and checks against the installed sample and tutorial files. The 1994 presentation has no editable drawing format. The [Python reader](read_plan.py) uses the standard library and emits JSON, one floor or backup per call.

    python3 notes/read_plan.py testdata/SHELL.PL1
    python3 notes/read_plan.py testdata/STOREYS.PL0
    python3 notes/read_plan.py testdata/SHELL.PB1

## Files in a project

| Suffix | Purpose |
| --- | --- |
| PL0, PL1, PL2, PL3, PL4 | Foundation, first, second, third and fourth floor |
| PB0–PB4 | Previous native file for the corresponding floor. The supplied PB1 reopened after copying it with a PL1 suffix. |
| MT0–MT4 | Materials data sidecars by floor. MT1 was generated and its saved price restored on reopen. |
| DXF | ASCII AutoCAD R10 from DXF Current or DXF All |
| WMF | Placeable Windows metafile of a selected region of a plan or rendered view |
| TXT | Tab-separated materials list |
| PS | Optional printer stream from the Windows PSCRIPT driver |
| BAK | PROFILE.BAK is the program's shipped recovery copy of PROFILE.PL1. |

The editor associates floors and material prices by basename and directory. Library files beside the program include LBA/L3A fixtures, LBF/L3F furniture, LBS symbols and older PLB libraries. PLB is a library suffix distinct from the numbered plan floors.

## Native layout

Fields are little-endian. Coordinates and lengths are in inches. X increases rightward and Y upward.

| File offset | Representation | Evidence |
| --- | --- | --- |
| 0 | u16 696 | First record offset, hexadecimal 0x2B8. |
| 2 | u16 30 | Constant on the validated plans. Its version semantics are unknown. |
| 4 | u16 byte length | Complete file length in the controlled and installed plans. Files larger than this field can express were not tested. |
| 6, 8 | u16 wall count and wall slot count | Both match the count on the controlled drawings. Values sometimes differ on bundled plans. The slot interpretation is provisional. |
| 10–15 | Three u16 values | The last changed from 0 to 2 when adding the first doorway, coinciding with the addition of two room records. Field meanings are unconfirmed. |
| 0xF6 | NUL-terminated DOS save path | The editor wrote the full guest path here. The test copies clear the pathname bytes in place, preserving the original length and the following bytes. |

Record framing is three u16s for inclusive size, type and flags or status, followed by the payload. Records can have odd sizes and are packed without alignment padding. The initial type 9 record is 30 bytes long and contains settings. A 60-byte type 9 record is a doorway. Fields inside the records sometimes use unaligned integers and IEEE 754 binary64s. A zero size word marks the end of the drawing-record stream. The footer that follows includes the name **symblib** and electrical outlet definitions even on the single-wall plan. The reader reports the location and size of the footer and the framing of unrecognized drawing records.

Offsets below are relative to the start of the record, including its six-byte header. Binary64 means an eight-byte IEEE floating-point value.

| Type and size | Decoded fields |
| --- | --- |
| 4, 28 | Node X/Y at +6/+14, as binary64s. File order matches the one-based node references on the controlled drawings. |
| 6, 110 or longer | Wall origin at +6/+14, unit direction at +24/+32, and length at +40, as binary64s. The endpoint is origin plus direction times length. Thickness is u16 at +50 divided by 16. End node references at +104/+106 are u16. Additional u16s from +108 up to the final zero word include the intermediate node references for T joints. |
| 9, 60 | Standard door opening. Binary64 centre distance along the parent wall at +6 and width at +14. Opening top and bottom at +30/+32 in 16-bit inch fields. It follows its wall record in the controlled files. |
| 10, 54 | Standard window. Same position, width and height fields as the standard doorway. It follows its wall record. This does not establish the layout of specialized bow, box or bay components. |
| 23, 105 | Room data, with signed area at +17 and a stored point at +27/+35, all binary64. The outside entry has negative area in the test files and can carry the same point as the positive entry. Stored area and point by themselves do not determine a polygon or net usable area. |
| 25, variable | Text anchor X/Y at +6/+14 as binary64s. Byte count at +26, text at +46, then a NUL. The reader approximates ANSI text as Windows-1252. Room labels such as **LIVING AREA** have their own text records. |
| 29, 24 | Foundation setup. Seven consecutive u16 fields from +6 contain wall thickness, wall height, a mode word, footing width, pier diameter, pier depth and maximum pier separation. The controlled foundation used footings. |

Simple openings are associated with the most recent decoded wall, which agrees with the paired plan and DXF in these tests. Some bundled plans use other record types for walls and related objects. The reader reports their record frames. Material flags, join angles, specialized openings, annotation styles, electrical networks, furniture, dimensions and rendering need further decoding.

## Controlled comparisons

- **WALL4** and **WALL6** have the same 123″ centreline from **(-48, 49)** to **(75, 49)**. The editor changed only the thickness word at file offset **0x340** from 64 to 96 and the filename character in the stored path. The cleaned files differ in one byte.
- **ROOM** extends that centreline into a rectangle with the lower side at Y = -33. The centreline dimensions are 123″ × 82″. **DOORWAY** adds a 36″ by 80″ doorway on the lower wall. Its centre is 67″ along that wall from X = 75 toward X = -48, yielding **(8, -33)**.
- **SHELL** adds a 36″ by 36″ window to the upper wall, 55″ from the upper left corner. Its centre is X = 7 with sill at 44″ and head at 80″. The DXF wall gap runs from X = -11 to 25. The door gap runs from X = -10 to 26.
- **STOREYS.PL2** adds a partition at X = 12. The two meeting exterior wall records grow from 110 to 112 bytes and gain intermediate node references. There are six node records and five wall records. **STOREYS.PL0** has derived foundation geometry and a 29/24 settings record for 8″ walls, 24″ height and 18″ footings.

## Exports and sidecars

**DXF.** The header reports AC1006. The test drawings use LINE entities in ENTITIES. BLOCKS defines built-in symbols, including unused ones. Coordinates are in inches, and the wall faces are separate lines interrupted at openings. The reported EXTMIN/EXTMAX extend beyond the tiny SHELL drawing, so use entity extents to fit it. DXF All prefixes layers with FL0–FL4. Floors share XY space, and separating the layers makes them individually visible.

**WMF.** Both exports start with the Aldus placeable signature D7 CD C6 9A. Their placeable bounds use a (0, 0) origin with 1,000 units per inch. The right bound is 6000. The lower bounds are 4598 for the plan and 4778 for the overview.

**Materials.** MT1 was emitted by saving after building the list and changing the plywood subfloor price to $12.50. Rebuilding the list after opening the plan restored the price. The test sidecar is 1,821 bytes and binary. TXT uses CRLF and tabs, with quoting for embedded inch marks and other punctuation. The six columns in these exports are ID, size, description, count, units and price.

**Printing.** The print stream has Ctrl+D framing and a %!PS-Adobe-3.0 body. The Windows PSCRIPT driver printed Floor 1 at Full Page. The printer title gives the model basename and floor.

The reader recognized the 83 bundled plans and the controlled native set, including a backup. It checks header size, each drawing record extent and the terminator. Full semantic reconstruction and broader version coverage remain open.

## Room names and sizes

From the pairs in [testdata/sizes](../testdata/sizes/README.md).

| File offset | Bit | Show Items box |
| --- | --- | --- |
| 0x0F2 | 0x04 | Room Labels |
| 0x0F3 | 0x10 | Area |
| 0x0F3 | 0x20 | Size |

The Size bit is shown by six pairs (0x63 shown, 0x43 hidden; nothing else differs but the file name in the stored path). The other two come from one save each. Area and Size exclude each other in the dialog. The Size bit stays set when Room Labels is unticked, so a reader draws a size only if both are set.

The size text is not in the file. The program computes it for a named room: the extents between the inner wall faces (centreline extents less 4 inches with 4-inch walls), X then Y, rounded to whole inches, written as `20' x 9'10`. For an L-shaped room these are the overall extents. The name is an ordinary type 25 text record, which can be edited (two lines, CR LF) while the room record keeps its name number. The anchor is the middle of the top of the name, and the size line starts about 2.5 character heights below it, lower by one line pitch (1.53 heights) for each further line of the name. A 29-inch room got a character height of 5.0, the larger rooms 7.5.

Room record area: a plan saved straight after drawing had 29768 for a 244 x 122 centreline rectangle. The same plan opened and saved again had 31248 (248 x 126, outer faces) and gained an outside room record (-31248, name 0) and a LIVING AREA text.


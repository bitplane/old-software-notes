# FelixCAD 5 LT Second Edition FLX format notes

The observed writer is Gräbert's English FelixCAD 5 LT Second Edition (2011). The reader beside these notes uses Python's standard library and emits JSON.

```sh
python3 read_flx.py testdata/line_xy.flx
python3 read_flx.py testdata/sheet.flx
```

It reads layers, the block-definition count and the top-level entity stream in the supplied version 9 files. It can read simple point, line, circle, arc, 2D face, single-line text, compact 2D polyline, 3D polyline, one linear dimension layout, simple part insertions and the default paper-space viewport record. Hatch graphics, part geometry referenced by inserts and generated dimension graphics are stored in block records. The reader exposes references and extended data, without expanding those blocks into geometry. For an unsupported entity variant it reports the byte offset and a count of unread entities and exits 1. A malformed or unsupported header exits 2.

## Header and tables

File offsets below are hexadecimal. Numbers are little-endian and XY/XYZ coordinates use IEEE 754 doubles. Strings within the tables and known entity records have a 16-bit byte length. The fixtures contain ASCII strings. The reader uses Windows-1252 for non-ASCII bytes, which remains unverified.

| File offset | Observed field |
| --- | --- |
| `00` | `00 09` followed at `02` by `FCAD 2000` and a NUL. The first two bytes distinguish the observed versions. |
| `28` | Absolute offset into `#RM_VariAg`, pointing at its final `g`. |
| `2C` | Absolute offset of data after `#RM_VporT`, the viewport table. |
| `30` | Absolute offset after `#RM_LtypE`, the linetype table. |
| `34` | Absolute offset after `#RM_LayeR`, the layer table. |
| `38` | Absolute offset after `#RM_StylE` for text styles in ordinary saves. The part-file writer left this field as `FFFFFFFF` even though a marker and empty style table are present. |
| `3C–4C` | Five further offset slots, all `FFFFFFFF` in these files. Earlier FLX data can have values here. |
| `50` | Absolute offset after `#RM_BlocK`. Its opening uint32 is the block-definition count. |
| `54` | Absolute offset after `#RM_EntI#`. Its opening uint32 is the top-level entity count. |
| `58`, `5C` | Thumbnail offset and length. Observed at `0x150`, length `0x3F88`. A 40-byte Windows DIB header describes a 150×100 uncompressed indexed 8-bit image, with a 256-entry palette and 152-byte padded scanlines. There is no 14-byte BMP file header in front of the DIB. |

`FFFFFFFF` is a sentinel in offset fields. Named table tags are case-sensitive byte strings. Ordinary saves end with `GroupDic` and `AppDataDic` markers after the entity stream. The exported part can end immediately after the last entity. A drawing can retain its DOS filename, resource paths, view state and timestamp-like header fields. Some records contain values that vary between otherwise equivalent saves and resemble process-local pointers. These bytes are still part of the original writer output.

The layer table begins with a uint32 count. The observed entries consist of one opaque uint32, four uint16 fields (status, color index, linetype index, layer index) and a length-prefixed name. `layers.flx` demonstrates index 0 for layer `0` and index 1 for `AUX`. A default layer has color 7, which FelixCAD draws white on the black background. AUX has color 4.

There are at least three on-disk variants visible in the installation. The supplied fixtures have `00 09` with `FCAD 2000`. The template `Template.flx` has `00 08` with the same tag. The tutorial `ARC0.FLX` starts with `00 01 FCAD 24.05.95` and places its first main data at `0x58`. FelixCAD opened all three variants. The Python entity reader accepts the version 9 layout.

## Entity stream

An ordinary base header has 16-bit type and flags, optional 16-bit layer index when flag `0x0001` is set, 32-bit handle and a 32-bit raw attributes field. Layer index defaults to zero. The layout example sets `0x0020` and adds a 16-bit layout index following the raw attributes. `0x0080` adds extended data before the entity payload. The observed extended-data records start with a count, then repeat a 16-bit group code and a value of the code's type. In `hatch.flx`, codes in the 1000 range carry strings and triples, 1040 carries doubles, and 1070/1071 carry 16-bit and 32-bit integers. The rectangle's extended data refers to the associative hatch. The hatch has an insertion of its anonymous pattern block with additional extended data such as `ANSI31` and factor 6.

| Type (decimal) | Observed geometry payload |
| --- | --- |
| 1 | Point XYZ and eight further bytes. |
| 2 | Start XYZ, end XYZ. The two line fixtures differ in the first double of the end XYZ tuple, from 45 to 65, while all other geometry coordinates match. |
| 3 | Circle center XYZ and radius. |
| 4 | Arc center XYZ, radius, start and end angles in degrees. The fixture stores 0° and 180°. |
| 6 | Four XYZ points. A triangle repeats its last point in the fourth slot. |
| 7 | Single-line text insertion point, height, rotation in degrees, width factor, oblique angle, alignment point, content and style string, interspersed with opaque fields. The two text fixtures establish rotations of 0° and 35°. |
| 13 | 3D polyline. The tested fixed prefix contains the 16-bit vertex count at byte 70 from the entity start. Four 40-byte vertex records follow, each with its XYZ at byte 16. The last vertex is followed by a two-byte `0x0020` terminator. |
| 18 | The fixture's horizontal dimension, with dimension-line points, two measured XYZ points and references to block `*D0` and style `*UNNAMED`. Other dimension variants are uncharacterized. |
| 23 | Insertion variant 2, with XYZ insertion point and part name. Both `TRIANGLE` insertions use this form. Other scaling and rotation variants are uncharacterized. |
| 26 | The default paper-space viewport in `sheet.flx`, with a 244-byte payload after its paper-space entity header. The settings in that payload are uncharacterized. |
| 28 | Compact 2D polyline. The payload begins with a uint32 vertex count, uint16 variant and 16 bytes preceding the XY pairs. The open fixture uses `0x0004`, closed fixtures use `0x0204`. The ellipse is stored as a closed 255-point polyline. Variable widths and bulges are uncharacterized. |

## Reproducing the run

The original installer was launched in a dedicated Wine 11.0 prefix on Xvfb `:1390`. Xvfb needed `-extension GLX` on this host because the default GLX startup crashed in its NVIDIA EGL library. Run Wine with working 32-bit support. In this workspace's command sandbox, the first WoW64 process died with SIGSYS, before the installer could open. The approved launch outside that process restriction used the same hidden display and a fresh prefix in the job work directory. The normal wizard created `C:\FCAD5LT`. The tested launch from the installed `FCAD_BIN` was `wine ./FCAD5LT.exe`. The evaluation screen reported 30 days remaining and the **Start…** button worked on each tested launch.

The guide draws on the installed `Readme.rtf`, `WhatsNew.rtf`, `FCAD_BIN\Fcad5LT.hlp`, `Fcad5LT.cnt`, `TUTOR\EXERC2\Tutorex.hlp`, the default menu and key files, and the test run. For extracting text from WinHelp, HelpDeco produced RTF. The offline format notes use hex comparisons of program-written files. The DWG/DXF opening checks used the same eight paired DesignCAD fixture revisions and the older FLX checks used FelixCAD's own bundled material. The fixture set consists of the newly drawn files listed in the testdata README. [HelpDeco](https://github.com/pmachapman/helpdeco)

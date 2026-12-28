# CADTERNS file formats

CADTERNS (CADTERNS Custom Clothing Inc., White Rock, BC; "© 1986-2006"), versions 4.0G and 5.0.34,
and the AutoSketch 2.0 demo (Autodesk) that ships with them. `tools/cadterns.py` reads `.ctn`,
`.dxf`, `.mcr`, `.plt`, `CADLAYER.DAT` and `CADMEAS.DAT`; `--png` draws the three drawing kinds.

| File | Written by | Specimens we had |
|---|---|---|
| `.ctn` sloper (v5) | CADTERNS 5 | three, all of a women's sheath (none saved on purpose by us) |
| `.pat` sloper (v4) | CADTERNS 4 | **none**: nothing here says anything about its layout |
| `.dxf` | CADTERNS Pro | four shipped samples and templates |
| `.MCR`, `.PS`, `.PLT` | AutoSketch 2 demo and Windows | our own, `../testdata/` |

## .ctn (version 5 sloper)

A fixed record of **544 bytes**. Little-endian. Text is Windows ANSI, padded with spaces, not
zero-terminated. No magic number and no checksum that we saw. CADTERNS 5 opens one and shows the
values (tried with the first specimen below).

| Offset | Size | Contents |
|---|---|---|
| 0x00 | 5 | apparel: `Women` (men's is presumably `Men  `; no specimen) |
| 0x05 | 8 | date created, `yy-mm-dd` |
| 0x0D | 2 | sloper type, 0-based place in the screen list: 4 = Sheath |
| 0x0F | 7 | sloper type name: `Sheath ` |
| 0x16 | 2 | ease, 0-based place in the list: 0 Precise, 1 Close, 2 Gentle (0 read from the error handler's scratch copy when the Group-pieces crash was checked) |
| 0x18 | 7 | ease name |
| 0x1F | 25 | user's name (the entry box takes more; 25 fit here) |
| 0x38 | 2 | unit: 0 inch, 1 cm |
| 0x3A | 2 | `in` or `cm` |
| 0x3C | 4 | float32, cm per unit: 2.54 or 1.0 |
| 0x40 | 16 x 4 | float32 body measurements, in the file's unit, order below |
| 0x150 | 16 x 4 | float32 ease allotments, **same order**: ease of the value at X is at X + 0x110 |

| # | Measurement | # | Measurement |
|---|---|---|---|
| 0 | height (ease 0) | 8 | back waist length |
| 1 | bust | 9 | waist to hip |
| 2 | hip | 10 | waist to knee |
| 3 | waist | 11 | waist to floor |
| 4 | shoulder | 12 | crotch depth |
| 5 | shoulder to elbow | 13 | not identified (10.385 in the first specimen; not on screen) |
| 6 | shoulder to wrist | 14 | front upper bodice width |
| 7 | midshoulder to bustpoint | 15 | back upper bodice width |

The order is not the order on screen (which is bust, waist, hip, the two upper bodice widths,
shoulder, ...). Values are kept unrounded: eases the screen shows as 0 can be a few hundredths.

Not identified: floats at 0x80-0x90 (5.625, 1.494, 5.19, 5.714, 6.283 in the first specimen), 0xB8,
0xC8, 0x100 (1.08 in two inch files), 0x190-0x1A8, 0x214; all other bytes are zero. Weight and men's
measurements were not located (no specimen with them).

Specimens: (1) the tutorial's sample sheath, `MiniMum`, inch, Close: 49, 27, 28.5, 20.5, 3.625,
10.875, 17.25, 7.75, 12, 7.5, 17.5, 30.25, 8.75, -, 10.625, 9.875, checked against the Measurements
screen after opening the file. (2) and (3) were left by the program's error handler in
`AppData\Roaming\Cadterns\CADCurSloper.ctn` during option testing (inch Gentle and cm Close).

## .dxf (as CADTERNS writes it)

Ordinary ASCII DXF, CR LF, `$ACADVER` **AC1004** (AutoCAD R9), sections HEADER, TABLES (LTYPE,
LAYER, STYLE...), an empty BLOCKS and ENTITIES. **Units are inches**, pieces drawn full size, origin
bottom left; `$LTSCALE` 0.5. Taken from the shipped samples `MiniMum.DXF` and `SUZYQ.DXF` (identical
in 4.0G and 5.0.34); Pro is said to write `name.dxf` beside `name.ctn` at every save.

Entities: `LINE`, `ARC`, `CIRCLE`, `POLYLINE` + `VERTEX` + `SEQEND` (open, curved segments as bulge,
group 42; numbers in vertices are padded with spaces), `TEXT` (style `ROMANS`, height 0.0787, 0.08,
0.118 or 0.12 in, rotation in group 50). No blocks, no dimensions. Colour (62) and line type (6) are
on each entity; in the LAYER table every layer is colour 7 `CONTINUOUS`. Much of the `TEXT` has no
group 6.

`MiniMum.DXF` uses **named layers**, and the table has them in capitals while most entities have
mixed case (`Stitching` / `STITCHING`), so compare without case:

| Layer | Colour | Line type | Holds |
|---|---|---|---|
| GrainLines | 5 | DASHDOT | grain, bust, waist, hip lines |
| Marking | 2 | DASHED | dart-point circles and marks |
| Stitching | 3 | CONTINUOUS | the piece outlines, dart legs, small circles |
| Options, Changes, ArrowHeads, DartEnds | 1 | DOT (ArrowHeads CONTINUOUS) | fold arrows and option lines |
| Facings | 4 | HIDDEN | facing line |
| Logo | 1 | CONTINUOUS | the crescent "C" marks (32 arcs) |
| TEXT | 7 | CONTINUOUS | labels, measurement table, line-type key |

`SUZYQ.DXF` holds the same kind of drawing with **numbered layers** `1`-`6`: 1 grain (colour 5),
2 marking (2), 3 stitching (3), 4 options (1, DOTS), 5 text (7, also the facing and key lines),
6 logo (1). Its table also lists `LAYER01`-`LAYER10` and `7`-`10`.

Text on each piece: `CADTERNS`, `Sheath Sloper`, `Custom Cut for`, `<name> <yy-mm-dd>`, the piece
(`BACK`, `FRONT`, `SHORT FITTED SLEEVE`, `FLAT COLLAR`) and a code `SH000:13:2(4)`. The front
carries lines `BUST:  27  in` / `EASE:  2 1/4 in` for each measurement.

`CADDWGIN.DXF` / `CADDWGCM.DXF` are the title-block templates (inch, cm). `TESTRECT.DXF` (5.0.34
only) is AC1015, saved by AutoCAD with INSERTs and layer `10`: not CADTERNS output.

## CADLAYER.DAT, CADMEAS.DAT

Text, comma separated, beside the program. `CADLAYER.DAT`: a two-line heading, then per line
`name, number, name used, AutoCAD colour number, line type, colour name,`. It maps GrainLines 1,
Marking 2, Stitching 3, Options/Changes/ArrowHeads 4, Text 5, Logo 6, Facings 7, Nodes 8, Cutting 9,
Work 10. The samples do not follow its line types exactly (it says HIDDEN for Stitching).

`CADMEAS.DAT`: per sloper type `type, count, codes...`:
ht height, wg weight, bt bust, ct chest, wt waist, hp hip, st seat, sr shoulder, srlw shoulder to
wrist (the codes are read as such from their place), srrt, srbtP shoulder to bustpoint, BwtL back
waist length, wthp waist to hip, wtkn waist to knee, wtfl waist to floor, chD crotch depth, outS
outseam, inS inseam, svL sleeve length, jcktL jacket length, jcktsvL jacket sleeve length.

## Settings files (text)

- v5 `%APPDATA%\Cadterns\Cadterns.ini`: [Printers], [Paths] (DefSloperFolder, ProgPathname,
  HelpPathname ...), [AutoSketch], [Display] (GapSetting=2, HemSetting=1, SeamSetting=1, DispNodes,
  DrawNodeNos, GroupMode, Overlay, TestSloper, ScreenColors, UnitsSetting=cm), [ScreenColors],
  [LastOpened] RecentFileName(n). Beside it `CADRunLg.txt`, `CADSetLg.txt`, `CADErrLg.txt`,
  `CADCurSloper.ctn`.
- v4 `C:\WINDOWS\CAD4LV.INI`: [Paths] ProgPath, DefSloperPath; [AutoSketch]; [Display] (the same
  keys); [Icon]; [LastOpened].
- `CADTERNS.CFG` / `cadterns.cfg`, `LICENCE.DAT`: licence text and settings, not looked into.
- `SKETCH.INI` (AutoSketch's): CADTERNS sets `DefaultTemplate=cdtrnsin` and the paths.

## .MCR (AutoSketch 2 macro)

Text, CR LF. First line `REM r2.0 - AutoSketch for Windows Release 2.0 Macro File.` Then one command
per line; the lines after a command feed its prompts:

- `POINT x,y` (also used for a typed angle: `POINT 18.92`), `STRING text` with control characters as
  `\nnn` **decimal** (`\013` Enter, `\027` Esc).
- `DRAWLINE` (points in pairs), `DRAWBOX` (two corners), `DRAWCIRCLE` (centre, point on it),
  `DRAWARC` (start, a point on it, end), `DRAWPOLYLINE` and `DRAWCURVE` (points; the last one twice
  ends it), `DRAWELLIPSE` (centre, end of one axis, end of the other), `DRAWPOLYGON` (centre, corner),
  `DRAWPOINT`, `DRAWQUICKTEXT` (point, string), `DRAWHORIZONTALDIMENSION` (from, to, line position).
- `ROTATE`: two window corners, centre, angle (degrees, counter-clockwise).
- `SET COLOR n` (3 = green), `SET LINETYPE n` (1 = dashed), `CURRENTLAYER name`, and around dialog
  settings `SETDWGSETTINGS`, `SETLINETYPE` / `SETLAYER`, `DialogBoxReturn 1`.
- The shipped macros also use `VIEWSLIDE`, `SET SLIDEFILENAME`, `USERINPUT`, `IMPORT`,
  `SET DXFFILENAME`, `SAVEFILEAS`, `ZOOMFULL`, `SETVIEWPREFERENCES`, `PREFERENCES`.

It is a record of actions, not a drawing database: replayed into a new drawing from the same template
it gives the same objects. The reader replays only the commands listed for our files.

## .PLT (HPGL from the Windows 3.1 plotter driver)

No line breaks; commands run together. `IN PS4 CA7 IP DI0,1 SP1 VS PT.3`, then `PA`/`PR` with
`PU`/`PD`. 1016 units to the inch. **A portrait page is turned a quarter**: drawing right = plotter
+y, drawing up = plotter -x. Also used: `SP n` pen = colour, `IP`+`SC`+`CI`/`AA` for circles and
arcs, `IW` window, and **text as device text** (`SI w,h` in cm, `CP0,-.5`, `LB...` ended by 0x03);
the demo stamp and AutoSketch's own stroke lettering are vectors. A file can start with a stray 0x03.
The driver clips at the paper's printable area.

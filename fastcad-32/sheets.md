# FastCAD 32 5.16: print assemblies and view sets in .fcw

From the files in `../testdata/sheets/`, made in pairs that differ in one setting. `python3 -B -I sheets.py FILE...` reads them. The rest of the format is in `../../format.md`. Numbers are little-endian. Offsets are from the start of a block, with its u32 length first.

## Print assembly: block of kind 128

129 bytes, then 362 bytes for each view. One block for each assembly, in the order made (the program's list is alphabetical). In our files the second one follows the first and no other byte changes.

| Offset | Type | Contents | Seen changing in |
|---|---|---|---|
| 0 | u32 | length, 129 + 362 x views | two-names, ../paper2 |
| 4 | u8 | 128 | |
| 26 | text, NUL ends | name (the help allows 31 characters) | two-names |
| 58 | u32 | 0x00007F1F. From here to 119 it has the layout of a Windows DEVMODE from `dmFields` on | |
| 62 | u16 | orientation, 1 portrait, 2 landscape | paper-landscape |
| 64 | u16 | paper size, 1 Letter, 9 A4 | paper-a4 |
| 66, 68 | u16 | paper length and width, 0.1 mm: 2794, 2159 (Letter), 2970, 2099 (A4) | paper-a4 |
| 88 | 32 bytes | paper name, `Letter` or `A4` | paper-a4 |
| 118, 122 | u32 | printable width and height, mm, as turned: 202 x 253, 253 x 202, A4 196 x 270 | paper-landscape, paper-a4 |
| 127 | u16 | number of views | ../paper2 |

Paper values come from the printer driver: ours was a made-up queue with a generic PDF printer's paper list.

One trap when making files: after A4 had been chosen, later assemblies of the same run got the paper name `A4` at 88 while everything else stayed Letter. Restarting cured it. A reader should go by 64 to 68, not by the name.

### A view (offsets from its own start, the first at 129)

| Offset | Type | Contents | Seen changing in |
|---|---|---|---|
| 0 | u32 | 362 | |
| 4 | 4 x f32 | left, bottom, right, top on the paper, mm | paper-landscape, paper-a4, two-names |
| 20 | u32 | what it shows: 0 everything, 1 named view, 2 active window | views-named, views-window |
| 24 | u32 | scaling: 0 fit to page, 1 scale factor | scale-1to2 |
| 28 | f32 | paper distance | scale-3to4 |
| 32 | f32 | drawing distance. Both are 1.0 under fit to page | scale-1to2, scale-1to4 |
| 36 | u16 | bits: 1 frame, 2 print all black | ../paper2 |
| 38 | 32 bytes | name of the named view | views-named |
| 70 | to the end | source drawing, NUL ends | views-all, current-dwg |

The source: `$NAME.FCW` is a drawing in the same folder as the one that holds the assembly. A full path to such a file, typed in Edit View, was saved in this form. `Current Dwg` writes `$` and the name that the drawing has at that moment, so after Save As it still points at the old name. Typed by hand, `$VIEWS.FCW` was saved as `C:\FCAD32D\VIEWS.FCW`, the program's own folder, and the view was empty. Left-over bytes of a longer name can follow the NUL.

## View sets: table 2 (block kind 0, byte 5 = 2)

| Offset | Type | Contents |
|---|---|---|
| 14 | u16 | number of view sets |
| 16 | u16 | the current one, from 0 |
| 18 | | the sets, each with its u32 length first (120 with one window, which is all we have) |

A set, from its own start:

| Offset | Type | Contents | Checked with |
|---|---|---|---|
| 4 | 32 bytes | name of the view set | `unnamed`, `Keep` |
| 36 | u32 | number of windows, 1 | |
| 40, 44 | f32 | width and height of what the window shows | `ZWIN` 1.75,2.75 to 4.25,5.25 gave 2.5, 2.5 |
| 48, 52, 56 | f32 | its centre x, y, z | the same gave 3, 4, 0 |
| 60, 64, 68 | f32 | view rotation XY, YZ, ZX in radians | turnsrc: XY 90 typed in `Z3D`, 1.5708 at 60 |
| 72 | 4 x f32 | 0.1002, 0.0999, 0.8998, 0.9001: probably the window's place on the screen | |
| 92 | text, NUL ends | name of the window, `Unnamed view` until `SVNAME` | `Detail` |

A "named view" is a window name in any view set. The assembly stores only the name.

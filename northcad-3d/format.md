# NorthCAD-3D .N3D: additions to notes/file-format.md

From `new/testdata/` (37 files, each one action away from `axes3`) and from probes: copies of `axes3` with bytes changed by script, then opened and saved in NorthCAD-3D 4.2. Offsets count from 0. All integers are 16-bit, little-endian.

## What had no drawing before this round

Open questions: offset 28; 34; 72 (against 66); 86; 92; 100 to 115; the -1, 1, 0, 0 in a line; the third count; the names.
Kinds of action: snap, changing a line's colour, picking, Erase All, moving the cursor only, F3 to F5 views.
Settings only changed all at once (`settings.n3d`): background, axes, cursor, relative, plane, unit, turn, tip, zoom, pan, move unit, scale factor, new colour, palette, graphics mode.

## Corrections

**Offset 26, cursor.** 1 = small cross, 2 = full-screen lines, as the table says, but **2 is the default**: the first press of T gives 1 (`smallcur`).

**Offset 28 is not a float.** It is two ints. In all our files they are 0 and 16000, which as a float reads 0.25. The samples that shipped with the program (read, not copied) hold at 28, 30: BUILDING, FBPLANE, LRPLANE, TBPLANE, NORTHCAD 0, 16000; GAZEBO 1, 16000; OFFICE 0, 15000; STATION 0, 14000; PYRAMIDS, TEMPLE 0, 12000. Meaning still unknown. A viewing distance for version 8's perspective would fit, but nothing shows it. `n3dlist.py` still prints 28 as a float.

**Offsets 66 and 72** are both cursor positions, stored as X, Z, -Y. Neither is "the last point entered".
- **72**: the cursor as it is now, whatever moved it. This is what the menu shows when the file is opened.
- **66**: the cursor as Lines last left it. Pick Ln and Snap-Pt move 72 only (`pickmove`, `menusnap`). Moving in Lines moves both, with or without placing a point (`curmove`, `add1away`).
- Move and Scale change neither. Erase All sets both to 0,0,0.

**Offset 92** is a "there are lines" flag that the program trusts. 0 after Erase All. A copy of `axes3` with 0 here and three lines in it opened as an empty drawing ("Line: 1"), and saving then wrote 0 lines. **A writer must set 1 when there are lines.**

## Now checked (were "seen" or had one example)

| Offset | What the pairs show |
|---|---|
| 22 | background (`bg4`) |
| 24 | axes, 1 off, 2 on (`grid`) |
| 32 | 2 = relative (`relative`) |
| 36 | first palette entry, for colour 1: 46 to 47 (`pal1`) |
| 78 | colour for new lines (`newcol7`). **In CGA mode it becomes 1** (`cgamode`, was 3) |
| 80 | plane: D goes 2, 3, 1 (`planetb`, `planelr`). F3 and F4 set 1, F5 sets 3 |
| 82 | rotation 0 to 359: two steps left is 340. F3 = 270, F4 = 90 (`vleft`, `vright`) |
| 84 | tip 0 to 359: two steps down is 340. Over 90 is kept as it is (110). F5 = 90 |
| 86 | degrees for each turning step, set with F9 in XYZ VP (`step15`). Now checked |
| 90 | zoom key 4 stores 5 (`zoom4`), so stored = 9 - key |
| 6 to 21 | window: zoom 4 gives -1875 to 1875; one pan right -1000, -3000, 5000, 3000; one pan up -3000, -1000, 3000, 5000 |
| 94 | move unit (`moveu77`) |
| 96 | scale factor (`scale80`) |
| line, +4 | colour: `recolor` differs from `axes3` in byte 150 only |

## Not stored

- A picked line (file identical).
- The choice of All Sides, Height, Width or Length in the Scale Menu.
- The graphics mode: opened and saved in EGA mode, `axes3` comes out identical. CGA changes only offset 78.

## What 4.2 keeps and what it rewrites (probes)

Each was opened and saved.

| Changed in the input | After saving |
|---|---|
| 28, 30 = 1, 15000; 34 = 2000; 100 = 5; 110, 112, 114 = 500, 60, 7 | all kept |
| 102 to 109 = 3, 4, 5, 6 | **rewritten as 2, 2, 2, 2** |
| line 1, +6 to +13 = 2, 3, 4, 5 | kept |
| first name = `test` | kept; the file is 2 bytes longer |
| lines sharing point 1 (4 points for 3 lines) | kept byte for byte, so shared points are accepted |

So the unknown fields of a version 8 file should survive an edit in 4.2, except 102 to 109. That is a deduction: no version 8 file has been tried.

A third count of 1 with no surface data behind it opened without complaint (not saved, so what it did with it isn't known). A file with a broken string length among the names stopped the program with `Internal error 106. Press a key.`

## Still open

The meaning of 28 to 31, 34, 100 to 115, and of line +6 to +13; how surfaces are stored; names of objects and groups. None can be set from 4.2's menus, as far as we found. The limit of 3000 lines wasn't tried.

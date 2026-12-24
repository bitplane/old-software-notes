# NorthCAD-3D drawings (.N3D)

Worked out from drawings of our own, saved by NorthCAD-3D 4.2 (shareware, April 1991), and compared with the ten drawings that came with it. No page for this format was found in the formats repo.

The version that was sold, 8, uses the same files, and its surfaces, objects and groups are in them too. We don't have version 8, and no known drawing holds a surface. So **how surfaces are stored is not known**.

## In short

Little-endian, no compression, one block after another with nothing between:

1. a header of 116 bytes, always the same size
2. a count, then the lines, 14 bytes each
3. a count, then the points, 6 bytes each
4. a count, 0 in every known file (probably surfaces)
5. 120 short names
6. sometimes, leftover bytes from an older save

A string is a 16-bit length, then that many bytes. All whole numbers are 16-bit signed. Floats are 32-bit IEEE.

## Header

**Checked** means that the setting was changed in the program and this value changed with it. **Seen** means that the value is there and its meaning is a guess, or not known.

| Offset | Type | Checked? | What |
|---|---|---|---|
| 0 | string | seen | always `Ver8` (`04 00 56 65 72 38`), from 4.2 as well. Good for recognising the file |
| 6 | 4 floats | checked | the window that shows: left, bottom, right, top. -3000, -3000, 3000, 3000 when not zoomed |
| 22 | int | checked | background colour, 0 to 15 |
| 24 | int | checked | axes grid: 1 off, 2 on |
| 26 | int | checked | cursor: 1 small cross, 2 full screen |
| 28 | float | seen | 0.25 in ours, much smaller in some of the samples. Not known |
| 32 | int | checked | coordinates shown: 1 absolute, 2 relative |
| 34 | int | seen | 1000, but 2000 in STATION. Not known |
| 36 | 15 ints | checked | palette numbers, 0 to 63, for colours 1 to 15. Colour 0 is always black and isn't stored |
| 66 | 3 ints | checked | cursor, as X, Z, -Y |
| 72 | 3 ints | seen | the same as the cursor in all but STATION. Probably the last point entered |
| 78 | int | checked | colour for new lines, 0 to 15 |
| 80 | int | checked | drawing plane: 1 Left-Right, 2 Front-Back, 3 Top-Bottom |
| 82 | int | checked | view: rotation in degrees, 0 to 359 |
| 84 | int | checked | view: tip in degrees |
| 86 | int | seen | degrees for each step when turning. 10 in ours, which is what the screen shows |
| 88 | int | checked | drawing unit, 1 to 500 |
| 90 | int | checked | zoom: 8 is the program's level 1 (all), and 1 is its level 8 (closest) |
| 92 | int | checked | 0 with no lines, 1 with lines |
| 94 | int | checked | move unit |
| 96 | float | checked | scale factor |
| 100 | int | seen | -1 |
| 102 | 4 ints | seen | 2, 2, 2, 2 |
| 110 | int | seen | 1000, but 500 in GAZEBO |
| 112 | int | seen | 50 |
| 114 | int | seen | 1 in ours, 1 to 17 in the samples. Perhaps the object being worked on in version 8 |

The window is 750 units wide for each step of the number at 90, so 750 at the closest zoom and 6000 at the widest. Panning moves it by a third of its width.

## Lines

An int with the number of lines, at 116, then 14 bytes for each:

| Offset | Type | Checked? | What |
|---|---|---|---|
| 0 | int | checked | number of the first point, counting from 1 |
| 2 | int | checked | number of the second point |
| 4 | int | checked | colour, 0 to 15 |
| 6 | int | seen | -1 everywhere. Perhaps a surface, with -1 for none |
| 8 | int | seen | 1 everywhere. Perhaps the object, with 1 as the first |
| 10 | 2 ints | seen | 0, 0 |

Lines never share points, even when they were drawn joined up. Line 1 has points 1 and 2, line 2 has points 3 and 4, and so on, in our files and in all the samples. A reader should still use the numbers. Erasing a line takes out its two points and renumbers the rest. Lines stay in the order that they were drawn.

A line can have both ends in the same place, and colour 0 is a real colour: such lines are drawn in black.

## Points

An int with the number of points, then three ints for each: **X, Z, -Y**.

- The order isn't X, Y, Z. The height comes second.
- The third number is Y with its sign turned round. The program shows Y going away from the viewer, and stores it coming towards them.
- So 0, 2000, 0 on the screen is stored as `0, 0, -2000`. Checked on every axis, and with 123, -456, 789.

Everything is between -7000 and 7000, in units with no real size. There is nothing in the file to say what a unit is.

## After the points

An int, 0 everywhere, probably a count of surfaces. Then 120 strings. That fits the 100 objects and 20 groups that the manual gives for version 8. In our files they're all `[]`, the program's sign for no name. In the samples the first is the drawing's name in small letters, such as `building`.

**Leftover bytes.** The program writes over the old file without cutting it short. When a drawing has got smaller, the end of the older one stays there. ERASED.N3D has 26 such bytes: one line fewer. After the 120th string, ignore the rest. The samples have 2 to 6 such bytes. NORTHCAD.CFG has some too.

## Sizes

`116 + 2 + 14 x lines + 2 + 6 x points + 2 + names`, with 480 bytes for 120 empty names. An empty drawing is 602 bytes, and each line adds 26.

## Drawing it as the program does

There's no perspective in 4.2. With the point as X, Y, Z (Y turned back round), the rotation `r` and the tip `t`:

    across = X cos r + Y sin r
    depth  = Y cos r - X sin r
    up     = Z cos t + depth sin t

Checked by drawing MAST.N3D like this over the program's own picture, with a rotation of 30 and a tip of 20: all 803 places tested along its lines were on a line of the picture. With the sign of `depth` turned round, 36% were.

On the VGA screen the window fills the 550 pixels across. A unit up is a little shorter than a unit across, 0.965 times, so the program's circles would look slightly flat. That's the screen and not the drawing.

Nothing is hidden: all lines are drawn, in the order that they're in the file.

## The palette

The 64 numbers are the EGA ones, and in EGA mode they give the standard EGA colours: bits 2, 1 and 0 are red, green and blue at two thirds, and bits 5, 4 and 3 are red, green and blue at one third.

In VGA mode the program has its own table, read here off the screen of an emulated VGA card. From 0 to 63, eight in a row:

    000000 0000a2 00a200 20b6b6 a2202c b600b6 b6ae00 a2a2a2
    380055 0000f7 59ba59 3ca2ff b62055 b649ff a2a200 b68eff
    285530 0000b6 00b600 00f3a2 a25100 a200a2 b6ff3c a2ffb6
    285151 0000df 00df00 3ccbff b65155 a251f3 a2ff00 a2ffff
    5d2020 3000a2 006500 20b6d3 ff1400 e7288e e78e00 f3a2a2
    510051 0000ff 51aa51 3c8eff f33c4d ff00ff f3a200 ffa2ff
    515528 6500cb 00cb00 00ff9a ff5100 ff51b6 ffff00 f3f3a2
    515151 0000eb 00f300 3cb6ff f35151 d73cd7 dfcf00 ffffff

New drawings start with 46, 54, 15, 39, 58, 59, 19, 28, 9, 10, 17, 47, 27, 60, 63 for colours 1 to 15. In CGA mode every colour is white.

## Guesses to test, if a drawing from version 8 turns up

- The third count is surfaces, and they come before the names.
- The -1 in a line is the surface that it's an edge of, or marks a line that isn't part of one.
- The 1 in a line is the object's number, and picks one of the 100 names.
- The last number of the header is the object being drawn on.

## The files

Our drawings, and exactly what is in each, are in `drawings/` in the notes repo, with `list.md`. `tools/n3dlist.py` there prints everything described here.

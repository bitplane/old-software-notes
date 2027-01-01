# PrintCADD 3-D drawing: notes for the format page

From running version 1.09 (July 1992) and saving drawings with known contents. Compared with the format page. "Checked" means that a drawing of ours, or a sample shown by the program, proves it.

1.09 writes the same layout as the samples from 1.05. All 21 samples and our drawings read with one reader.

## Corrections

1. **A window record is 206 bytes, not 204** (checked). The general settings then start at **824, not 816**. The offsets that the page gives for the settings, 832, 844, 846 and 890, are right. With 204 the second, third and fourth windows come out wrong.
2. **The third turn goes the other way** (checked). Turn about x counter-clockwise, then about y counter-clockwise, then about z **clockwise**. A block turned by 0, 0, 30 in the program went clockwise. With this rule `DOWNTOWN.GVF` stands upright: in its four windows, one of them in perspective, 98.6 to 100% of the lit dots on the program's screen are explained by the file alone. The odd city in the page's open notes is solved.
3. **The filling doesn't always start inside the shape.** The centre is what the user pointed at. If Escape was pressed instead, it's the first point of the outline, and then the fill goes wrong. For triangles, rectangles and parallelograms it's the average of the points.

## The header

For each window, at 206 times its number:

| Offset | Type | Meaning | |
|---|---|---|---|
| 0 | 4 f32 | left, lower, right, upper edge of the view, after the zoom | checked |
| 16, 18 | i16 | in use, the current window | checked |
| 20, 22 | i16 | cursor, routine | names from the manual |
| 24 | 4 i16 | title bar, in character cells | guess from the values |
| 32 | 4 i16 | the window on the screen, in dots | checked |
| 40 | 4 i16 | the drawing area inside it | checked |
| 48 | 3 f32 | turns about x, y, z in degrees | checked |
| 60 | 6 f32 | sine and cosine of each | checked |
| 84 | 3 f32 | the cursor along the drawing's axes, from the origin of the user axes | the manual has this and the next the other way round, and so did these notes. The format page checked it in 69 windows |
| 96 | 3 f32 | the same place along the user axes | as above |
| 108 | i16 | 1 parallel, 2 perspective | checked |
| 110 | 3 f32 | vanishing point x and y **in the turned view**, then the viewing distance | checked |
| 122 | f32 | zoom | checked |
| 126 | 12 f32 | user axes: origin, then x, y and z directions | origin and directions seen in samples |
| 174 | f32 | aspect | checked at 1 only |
| 178 | f32 | previous zoom | checked at 1, and 0.6375 in a sample |
| 182 | 2 f32 | clipping distance from the eye, then viewing distance minus that | checked: 3 and 12 for a distance of 15 |
| 190 | 3 f32 | centre | not understood |
| 202 | f32 | override | not understood |

The picture is `x' = vx + (x - vx) * d / (d - z)`, the same for y, on the turned points.

General settings:

| Offset | Type | Meaning | |
|---|---|---|---|
| 824 | i16 | video mode, 12 for VGA | checked |
| 826 | 2 x 3 letters | the marks for the units, `'` and `"`, or `cm` | checked |
| 832 | i32 | fractions of a unit: 16 for 1/16, 1000 for .001, 10 for cm .1 | checked |
| 836 | 2 f32 | left over from earlier units; not reliable | checked |
| 844 | i16 | the units, counted from 0 in the program's list of 43: 4 feet and 1/16 inch, 14 inches .001, 27 cm .1 | checked |
| 846 | 4 f32 | limits | checked |
| 862 | 3 f32 | grid step in x, y, z | checked |
| 874, 882 | 2 f32 | letter scale and arrow scale, x and y; 0 until they are set | checked: 1 and 1, .6 and .6 |
| 890 | u16 | the current layer | checked |
| 892 | 6 bytes | 0 | |

## Open questions, answered

- **Axes** (checked with lopsided shapes): x right, y up the screen, z towards the viewer in the plan. So z is up, and the axes are right-handed.
- **Units** (checked): every coordinate is in inches, whatever the units. 4 cm was saved as 1.5748. In "feet and 1/16" a bare 40 is 40 inches.
- **Colours** (checked): 0 to 14 can be chosen for lines and fills. The list has 15 entries, A to O. Line colour 0 is black on black. Fill colour 0 is white on the screen but 0 in the file.
- **Line styles** (checked), A to O: `FFFF F0F0 FBFB CCCC EEEE FF18 FF00 8080 BBBB AAAA DDDD 8000 F3CF FFF0 5050`.
- **An outline can be in pieces** (checked with our PIECES): a line and an arc whose ends meet make one closed surface, and the program fills it. The pieces are saved as they were drawn, in any order and direction, so a reader has to join them, and turn some round, before it fills.
- **User patterns** are only in the program's settings file (checked): the drawing has the number, not the pattern.
- **Curves** are finished points (checked). The number of chords isn't stored, but the points that the user set are at even steps among a spline's points. Circles start at +x and go counter-clockwise. A circle's centre is stored, its radius isn't.
- **Text** is lines (checked): one open surface for a line of text, with a row of points for each stroke. The words, the font and the size aren't stored. The same for dimensions: three open surfaces for the arrows and line, the two side lines, and the text. The number isn't tied to the shape.
- **Parts** are copied in as open surfaces (checked). There's no link to the `.srf`. A closed outline comes in without its last line, unless its first point was typed again at the end.
- **How a file ends** (checked): code 0 right after the current surface (32). A 32 has no end code of its own. Bytes after the 0 are old data: the file never gets shorter, not after deleting the last line, not after a purge, and not when a new drawing is made with the name of an old one.
- **The "next" field of the 32** isn't always its own start. After a purge it held an old number. Don't follow it.
- **The 32 can hold rows of points** (checked): lines that were drawn but not yet made a surface. They're shown, so a reader should keep them.
- **60 and 61** are deleted 30 and 31 (checked). They keep all their points until File, Purge.
- **Not all faces that share edges are linked.** A thickened shape is a set of separate closed surfaces: the first one, one for each edge, and the copy. The same for extrude and join. Revolve makes the faces and leaves the turned outline at every step as an open surface.

## Layers

- `.lyr`: as on the page. `-` is a layer that isn't drawn (checked).
- 1.09 writes it beside the drawing when the drawing is made, but looks for it in the program's own folder when the drawing is loaded. So a drawing can come with a `.lyr` that says "No name" while its own is somewhere else, and surfaces can have layer numbers that the `.lyr` doesn't. That may be what happened to the sample with a missing layer 2. That's a guess.

## Fonts and parts

Checked with a part of our own: at 898 the room per letter in words, at 900 the number of letters, and letters at 902 and then every 2 x room bytes. Each is laid out like a drawing, with its own 32 and 0. Offsets in them count from the start of the file. The first letter is the space, and only its width matters.

In the maker's parts the shape is an unfinished surface, a 32, so a reader that leaves those out gets an empty part. In our `BRACKET.SRF` it's a closed one, a 30 with 6 points (the first isn't repeated at the end), and an empty 32 and the 0 follow. Its space, the first letter, is a closed square. The rooms start at 902 and 1302, 200 words each.

Making a font asks "Storage per character" and "Number of characters". A part is a two-letter font renamed to `.srf` by hand.

## Print files, `.pfl`

Not on the page. Checked on two files from two drivers, which came out right as pictures.

- 86 bytes: a copy of the printer driver (`.prd`, also 86 bytes): 8 letters of name, then the codes. At 78, four u16: pins (8 or 24), columns, dots per inch across, dots per inch down.
- The printer stream from 86: setup codes, then for each row of dots CR LF, `ESC L n1 n2` (8 pins) or `ESC [ g n1 n2 mode` (24 pins), and 1 or 3 bytes for each column, highest bit on top.

## Plot files, `.hpg`

HP-GL as plain text, in steps of 0.001 inch, wide enough to fill the driver's page. Every surface is drawn, also those behind others: hidden lines aren't removed. Pen numbers are the colour, up to 8.

## For the shared model

- Faces that hide what's behind them: yes, closed surfaces.
- Faces with holes: yes, several rows of points in one surface. Which part is solid is told only by the fill point, so it can also be only the hole that is solid.
- A fill point for each face, a line style and colour, and two fill colours with a pattern.
- Faces don't have to be flat. Nothing checks it.
- Groups: no. A group is only a selection while working.
- Several views of one model: yes, up to 4 windows, each with its turns, zoom, place on the screen and its own axes, and with perspective or without.
- Camera: turns, vanishing point, viewing distance and a clipping distance in front of the eye.
- An unfinished surface at the end, which is drawn as lines.
- Bright and dark, light and hidden-line pictures aren't stored. They're a command.
- The last row of the page comes after a form feed (`0C 0A`) and not a new line. Seen in three files from two drivers. A reader that waits for `0D 0A` drops it.

## From the one-of-each set (`testdata/fine/`, January 2027)

The same reader reads all 59. Nothing above turned out wrong, except where noted in the last row.

- **The window records are written when the drawing is left** (File, Create, Load or Quit), not when the view changes: after `Projection` the file still had the old view until then. Surfaces are written at once.
- Perspective: i16 at 108 is 2, the f32s at 110 are the vanishing point and viewing distance (0,0,40), and at 182 are 5 and 35 (clipping distance, distance less clipping), in BOXPERSP.
- **Revolve leaves the outline at each step with its own kind**: an open outline as 31 (BALL, 13), a closed one as 30 (TORUS, 25 rings among 601 closed surfaces).
- Units codes at 844, with the marks at 826: 14 `"` .001, 16 `'` with the fraction at 832 reading 1 (feet without decimals; a bare typed number was still stored as inches), 30 `cm` .0001, 35 `m` .0001.
- In `m` units a bare typed number is centimetres (MUNITS: 6 is stored as 2.3622), as a bare number is inches in feet and inches.
- Arcs are left unended, in the 32. The sweep is counter-clockwise from Start over End - Start degrees, or over Start - End if End is less (ARCWRAP, ARCREV, ARCCROSS).
- The centre field of an open line ended with `surf Last` is where the cursor was: the last typed point in LINE, but 0,-6,12 for a last point 0.0625,-6,12.345 (NUMBERS), so on the grid. Section 3 above says "the first point" for a centre set with Escape: that was seen on a closed surface, not on these.
- Colour changed afterwards (`Grup`, `cHangecolr`) changes the u16 line colour at offset 20 of the surface (RECTCOL). The fill colour stays.
- A part placed `Between` two points has its own X and Y scale; `Box` with its corners the other way round mirrors it. Nothing of this is stored, only points.

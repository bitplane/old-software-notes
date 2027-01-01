# MINOS 2.2: drawings (`.IDS`) and libraries (`.CLB`)

A solid modeller for Windows by Régis Le Boité, 1989 to 1998. Everything here comes from drawings we made ourselves in version 2.2, by changing one thing at a time. The program wasn't taken apart. File names in brackets are in `tests/data/minos` or, if newer, in `testdata/fine`.

Marks: **checked** = shown by the files named. **seen** = the same in all our files, or in the maker's samples too. **guess** = just that.

`minos.py` reads every file of ours to the last byte with these rules. The maker's five sample drawings and one of the two libraries use the same frame, with some kinds we haven't made (see the end).

## In short

- Binary, low byte first. Numbers are 8-byte floats; flat drawings use 4-byte ones.
- A drawing is a library with one cell that has no name. Same layout for both.
- A cell is a tree of **entries** of 20 bytes. An entry says what it is, how many parts or points it has, and where they are. All places are counted in steps of 24 bytes, the size of one point.
- One object can be pointed at from several places. A cut solid points at the solids it was made from, and those are in the drawing as objects too.
- The size of a thing is always clear from its entry, so a reader can skip kinds it doesn't know.
- A solid has its steps **and** its finished flat faces.
- No layers. No dimensions. The unit is in the directory, as millimetres for one step.

## Header, 72 bytes

| At | Type | What | Mark |
|---|---|---|---|
| 0 | 4 bytes | `02 01 44 13` drawing, `02 01 94 12` library | checked (`bracket.ids`, `parts.clb`) |
| 4 | u32 | slots in the directory: 1 in a drawing, 256 in a new library | checked |
| 8 | u32 | 72, where the directory starts | seen |
| 12 | u32 | where the data starts, 72 + 112 x slots | seen |
| 16 | u32 | end of the room for data | seen |
| 20 | u32 | last byte in use, so the end is one more | checked (`parts.clb`, two cells) |
| 24 | u32 | 0x66, version of the layout | seen. The maker's font library has 0x65 or 1 in places, and another layout |
| 28 | u32 | 112, size of a slot | seen |
| 32 | u32 | 1 = the library is locked | checked (`parts.clb`, `parts-locked.clb`) |
| 36 | 36 bytes | zeros | seen |

A drawing is filled up with zeros to a multiple of 128 bytes. A locked library has only as many slots as cells. An unlocked one has 256, and the empty ones have `ffffffff` at byte 16 and no length.

## Slot of the directory, 112 bytes

| At | Type | What |
|---|---|---|
| 0 | 12 bytes | name, ends with a zero. Empty in a drawing |
| 12 | 8 bytes | nothing useful, leftovers |
| 20 | 3 x u32 | year less 1900, month, day of saving |
| 32 | u32 | where the cell's data starts in the file |
| 36 | u32 | its length in bytes |
| 40 | u32 | place of the first object, in steps of 24 bytes from the start of the data |
| 44 | u32 | its kind, the same four bytes as at the end of an entry |
| 48 | f64 | the unit in mm: 1.0 for millimetres, 10.0 for centimetres (checked: `unit-cm`, `solid-box`). The program also offers metres, kilometres, inches and feet. IGES files say mm whatever is here, with the same numbers |
| 56 | f64 | 1e20 |
| 64 | u32 | 0x66 |
| 68 | u32 | 0x18 in a used slot, 1 in an empty one |
| 72 | 40 bytes | zeros |

## Entry, 20 bytes

| At | Type | What |
|---|---|---|
| 0 | 12 bytes | the name, filled up with spaces, if flag 8 is set. If not, leftovers of memory: ignore them |
| 12 | u16 | place of the parts or points, in steps of 24 bytes |
| 14 | u16 | if flag 16 is set: place of the look, x 4. If not, 0 |
| 16 | u8 | how many. At most 255 (see below) |
| 17 | u8 | kind |
| 18 | u8 | form, see below |
| 19 | u8 | flags: 128 always, 16 has a look, 8 has a name, 2 a list of like parts, 1 closed |

Checked for name and look: `names.ids`, `colours.ids`, and the pairs `line-base`, `line-named`, `line-black`, `line-red`. Closed: 1 for a shape and a full circle, 0 for an arc and a polyline (`arcs.ids`).

The upper half of the form says what is at the place:

| Upper half | "How many" counts | What is there |
|---|---|---|
| 0 | points | x, y, z as f64, 24 bytes each |
| 1 | parts | entries, 20 bytes each |
| 2 | bytes | settings, words, or (form 24) f64 numbers |
| 3 | flat points | x, y as f32, 8 bytes each |

The number is one byte, so 255 is the most. Bodies with more faces have polyhedra inside their polyhedron (`solid-sphere`, 512 faces; `solid-torus`, 1024). **The drawing's own list is not split.** Saving keeps its first 255 entries, views and matrix included, and drops the rest without a message: 300 lines were on the screen, 252 are in the file (`lines-300-drawn`, bytes 184 + 552 x 24 onwards hold 255 entries). A set counts as one entry, so 595 lines in 6 sets are all there (`lines-in-sets`).

Other limits, checked in the program: a polyline 63 points (`polyline-63`; with 66 typed nothing was kept), a word 63 characters (`text-long`, 300 typed), a curve 10 control points, so degree 9 (`curve-12-points`, 12 typed).

**Look**, 24 bytes: colour (u8), then a byte with the width in the lower half and the style in the upper half, then zeros. Styles are 0 solid, 1 dashed, 2 dash and dot (`pen-styles.ids`, `line-black-dashed`, `line-black-dashdot`). The width is 0 to 7, for the eight settings of the button, 0.1 to 0.8 (`line-black-width-02` is 1, `line-black-width-08` is 7; one more click gives 0 again). A line with no look (`line-base`) and one painted black (`line-black`) look the same on the screen. **In the list of parts that a solid was made from, the place of the look is wrong**, often past the end of the cell. Ignore it there, and take the look from the same object in the drawing's own list. The last part, the result, is right: its end faces have the colour of a coloured outline. The rest of it doesn't, and a cut solid has none of the colours of its parts (`solid-coloured`, `colour-in-steps`).

An object without a look gets the program's colour for its kind: black for lines and solids, blue for circles, segments and texts, green for curves, hatches and edges of patches.

Colours (`colours.ids`, all 14 on the screen's bar):

| | | | |
|---|---|---|---|
| 0 grey 808080 | 1 blue 0000FF | 2 green 008000 | 3 red FE0000 |
| 4 yellow FFFF00 | 5 cyan 00FFFF | 7 magenta FF00FF | 8 black 000000 |
| 9 white FFFFFF | 10 orange FF8000 | 11 purple 800080 | 12 brown 7C3C00 |
| 13 sand E4D88C | 14 teal 008080 | | |

6 isn't on the bar.

## Kinds

The first object is a **list** (21). Its parts are the views and all objects, in the order in which they are drawn. In a library the first object is the stored one itself, unless it is a set.

### Lines

| Kind | Form | What | From |
|---|---|---|---|
| 01 | 01 | point | `lines` |
| 01 | 02 | matrix, 4 points | see "Copies" |
| 05 | 01 | vector, two points, the first is 0,0,0 | `text` |
| 82 | 01 | polyline | `lines` |
| 83 | 01 | row of points, only inside other things | `patch` |
| 84 | 01 | Bézier curve. Degree = points less 1; 2 to 5 tried | `lines`, `curves-degree` |
| 87 | 01 | endless line: a point and a direction of length 1 | `lines` |
| 88 | 01 | circle or arc | `lines`, `circle-top`, `circle-front` |
| 8c | 01 | closed shape. The first point isn't repeated | `lines` |
| 8d | 11 | several lines as one; the parts are lines, arcs and curves | `line-string` |
| 93 | 11 | flat face with holes: the outline, then the holes | `rectangle-hole` |

**Arc direction:** it is given by A, B and the sweep. The same half circle typed from the other end has another A (`arc-ccw`, `arc-cw`).

**Circle:** four points: middle M, a point A, a point B, and (start, sweep, 0) in degrees. A point at angle t is M + (A-M) cos t + (B-M) sin t. So the plane is in the points and no normal is needed.

A curve **through** points is stored as the control points that were worked out. The points that were clicked are gone. Through 10 zigzag points the control points run to more than 20000 (`curve-through-10`), and the curve still passes the typed points. Curves have no weights, so a circle is never a curve.

In a face with holes, the holes run the other way round than the outline, and are turned round if they were drawn the same way (`rectangle-hole`).

### Faces, patches and solids

| Kind | Parts |
|---|---|
| 14 polyhedron | shapes (8c), faces with holes (93), or more polyhedra |
| 0a patch | flat faces or nothing (kind 0), box around the control points (82), then the rows of control points (83) |
| 0e surface | patches |
| 35 pulled outline | outline, vector (82), result |
| 36 turned | outline, axis (82), angle in degrees (31), result |
| 37 pipe | path, outline, result |
| 38 ruled | list (21) of the lines, result |
| 39 swept volume (EVVO) | shape at the bottom, outline of the wall, result |
| 3c cut | the solid, the tool, result. Several tools are in a list (21) |
| 3d common part | first, second, result |
| 3e joined | first, second, result |

All from the drawings called `solid-...` and `surface-...`.

- **The result is always the last part**: a polyhedron (14) if SOLID was chosen, a patch or a surface (0a, 0e) if SURFACE was chosen. `solid-extrude` and `surface-extrude` differ only in that.
- A **box** has no kind of its own. It is a polyhedron of 6 shapes. Its sizes are gone.
- A round bar is a turned rectangle, and a cone a turned trapezium. Only turned things keep a true radius.
- Round faces are flat pieces: 32 to a circle. The pieces of a quarter are a polyhedron of their own inside the result, so a reader can tell which edges are only there because of the pieces.
- **Faces look outwards**, that is, their corners run counter-clockwise seen from outside. Added up, all our solids have a volume above zero. The sizes fit: the outline with 232 area pulled 12 up has 2784.
- Nested cuts are nested entries (`cut-in-cut`). A solid can be read through all its steps down to boxes and outlines.
- **The solids that went into a cut stay in the file**, twice over: as parts of the cut, and as objects of the drawing. It is the same data, pointed at from two places. On the screen they vanish after the cut, but the file has no mark for that. When the drawing is opened again, they are all visible (`solid-cut`).

**Patch:** each 83 is one row, for one step of u; the points in a row run along v. A point is the sum over i and j of B(i,u) B(j,v) P[i][j], with the usual Bézier weights B. The degree can differ: 3 rows of 2 points are degree 2 by 1 (`patch-row-order`). There are no weights for the points. There is no cut edge either: a patch always shows whole. The command for a part of a patch says "Branch not found".

Patches in a surface know nothing of each other. They just have the same points along the edge (`surface-ruled-three`). A turned surface is 4 quarters for each piece of the outline, each of degree 3 by 1, so it is only nearly round.

### Copies and libraries

A moved, turned, mirrored or scaled object, or a copy of one, is written out with **new points**. Nothing says that it was a copy (`bracket-moved`, `bracket-turned-copy`, `bracket-scaled-copy`). The last matrix that was used is in the drawing as an object of its own (01, form 02). It moves nothing.

**Matrix:** four rows. x' = row 1 · p + row 4 x, and the same with row 2 for y and row 3 for z. Checked with `link-turned`: 90 degrees round 0,-10 is (0,-1,0) (1,0,0) (0,0,1) (-10,-10,0).

**A mirrored copy is turned the right way round again:** its faces look outwards, because the corners run the other way (`bracket-mirrored-copy`). Its volume is above zero too.

A cell can come into a drawing in two ways:

- **As a copy**: all its data, with the cell's name as the object's name (`cell-copy`). It is no longer tied to the library.
- **As a link**, kind 15: matrix (01), short name of the library (12) or nothing (0), name of the cell (12), nothing (0). Move, mirror and scale change only the matrix (`link-moved`, `link-turned`, `link-mirrored`, `link-scaled`).

So a mirrored **link** has a matrix that turns the faces inside out, and a reader has to turn them back itself.

If the library was "the same" as the current one, its name isn't stored (`link`). If it was picked by name, it is (`link-named`). It is the short name, such as PARTS. Where the file is stands only in the program's settings.

**Set** (0c): a list of objects. Copies can be put into one (`bracket-copies-as-set`, `assembly`).

### Words, hatching, flat drawings, lights, views

| Kind | Parts |
|---|---|
| 12, form 22 | a word, ends with a zero |
| 20, form 22 | settings: u16 what for, u16 length of the rest, then the values |
| 16 text | settings (2), word, step from letter to letter (05), height (05), lower left corner (01) |
| 40 hatch | shape or face, settings (4), nothing |
| 10 flat drawing | frame (97), set (0c) of flat lines (97) |
| 97, form 31 | flat line, f32 |
| 06 plane | (83) six numbers: a, b, c (of length 1) and d of the plane a·x + b·y + c·z + d = 0, then the y and z of the second point given (`plane`, `plane-level`, `plane-sloped`), (82) the three points that were given |
| 41 ambient, 42 bulb, 44 direct light | (31) strength, red, green, blue from 0 to 1; 42 has its place (01), 44 a line (82) |
| 11 view | matrix, settings (3) |
| 12, form 13 | set of up to 10 views |

Settings:

| What for | Values |
|---|---|
| 2 text | u8 font, 1 to 3 (`text`, `text-fonts`); u8 zero; u8 1 = the line "2D Elem." was YES (`text-2d-element`); u8 zero; u8 where the point sits up and down: 1 bottom, 2 middle, 3 top (`text-bottom`, `text-plate`, `text-top`); u8 across: 1 left, 2 centre, 3 right (`text-left`, `text-right`) |
| 3 view | f64 width, f64 height, f64 distance of the eye, u16 which view |
| 4 hatch | f64 angle, f64 step, u16 pattern: 0 IRON, 1 PLASTIC (`hatch`, `hatch-plastic`). They look the same on the screen: single lines |

The text's own corner is stored, not the point that was clicked: PLATE, centred at -20,0, has its corner at -15,-25 (`text`). Words are Latin-1 (`text-symbols`: é, à, ç are stored, but font 1 draws nothing for them or for %). The letters aren't in the file. The hatch lines aren't either.

**Views:** 1 top, 2 front, 3 left, 11 bottom, 12 back, 13 right, 20 axonometric, 21 perspective, 30 flat (`views`). The rows of the matrix are the directions to the right, up, and towards the eye. In the top view, right is y and up is -x. The last view in the list is the one on the screen. The zoom isn't stored.

**A flat drawing** lies in the plane z = 0, its x and y are those of the model, and in a 3D view it is seen lying there (`flat-drawing`). It has only lines, with hidden ones already gone, and no link to the solid. If the solid changes, it stays as it was *(seen: nothing in the entry points at the solid)*.

## Deleting and order

A deleted object is not in the file: `line-two-deleted` is as long as `line-base`. Objects are stored in the order they were drawn (`line-two`, `line-two-reversed`).

The unit is only the f64 in the slot: 25.4 for inches, 1000 for metres (`units-inch`, `units-metre`); the numbers in the points are as typed.

## PostScript from PLOT

Wine's PostScript printer, only as a second opinion on shape and place: every stroke is a `moveto`, `lineto` pair in 300 dpi units, scaled to fit the page, x down the model's y. Circles are 32 pieces and letters are strokes (`circle-one.ps`, `text-plate.ps`). Colour, width and line style did not come through: everything is black, width 0, solid (`line-red.ps`, `line-black-dashed.ps`, `everything.ps`). We don't know whether that is the program or the driver.

## Not worked out

- Flag 4, seen in the maker's samples on some sets and solids. Entries with it can have a value at byte 14 that isn't a look.
- Kind 13, in the maker's older samples, in the place of a view.
- The layout of the maker's font library.
- The third part of a hatch, always nothing for us.
- Colour 6.
- What the 1e20 at byte 56 of a slot is for.

## How the screen shows it

Good to know for comparing pictures, not needed for reading.

- An edge between two faces is left out if they are nearly in line. The file has no mark for that. 26.5 degrees is hidden (`solid-turned`) and 30 shown (`corner-angles`). The limit is somewhere between.
- After opening, each object hides only its own lines, not those of others. A set hides lines across all its parts.
- A patch shows its four edges in green and its middle lines, u = 0.5 and v = 0.5, in blue. A straight middle line is dashed when the other direction has degree 1.
- Endless lines run to the edge of the view.

## IGES and VRML from the program

Used to check the reader (`compare.py`). All corners agree to 0.0015, the rounding of the text files.

- IGES entities: 116 point, 106 form 12 open line, 100 with 124 circle and arc, 126 curve (all weights 1), 110 with 102 and 108 shape, 402 a group of faces. Written as "IGES 1.0" in the header, unit 2HMM.
- Solids that aren't plain polyhedra, and single patches, give a file with no entities. After POLD (made flat) they come out complete: `solid-cut.igs` has 41 faces and 43 outlines, as in the drawing.
- IGES in: a solid comes back as a set (0c) of shapes and faces, not as a polyhedron.
- VRML 2.0: an `IndexedFaceSet` for each object, all triangles, `creaseAngle 0.453786`. `solid` is TRUE for closed things, also for a turned surface, and FALSE for a patch and a flat shape. A curved direction of a patch gets 8 steps, a straight one 1.

## Where the program and the samples are

- MINOS for Windows 2.2, `mfw22.zip`, sha256 `5198b2378b0de958adf4e327cff561eb2d5571c93a42c9cdaeeb73a7f024706d`: [DiscMaster item 12772](https://discmaster.textfiles.com/browse/12772), `11000.zip/AOLDLs/WIN_ CAD & Tech Drawing/MINOS_ V2.2 Solid Modeling CAD/mfw22.zip`, or the [Wayback Machine](https://web.archive.org/web/20051124045907/http://perso.wanadoo.fr:80/rleboite/binaries/mfw22.zip)
- MINOS for Windows 2.0, `mfw20.zip`, sha256 `e9d7a7bebad2cf4fbd60a349122af359cd92f69afeb52777bd92eee37a07fc11`, from the same archive of the maker's page. Not used
- Manual: [manual.doc](https://web.archive.org/web/20050319092624/http://perso.wanadoo.fr:80/rleboite/binaries/manual.doc). It has nothing about the file format
- The maker's samples were used only to see how far the rules hold. Nothing of them is in our files

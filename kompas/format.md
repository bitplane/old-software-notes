# KOMPAS-3D V8 files: `.cdw`, `.frw`, `.m3d`

Written from files we made ourselves in KOMPAS-3D LT V8 Plus, by changing one thing at a time and comparing. The maker's own examples were only used to see what else occurs. The program was not taken apart.

Marks: **checked** = two files of ours differ in this and nothing else, or a file with known contents gave the right numbers back; the files are named. **seen** = the same in every file of ours, or read once without a second file to test it. **guess** = what it is for is my reading.

`kompas.py` reads all 98 files of ours to the last byte. "To the last byte" means every byte has a place. It doesn't mean every value is understood; those that aren't are listed at the end.

## Where the program comes from

| | |
|---|---|
| Program | KOMPAS-3D LT V8 Plus, ASCON, 2006, in Russian |
| From | magazine disc `CP109 2007.08.iso`, folder `SOFT/soft_sapr/Kompas-3D_LT_V8_Plus`, [DiscMaster item 45568](https://discmaster.textfiles.com/browse/45568) |
| Archive | 38,602,514 bytes, sha256 `e8b3687f6a23f6610e5cc25f8abfab62b032b3c578fd668a59bd025388019de2` |
| Terms | Free for learning and evaluation, no time limit, no key, not for commercial use. Its licence says that files made with it may be passed on free and without asking |

Only this version was run, so only version 8.0 is covered.

## How to recognise it

| Offset | Bytes | Meaning | |
|---|---|---|---|
| 0 | `4B 46` | `KF` | seen, all files, and the maker's |
| 2 | u16 `0133` | not known, repeated in the directory | seen |
| 4 | u16 `0800` | version 8.0 | guess |

The header doesn't say which kind of drawing it is. The directory does: 1 sheet, 2 fragment, 4 part (checked: `line.frw`, `sheet-line.cdw`, `solid-box.m3d`).

Low byte first everywhere. Numbers are u8, u16, i16, u32, i32, f32 and f64. Texts are a u16 length and that many bytes in Windows-1251. No text is Unicode in V8.

## The outer file

Nothing is compressed and nothing is scrambled. It is a small file system.

### Header, 24 bytes

| Offset | Type | Meaning | |
|---|---|---|---|
| 0 | 2 bytes | `KF` | |
| 2 | u16 | `0133` | |
| 4 | u16 | `0800` | |
| 6 | u16 | 4096, the largest block | seen |
| 8 | u32 | where the table of blocks begins | checked, all files |
| 12 | u32 | N, number of blocks | checked, all files |
| 16 | u32 | A, number of blocks that hold the directory | checked, all files |
| 20 | u32 | 0 | seen |

The blocks follow from byte 24 without gaps.

### Table of blocks

N entries of u32 offset and u16 size, then A entries of u32: the numbers of the blocks that make up the directory. That ends the file (checked, all files).

### Directory

`80 43 30 33 01 00 08 00`, u16 0, u16 kind (1, 2 or 4), u8 1, u32 number of children. Then the nodes, each:

- `02`, a class of 3 bytes: `00 1F 4F` for a stream, `80 7F 57` for a folder
- `33 01 00 08`, u8 1, u16 number of the folder it is in, u8 0
- u8: 1 if a name follows as text, 0 if a u16 number follows
- stream: u32 count and that many u32 block numbers, then u16 0
- folder: u8 1, u32 number of children, which follow

In these notes a stream is written as a path: `/115/203/100/1`.

## Objects inside a stream

One way of storing runs through all streams (checked: without it no file reads to its end).

- **Pointer**: `00` for none, `01` and a u16 for an object met before, `02` for an object that follows here.
- **Object**: 3 bytes of class, then its fields. If the first of the three is `80`, the object gets the next number and can be pointed at. If it is `00`, it can't.
- **List**: `01`, u32 count, that many pointers.

Classes are written here by their last two bytes, as `0017`. The class has no length, so an unknown class can't be skipped. That is the main difficulty of the format.

**Numbers go on from stream to stream.** They run through all views of one sheet, starting after the system view, which itself counts only if something points at it. In a part they run through all sketches, starting at 3 (checked: `rail-bracket.cdw`, `rail-bracket-section.cdw`, `rail-bracket.m3d`). For the maker's parts with several sketches this rule isn't enough: the numbers there are higher than ours.

A box that holds nothing is stored as +1e300, +1e300, -1e300, -1e300.

## Streams

| Stream | In | Holds | |
|---|---|---|---|
| `/2` | all | small picture, see below | checked |
| `/114` | all | 2 bytes | seen |
| `/_KD_I/_DI_D` | all | dates | checked |
| `/_KD_I/20255` | all | text `Noncommercial version` | seen |
| `/106` | sheet, fragment | text styles, 2,256 bytes | only the size |
| `/115/100/65535` | fragment | the drawing | checked |
| `/115/203/100/65535` | sheet | system view: what lies on the sheet itself | checked |
| `/115/203/100/N` | sheet | view N | checked |
| `/115/220`, `/115/221` | sheet | technical requirements, general surface mark | checked `sheet-marks` |
| `/202/65535` | sheet | title block | checked |
| `/201/...` | sheet | frame library, frame style, sheet size | checked in part |
| `/230`, `/240`, `/241` | sheet from a part | path of the part | checked |
| `/500/100` | sheet with a section | what follows what | in part |
| `/100` | part | name, mark, colour, material, density | checked |
| `/160/110` | part | finished shape: faces, edges, corners | checked |
| `/160/130` | part | the operations | in part |
| `/160/150/N` | part | each sketch, as a small fragment of its own | checked |
| `/160/157/N/Triangle` | part | triangles for the screen | checked |

### Dates

Two times 4 bytes: created, changed. Each is a u16 date and then a u16 time, packed as DOS does it, except that the lowest 5 bits of the time are seconds and not half seconds. Seconds of 32 and more lose their top bit (checked against the clock of the test machine over 60 files).

### Small picture

u32, u32, the file's name as text, `FF FF FF 00`, u32 length, a TIFF (LZW, colour, about 300 dots), `04 00 00 00`, four texts: mark and name of the part, two empty. On sheets the picture shows the frame and title block, and a line of tiny print along the left edge, too small to read (checked). The ones of 3D parts came out as stripes under Wine. In the maker's files they are right.

### Names and paths

What tells something about the person or the machine:

- **Author, company and note** have fields in the window for the file's properties. Left empty, they aren't there. No user name, computer name or registered owner was found in any file of ours (checked by searching for them).
- **The path of the program**, `C:\Program Files (x86)\ASCON\KOMPAS-3D LT V8 Plus\Sys\graphic.lyt`, is in every sheet, three times or more.
- **The path and name of the drawing itself** go into the title block when it is edited by hand. They stay as they were after "Save as" (checked `rail-bracket-section.cdw`, which names `rail-bracket.cdw`).
- **The path of the part** is in every sheet made from one.
- Dates, as above, and a clock reading in microseconds since the machine was started in every hatching.
- Records of operations hold what look like memory addresses. No text was found among them.

## Flat drawing

Millimetres, X right, Y up. Angles inside curves are radians, in settings degrees. Points are pairs of f64. Objects come in four lists, and inside a list in the order they were drawn. That is taken to be the order of painting (guess).

### View

Classes `5471` fragment, `453A` system view, `2E5B` view.

| Field | |
|---|---|
| u8, 8 for the current view | seen |
| `01`, u32 count of local axes, each: place and two directions (6 f64), u8 in use, name | checked `sheet-local`, `sheet-marks` |
| list of layers `0D60` | checked `layers` |
| f64 **scale**; 6 f64 for origin and axes; f64 x, y **place on the sheet**; 4 f64 cosine, sine, -sine, cosine of the **turn** | checked `sheet-views` |
| 4 f64 box, 4 f64 empty box | seen |
| four lists: shapes, helper lines, marks, macros | checked |
| u32 0, name, note | checked (not in a fragment) |
| u32 number, pointer to a part `1E27`, f32 1, u8 0 | checked (only `2E5B`) |

Shapes are stored in real size, and the view brings them to the sheet.

**Layer** `0D60`: u32 number, u8 state (0 normal, 2 hidden, 4 locked, 8 current), RGB and a zero, name, note (checked `layers`).

### Shapes

All begin with u32 layer and u16 style. Those marked * then hold their curve as an object of its own.

| Class | Shape | Curve | |
|---|---|---|---|
| `6E4C` | point | x, y, u16 kind | checked `points` |
| `0017`* | line | `520B` x1, y1, x2, y2 | checked `line`, `line2` |
| `015C`* | circle | `180D` x, y, radius | checked `circle` |
| `1F23`* | arc | `6A10` x, y, radius, start, sweep | checked `arc`, `arc-cw` (sweep below 0) |
| `1F3D`* | ellipse | `7814` | checked `ellipse` |
| `205A`* | part of an ellipse | `0F36` | checked `ellipse-arc` |
| `6836`* | endless line | `696E` | checked `line-endless` |
| `723F`* | polyline | `7978` | checked `polyline`, `polyline-closed` |
| `7E69`* | curve | `181C` Bézier, with a handle on both sides of each point; `0575` NURBS with weights and knots | checked `bezier`, `nurbs` |
| `0731`* | outline of several pieces | `740C` | checked `contour` |
| `7853`* | rectangle | `740C`, then height, width, corner, direction | checked `rectangle` |
| `3253`* | polygon | `740C`, then number of sides, centre | checked `polygon` |
| `1E7C` | line at a distance | the first curve **and** the finished ones | checked `equidistant` |
| `1E66` | hatching | see below | checked `hatch` |
| `6452` | macro | four lists as in a view | checked `macro` |

After the curve, a line, circle, arc and so on has some pointers, all `00` in a plain drawing:

- In a sketch drawn by hand they point to **shared numbers**, class `3729` with one f64, two by two in points `2B2C`. Two lines that meet use the same two (checked `rail-bracket.m3d`).
- The last byte is 3 when the views of a part cut a line into pieces. Then two lists follow: the pieces that are seen and those that aren't (seen in `rail-bracket-section.cdw`).

**Line styles** are numbers, without names. In the file they differ from those of the scripting interface (checked `line-styles`):

| Number | Style on the screen |
|---|---|
| 0 | Основная, main |
| 1 | Тонкая, thin |
| 2 | Осевая, centre line |
| 3 | Штриховая, dashed |
| 4 | Утолщенная, thickened |
| 5 | Пунктир 2, dash and two dots |
| 6 | Осевая основная, thick centre line |
| 7 | Штриховая основная, thick dashed |
| 8 | Вспомогательная, helper line |
| 9 | Для линии обрыва, for a break |
| 10 | ISO 02, dashed |
| 11 to 20 | ISO 03 to 12, by the program's help; not tried |
| 50 | not drawn |

A wavy line is stored as a finished NURBS curve. How wide a style is, and its colour, isn't in the file. The colours in our pictures are taken from the program's own small pictures.

**Hatching** `1E66`: u32 layer; pointer to `7D68` (u16 pattern, f32 step, f32 angle in degrees, f64 x, y base point, 7 zeros, `FF`, `01`, u8) or `1278` (filled: RGB, 0); f64 clock; 8 bytes; list of edges; more. **The lines of the pattern are not stored**, only its number, step and angle (checked `hatch`, `hatch-styles`, `hatch-hole`, `fill`).

### Text

`7E70`: u32 layer, 8 bytes, place and two directions (6 f64), u8, pointer to a line `7E74`, u32, u8. The line is a list of parts `5078`. A part has a text and a list of marks. A character 1 in the text is where marks work (checked `text-styles`, `text-turned`, `text-paragraph`, `dim-stacked`):

| Class | Meaning |
|---|---|
| `5472` | font: colour, height, width, name |
| `393A` | other height |
| `1C07`, `1C57`, `1C00` | raised, lowered, end |
| `7C42`, `7C45` | sign out of a symbol font, end. 1 degree, 2 diameter, 26 concentric, 77 R |
| `2058` | copy of a text elsewhere: the letters of a cutting line, over the view made with it |

Texts are kept as text, never as strokes. The font is a name only, `GOST type A`.

### Dimensions

`0E24` linear, `0A23` angle, `4809` diameter, `2C76` radius, `5812` height. Each has:

- its own place and axes; **all that follows is counted from there** (checked by drawing them)
- a box and the f64 value
- **the finished lines**: `071C` line, `1828` arc or `0657` circle, each with a code for both ends: 50 nothing, 51 arrow, 56 view arrow, 57 height, 59 and 60 triangles
- the text `037A` in pieces: a sign, the value as text, tolerance or deviations, unit, and what follows; u16 of bits says which are there
- the tolerance class, as `H7` or `h14`. It is there also when it isn't shown (checked `dim-linear`, `dim-diameter`, `rail-bracket.cdw`)

So a reader can draw a dimension without working anything out. It doesn't point at the shape it measures, and doesn't follow it: after a change of the part the view was right and the old `R10` stayed (checked on the screen).

### Marks

| Class | Mark | |
|---|---|---|
| `7211`, `4668` | centre line, centre mark | checked `axis-line`, `centre-mark` |
| `7F33` | cutting line: points and letter. The two strokes, arrows and letters aren't stored finished | checked `cut-line` |
| `4C1E` | view arrow | checked `view-arrow` |
| `056C` | surface mark | checked `roughness` |
| `0D17`, `2D16` | leader, position numbers | checked `sheet-marks`, `leader-position` |
| `7A60` | datum letter | checked `sheet-marks` |
| `076C` | tolerance frame, with cells `246D` and texts `5A71` | checked `sheet-marks` |

Technical requirements are one text with a part for each numbered line. The general surface mark at the top right is one text with a drawn sign.

### Title block

`/202/65535` has the size number (4 for A4), a multiple, u16 lying, width and height in f32, the path of the frame library twice, f64 number of the frame style, then the cells: number and lines of text (checked `sheet-a4`, `sheet-a3`, `sheet-a4-type14`, `sheet-a4-type0`, `sheet-marks`).

Cells: 1 name, 2 number, 3 material, 5 mass, 45 number with a hyphen, `8006` scale, `C020` size of the sheet, `C02B` path, `C02C` file name.

**The frame isn't in the file.** There is only the path of the library and a number, 1 for the standard frame, 14 for a border alone, 0 for none. The small picture is the only place where it can be seen. The frame follows a state standard, GOST 2.104.

### Views from a part

A view made from a part has `1E27` (checked `rail-bracket.cdw` against the screen and the part):

- u32 count, then for each line: u32 number of the part, **u32 number of the operation that made this edge**, u32 code, **the finished line, circle or arc**, u8: bit 0 hidden, bit 1 where smooth faces meet. The numbers of the operations are those of the part. The codes aren't: none of the 124 codes in the views of `rail-bracket-section.cdw` occurs in `rail-bracket.m3d`. So a line can be traced to its operation, but not to its edge (checked)
- hidden lines are always there, in the dashed style 3 or as invisible pieces, even if the program doesn't show them. The fifth of 7 bytes before the last part says so: 9 shown, 8 not (checked: the section in `rail-bracket-section.cdw` has 8 and six dashed lines that aren't on the screen, the other three views have 9)
- boxes, a list of pointers in another order, a list of finished cut faces (hatchings)
- how it was made, one of three: `082F` a standard view, with path, name such as `#Спереди` and a 4 × 4 matrix; `1924` a view beside another, with a pointer to it; `267E` a section, with pointers to the view and to the cutting line

So the sheet knows its part, and can also be read without it. With the part gone, the program asks for it and can go on without (checked on the screen). The part's path is absolute. If the part has changed since, the old lines are shown with a cross over them until the views are rebuilt.

## 3D part

### Properties

`/100`: name, mark, RGB, six u8 in percent (overall 80, spread 80, mirror 40, shine 20, solid 100, glow 50), 2 f64, material as text, f64 density in g/cm³, 16 zeros, then colours by kind of operation. Checked: `solid-colour` against `solid-box`, and the window of properties. A new part is steel, `Сталь 10  ГОСТ 1050-88`, 7.82.

### Sketches

Each is a small fragment with the same objects as a flat drawing. `/160/150/65535` is the first one, not the last. `/129` in a sketch has the numbers in use and the rules: `001E` level, `6571` upright (checked `rail-bracket.m3d`). The maker's files have more kinds, and streams `/130` and `/131`. Those weren't worked out.

### Operations

`/160/130`: class `622C`, 12 f64, `00 01`, u32 count, then the records in the order of the tree. A record: `02 80` and class, u8, u8 1, **u32 number**, u8 0, name, u32 0, u32, `33 01 00 08`, colour, settings. The heads are read, and the settings kept as they are.

| Class | Operation | What was found in it |
|---|---|---|
| `7A50`, `7041` | given plane, origin | |
| `0135` | plane at a distance | the distance |
| `5377`, `6F7E` | sketch, sketch of a spiral | |
| `7F12`, `7F0A` | extrusion, joined on | |
| `2D36` | cut by extrusion | depth, slope |
| `1778` | turning | the angle |
| `131F`, `6405` | through several sketches, along a path | |
| `0C68` | rounding | radius; edges by operation, code and a point |
| `3F2C` | chamfer | angle and both sizes |
| `4D48` | shell | thickness |
| `4658`, `2525` | sloped faces, rib | angle, thickness |
| `3418` | pattern, grid or round | the list of copies. Our round one came out with a single hole, so only the grid is checked |
| `3C66`, `415F` | mirror an operation, mirror the body | |
| `137A` | cut by a plane | |
| `0473`, `717D` | spiral, sign for a thread | radius, step, height, turns; diameter, length |

The names of the classes come from files with one operation each (checked: the `solid-*` files). The numbers were found by their value. Their exact places aren't written down for all.

### Finished shape

`/160/110` holds the shape as faces with exact surfaces. Shell `3962`, faces `6E66`, loops `687D`, edges `1343`, corners `040B`. An edge is a curve on **two** surfaces, `6D77`: for each surface a flat curve in the u and v of that surface, `6546`. Every face, edge and corner carries a name made of the operation that caused it and a code. That is how a rounding finds its edge again. The codes in a view on a sheet are others.

| Class | Surface | |
|---|---|---|
| `1E60` | plane | checked `solid-box` |
| `5D14` | cylinder | checked `solid-cylinder` |
| `4818` | cone | checked `solid-draft` |
| `2E62` | sphere | checked `solid-ball` |
| `665D` | torus | checked `solid-ring` |
| `6957` | through sections | seen `solid-loft` |
| `460E` | swept | seen `solid-sweep` |
| `3C7C` | spring | seen `solid-spring` |

### Triangles

`/160/157/N/Triangle`, for each face: points and directions as f32 in millimetres, and u32 numbers of three points (checked: drawn, and compared with the screen for `rail-bracket`, `solid-box`, `solid-shell` and others). This is the easy way to show a part.

So a part is there three times: as steps, as exact faces and as triangles.

## Odd numbers to expect

A reader must not trust that points are sensible. One swept part of ours, made by a script, has triangles with corners at 4.9 × 10^16. The program shows it broken too.

## Not worked out

- What most of the settings in the operation records mean, one by one
- Rules of sketches other than level, upright and shared points
- Surfaces `2863` (roundings on curved faces), `1B27` and `7A1D`; only in the maker's files
- `/106`, `/201/...` in part, `/140` (145 bytes, the view), `/241`, `/500/100` in part
- Raised and lowered parts are read, but `kompas.py` draws them at the same height
- Assemblies `.a3d`, specifications `.spw` and texts `.kdw`: LT can't make them
- Files of other versions. SAMPLE1 to 3, saved again in V8 by the maker from drawings of 1996, have variants of some marks that ours don't

## Against the two format pages

**KOMPAS drawing**

| Page says | Found |
|---|---|
| Older files begin with `KF` | Right |
| Newer ones are ZIP | Not tested. V8 isn't |
| `Contents` starts with `KF`, followed by many zlib streams with no lengths between them | Not so in V8. Blocks are plain, and a table at the end gives place and size of each. A table of the same kind may be in the newer files too: worth a look |
| Each object is a class number and 64-bit values | Right. Also pointers, texts and lists |
| A circle or arc is a centre, a direction, two radii, start and end angles | In V8: centre, one radius, start, and **sweep** |
| Each view has its own scale, turn and place | Right |
| Samples: none found | Ours, 51 in oldcad's test data and more in the notes, and the four that come with the program (not ours to pass on) |
| Date about 1997, no source | Three of the maker's examples carry creation dates of 6 September 1996 |

New: the whole outer file, the directory, the streams, classes of all common shapes, dimensions and marks, title block, layers with states, and the link to a part.

**KOMPAS-3D model**

| Page says | Found |
|---|---|
| Older files begin with `KF`, not packed | Right |
| Triangles: points and directions as f32, then numbers of points | Right, in the same order; here in a stream of its own for each body |
| The exact surfaces and the steps aren't described | Both are in the file, and described above: surfaces read, steps in part |

New: colour, material and density, sketches as small drawings, names of faces.

## Added from the second set of drawings (`new/testdata/fine`)

`new/notes/kompas.py` is the first reader with these added. Each point is checked by the files named.

**Templates.** `.frt`, `.cdt` and `.m3t` have the same structure as `.frw`, `.cdw` and `.m3d`, and the reader takes them (`template-line`, `template-sheet`, `template-box`). LT's "Save as" window offers the `.m3t` type; the scripting call `ksSaveDocument` or `SaveAs` with the template's ending writes all three.

**Letters, class `5472`.** The last 9 bytes are: 4 bytes of colour, red first (`text-red`: `FF 00 00 00`; all zero otherwise), a u8 of style bits (4 bold, 8 italic, 16 underlined), u32 0. The plain style `GOST type A` is italic, 8 (`text-base`, `text-bold`, `text-italic-off`, `text-underline`).

A style set on a whole text is also kept as a pair of marks in the part's list, after the font: `4D21` colour (6 bytes after the place), `3F2A` bold (2), `5B28` underline (2), `525A` italic off (2), `393A` height.

**Several lines** are several parts of one line record. The three values after the u32 at the start of a part are f32: the second is the part's height over the text's own place: 0, -7, -14 for three lines 5 high (`text-three-lines`). To get this from a script, set bit `0x1000` in the font of each part that starts a new line.

**Named groups**, stream `/124`: u8 1, u32 number of groups, then for each: text name, u8 1, u32 1, u32 1 (not known), u32 number of members, and for each a pointer to an object already read (`01`, u16 number) (`group-named`, `group-two`).

**Steps of a part, `/160/130`.** The u32 after a step's name holds flags: `0x100`, the step is excluded from the part (`box-hole` / `box-hole-excluded`).

**Sheet size, `/201/...`**: stream 13024 is the format number (0 to 4 for A0 to A4), 13025 how many times it is taken (2 in `sheet-a4x2`), 13026 is 1 when the sheet lies on its side. The two numbers of the sheet's size in the title block stayed 210 and 297 for all of them.

**A turned view.** The view's 13 matrix values end in cos, sin, -sin, cos of the angle (`view-turned`, 30 degrees). The first four of the matrix stay 1, 0, 0, 1 times the scale.

**Seen when making them.** A fill drawn before a line is still stored after it (`order-fill-first`, `order-line-first`: line first in both). A macro scaled by 2 along X and 1 along Y keeps its circle a circle, of twice the radius (`macro-scaled`). Characters outside Windows-1251 are changed by the program to the nearest it has: é to e, ü to u, ß to ?, Ø to O (`text-latin1`, `text-russian`). A text of no characters is refused.

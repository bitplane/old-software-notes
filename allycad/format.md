# AllyCAD 3.60 DRG and GEO

Little-endian binary, not compressed. Reader: `tools/allycad_drg.py`. It reads all of `testdata/fine/`, agrees there with the program's own Dump Data listing of every drawing, and reads the 270 DRG files that come with the program without a leftover byte. (`tools/drgdump.py` was the first look and finds only lines and arcs.)

## Records

The whole file is records: `u32 size, u16 type, body`; size counts the whole record. Offsets below are from the start of the record. First the settings, then a record of type 0xFFFE (size 6), then the drawing.

Coordinates are f64. **Drawing units = stored x scale / unit**, both from record 24 (unit = 100000 x the millimetres in one drawing unit). So the file holds paper millimetres x 100000. In surveyor coordinates for the southern hemisphere (the program's default) x and y are both negated as well; northern: not. For objects on a magnified layer, divide by the layer's magnification.

## Settings

| type | size | what |
|---|---|---|
| 1 | 428 | @60 description, @140 draughtsman, @160 department, @180 date "20261231", with copies of units, paper and scale at @33 |
| 24 | 272 | @12 u16 paper (as in NEWSCALE: 13 = A3; 16 = own size), @14 f64 scale (1:n), @22 1 = Cartesian, @24 1 = northing first, @50 1 = southern, @52 units (0 mm, 1 m, 2 inch, 3 own, 4 feet and inches, 5 decimal feet), @176 u16 angle format, @184 1 = isometric, @192 4 f64 paper corners in 1/40 mm, @226 unit symbol, @238 f64 unit |
| 25 | 106 | @84 point style, @88 f64 point size |
| 28 | 48 | grid |
| 20 | 86 | text style: the current one, and one inside every text |
| 46 | 106 | a line type, @48 its name; only those in use. Bigger with 47 |
| 30 | 62 | a layer: @10 flags (1 visible, 4 locked), @12 and @16 f32 magnification, @20 u32 line type, @24 u32 pen, @30 name. Layers are numbered from 0 in file order |
| 31 | 30 | number of layers @10 |
| 1000 | varies | preview picture of the drawing; changes with every save, some of it leftover memory |
| 21, 23, 26, 27, 32, 35, 38, 41, 42, 45 | fixed | defaults for dimensions, arrows, lines (35), views (45); not worked out |

## The drawing

**Object, type 2, size 124.** The entities after it, up to the next object, belong to it. @10 flags (1 visible, 2 set on objects in the drawn window, 8 grouped, 16 placed from a symbol file), @12 u32 length of the object with its entities, @16 u32 number, @20 parent name, @36 object name (16 bytes each), @52 hook x y, @68 box x1 y1 x2 y2, @100 f32 hatch scale (1000 in the first object of a drawing), @108 f32 rotation, @116 u16 layer, @118 u32 fill. An empty object has a box from 9.9e100 to -9.9e100 and can be skipped.

**Fill:** 0 none; 0x0F00nnnn hatch pattern nnnn; 0x0F01nnnn the same with the pen from the pattern file; 0x10bbggrr solid colour. The object's lines and arcs are the outline; a further closed shape in it is a hole. The hatch pen of STARTHATCHEX isn't kept: the hatch is drawn in the outline's pen.

Entities: @10 bit 0 = selected when saved.

| type | size | layout |
|---|---|---|
| 3 line, point | 60 | @12 x1 y1 x2 y2, @48 u32 pen, @52 u16 line type, @54 f32 width (1/10 mm). A point has both ends the same |
| 4 arc, circle, ellipse | 84 | @12 start, centre, end; @60 bit 0 = clockwise; @64 u32 pen, @68 u16 line type, @70 f32 width, @74 f32 aspect, @78 f32 angle in degrees. Circle: start = end. The radius r is that of start to centre. An ellipse has the half axis r at the angle, and r / aspect across it: `ELL [0,0] 80 0.5 0` is 80 wide and 160 high |
| 6 text | varies | @12 position, @28 two points used for its box, @60 a text style record (86 bytes), then the text, NUL-terminated, cp1252; `\n` for a new line is the two characters backslash and n |
| 7 dimension | 126+ | @12 point 1, @28 point 2, @44 text position, @60 text box, @94 u16 pen, @98 u16 angle (1/10 degree), @106 text. The text is as shown, so 50.0 mm |
| 8 angular dimension | 136+ | @12 centre, @28 start, @44 end, @94 pen, @98 text position, @117 1 = arc length, @120 text |
| 9 radial dimension | 126+ | @12 centre, @28 arrow point, @44 text position, @94 pen, @104 text with its R or diameter sign |
| 10 arrow | 68 | @12 tail, @28 head, @44 an arrow style (24 bytes, type 27): @54 pen, @58 f32 length, @62 f32 width (1/10 mm), @66 0 arrow, 1 blob, 2 slash. A bent arrow is lines and one arrow |
| 12 data item | 34+ | @12 position, @28 u16 kind (32 visible, 0 hidden, 1 "cutpt" snip corner of a symbol, 2 symbol attribute "name:value"), @34 text |
| 36 polyline | 52 + 30 n | @12 flags (2 three-point Bezier, 4 four-point Bezier, 16 closed), @22 f32 width, @32 u32 pen, @36 u32 fill, @40 u32 hatch pen, @44 f32 hatch scale, @48 u16 line type, @50 u16 n; vertex: x y, @28 u16 2 = this point is the centre of an arc from the vertex before to the one after |
| 39 block | 510 | starts a block: @6 index, @10 base x y, @34 f64 scale, @54 name, @102 size of its box. Its objects follow, in the drawing's coordinates (not from the base), up to a record of type 0. One more type 0 ends the blocks |
| 40 insert | 112 | @12 u16 block index, @14 x y, @38 f64 x scale, @46 y scale, @62 f64 angle, anticlockwise (INSERT with 30 stores -30, and draws it turned clockwise), @70 u32 pen, @74 u16 line type, @78 block name |
| 48 bitmap | 352 | @12 top left corner, @28 u16 width and height in dots, @34 two f64 size of a dot, @52 path of the picture; the picture itself is not in the DRG |
| 22 | | seen in the program's own COLORTES.DRG only; not looked at |

**Pens and types:** pen 256 = by layer. Line type 256 typed in LINETYPE was stored as 39. 240 and up are lines made of a block (LINESYMBOL), which get their own records 46 and 47.

**Text style** (type 20): @12 u32 pen, @16 u8 label origin, @17 i32 angle (1/10 degree), @21 f32 height, @25 f32 character width, @45 f32 line spacing, @49 font name, @80 u16 flags: 0x100 italic, 0x200 bold, 0x400 underline, 0x800 struck out, 0x1000 centred, 0x2000 right, 0x8000 bubble. Sizes in 1/10 mm on paper.

A symbol placed from a symbol file is a plain copy: its lines are stored turned and scaled. A deleted entity leaves nothing behind. Changed settings of a hidden layer etc. are only in the layer record.

## GEO

Construction lines and circles are kept beside the DRG in NAME.GEO, same records, stored numbers on the same scale as the DRG's: 51 (header, "CECGEOW" @17), 52 line: @12 a, b, c with a x + b y = c and (a, b) of length 1; 53 circle: @12 centre x y, radius. A cross is two lines.

## Other files

- `.BAK` = previous DRG; `.LOK` appears while a drawing is open (left behind if the program is killed).
- CEX is plain text with numbered records (`035` line x1 y1 x2 y2, `039` circle cx cy r, `037` arc, `036` polyline, `030` line type and pen, `075` text). An ellipse becomes a circle in it.
- AllyCAD DOS drawings are also called DRG, but are a different, much smaller format (354 bytes for one line) with an INI of the same name beside them. Not worked out; `testdata/fine/dos/` has one of every drawing.

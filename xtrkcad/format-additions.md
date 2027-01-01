# XTrkCad 1.1.2 layout format

XTrkCad 1.1.2 writes a line-based layout, format version 4. A layout has room settings and ordered object records. Track records contain endpoints and explicit links. Points and structures also carry their local geometry.

## Source and evidence

- Windows 3.1 XTrkCad 1.1.2, from PC MEDIA CD27, SHARE/UWIN/XTRKCAD. The expanded XTRKCAD.EXE has SHA-256 **954ef58e4d595352dbe98fe51d8f330977d9cb314619b3a19227a1d8471f1a1e**. The paired compressed XTRKCAD.EX_ has SHA-256 **c0da7cee4692e786225faf787ab04397b097c9138b757356ff1c9191a1bbda22**. [Cover disc listing](https://discmaster.textfiles.com/browse/21733).
- The comparison sample came from the Ubuntu XTrackCAD 5.3.1GA screening run. Its SHA-256 is **a8a2f48dd89c9471864374c0bc1a299a900ebed788f160d1bb27432807ca834b**. The sample stays in private reference material. [Project release page](https://sourceforge.net/p/xtrkcad-fork/wiki/DownloadInstall/).
- The legacy field names and easement formula were cross-checked against a later open source reader. The tests below identify the claims verified against 1.1.2. [Legacy joint source](https://github.com/sharkcz/xtrkcad/blob/hg/app/bin/tease.c), [modern layout file](https://sourceforge.net/p/xtrkcad-fork/wiki/LayoutFile/), [modern layout elements](https://sourceforge.net/p/xtrkcad-fork/wiki/LayoutElements/), [modern compound elements](https://sourceforge.net/p/xtrkcad-fork/wiki/CompoundElements/).

“Checked” means a controlled save, reopen, comparison or measurement. “Seen” means present in a file or screen. Field names followed by a question mark are tentative. Field positions in the tables start at 1 after the keyword. Field indices count tokens, since each text line has variable length.

## Recognition, framing and coordinates

| Line | VERSION 4 record |
| --- | --- |
| 1 | Starts with **#XTrkCad Version:**, followed by the application version and a **Date:** timestamp. Capitalization differs in the 5.3.1 sample. |
| 2 | Blank. |
| 3 | **VERSION 4**. |
| 4–5 | **TITLE1** and **TITLE2** followed by a space and the full title line. Empty titles still have a trailing space. |
| 6 | **ROOMSIZE width x height**, decimal inches, one decimal in these saves. |
| 7 | **SCALE name**, model scale of the layout. |
| 8 | **LAYERS signed_mask current_index**, each a decimal integer. Layer indices start at zero, so index 1 is the toolbar's layer 2. |
| 9 onward | Object headers at the start of a line. A nested record has an initial tab. The batch of nested records closes with a tab and **END**. |
| Last | A flush-left **END** and a CRLF. There are no bytes after it in these files. |

All legacy fixture lines end CRLF. Most fixture text is ASCII. KATO uses byte B0 for the degree sign in the crossing description, consistent with Windows-1252. The reader decodes the tested Windows layouts as Windows-1252. Other installations or editions may use another encoding. Tokens are space-delimited, and labels with spaces are quoted. Some records have more than one space between fields. Integers have no byte-order question in this layout. Positions are decimal and usually written with six fractional digits, including coordinates computed by the program. Order matters for turnout segment numbers. Keep object order as read. The examples leave gaps in object IDs after edits.

**Checked** against STRAIGHT and the rulers, the origin is lower left, x goes right and y goes up. Clockwise degrees from +y give the bearing. An open endpoint points outward along the track. The line from (5,6) to (25,12) has an eastward outgoing angle of 73.300666° at its far end and 253.300666° at the start. Metric display leaves the file coordinates unchanged, checked with STRAIGHT and METRIC. HO changes the layout setting while the existing object stays N. The N gauge of 0.3531 in and the N and HO scale ratios are given in the installed scale table. The tests do not establish the full set of legacy scale names.

**Checked** with LAYER, SHOWN and HIDDEN, layer bit k controls the visibility of objects with layer index k. SHOWN and HIDDEN have the same current index and the same track record. The mask changes from -1 (all bits set) to -3 (bit 1 clear). The second integer is the current layer, checked against LAYER and SHOWN. A hidden track remains in storage.
An independent check of the `STRAIGHT` endpoints gives 73.300756°
at the far end when calculated from their positions. The stored
73.300666° differs by about 0.00009°. Keep the file's bearing for
round trips.


## Object records

| Header | Fields in order after the keyword |
| --- | --- |
| STRAIGHT | id, layer, track width?, 0, 0, scale name, track visibility value |
| CURVE | Same 7 fields, then centre x, centre y, radius |
| JOINT | Same 7 fields, then l0, l1, R, L, flip, negate, S-curve, datum x, datum y, datum bearing |
| TURNTABLE | Same 7 fields, then centre x, centre y, radius |
| TURNOUT | Same 7 fields, then placement x, placement y, placement angle, quoted description |
| STRUCTURE | id, layer, 0, 0, 0, visibility value, placement x, placement y, placement angle, quoted name |
| DRAW | id, layer, 0, 0, 0, origin x, origin y, angle |
| TEXT | id, layer, 0, 0, 0, x, y, quoted string, size number. The record ends at the newline. |
| NOTE | id, layer, 0, 0, x, y, text length. A counted text body and a four-space-indented END follow. |

The first and second fields are checked with SPLIT and the layer saves. Values equal to 0 in the tables stayed at 0, except for the separate, checked layer field. Visible track records used -1. The precise meanings of the fixed fields and track width values are source-based or untested. The exact semantics of the visibility integer beyond these saves remain open. Keep all fields when reading.

| Indented child | Fields in order |
| --- | --- |
| **E** | x, y, outward bearing for a free track endpoint |
| **T** | target object ID, x, y, outward bearing for a linked track endpoint |
| **L** | packed colour, width, x1, y1, x2, y2 for a graphical line |
| **S** | Same fields as L, used for a turnout's straight track segment |
| **A** | packed colour, width, radius, centre x, centre y, start bearing, sweep |
| **C** | Same field positions as A, used for a turnout's curved track segment. The radius may be signed. |
| **P** | Quoted route name followed by ordered 1-based track segment indices |

- **Track endpoints.** TOUCH has coincident E endpoints on IDs 1 and 2. The tested Join produces MERGED with one longer STRAIGHT. SPLIT divides that same geometry into IDs 1 and 3 with reciprocal T records aimed at the other object and at the same point. A reader should use both the object ID and endpoint position when linking to a track with several ends. SIDING shows the turnout end links to and from two approach tracks. The small angle rounding in SPLIT is generated by the application.
- **Circular track.** CURVE stores a centre and radius, checked against the Describe display. In CURVE and EASED the start and end radial bearings in stored endpoint order give the clockwise sweep modulo 360°. The endpoints' own bearings are tangents. The observed spans are less than 180°. Other curve cases, including coincident and helical endpoints, are unverified.
- **Easements.** CORNER holds two unjoined straights. EASED holds shortened straights, a CURVE and two JOINT records. For an ordinary joint, sample longitudinal distance l from l0 to l1 and calculate the local transverse offset as l³/(6RL). Negate flips the transverse sign. Rotate (transverse, longitudinal) clockwise by the bearing and add the stored datum. Flip governs endpoint ordering in the source. Both sampled shapes reach their stored T points within the precision of the printed fields. The S-curve uses signed ranges in the later source. There is no S-curve fixture here.
- **Turnout.** POINTS and SIDING reproduce the designer's local geometry after adding the placement. Paths Normal and Reverse are lists of indices into S/C records, in source order. The paths share segment 1 before branching. These two files contain positive indices. PECO and KATO also contain zeroes between groups of path elements in their crossover, crossing or slip records. Preserve the separators. SECTIONS shows separate Left, Normal and Right routes for an original three-way turnout and two more TURNOUT headers for fixed sectional pieces, each with its own Normal path. The signed C radius marks orientation per the later compound documentation. Its magnitude and the two recorded bearings suffice to draw the visible arc in POINTS. Endpoint E/T coordinates in the layout are already absolute. Segment coordinates are local.
- **Turntable.** TABLE has centre (44,23), radius 4 and an empty nested block. The application displays the circle and a horizontal bridge. STALL1 and STALL2 show attached radial straights added by Modify. The turntable writes one reciprocal T per attachment, with the bearing pointing out from its centre. No separate bridge-angle field changed between these saves. The bridge is drawn horizontal on reopening both files.
- **Graphics.** SHAPES writes a rectangular box as four separate L objects, and a circle as A with a 360° sweep. Its shorter A has an explicit start and sweep. INK and BLUE differ only in colour, 0 and 128, besides the generated header. These are consistent with RGB packed as red × 65536 + green × 256 + blue. Blue was chosen as Dark Blue. INK and WIDE differ only in width, 0 versus 24. The Draw palette width was 3 at 8:1. The stored value is the typed width times the view scale (see below).
- **Structure.** STRUCT uses a copy of the outline in CUSTOM, with a placement origin. The local line coordinates agree. BLUE and BLUE.xti independently check that an origin can translate an unchanged local line list. SHEDBASE and SHEDTURN have the same placement origin and the same local line coordinates. SHEDTURN stores 270° and reopens with the long dimension vertical. Transform local points by the clockwise placement rotation before adding the origin.
- **Text.** LABEL adds TEXT to SHAPES. It stores the original word, its position and 9 for the chosen Small size. Size mapping and quote escaping are given under "Answers from the finer set".
- **Positioned notes.** MARKER saves an empty text line after the NOTE header and then four spaces followed by END. Its length is 1. In three notes in the supplied Cascade layout the declared count equals the body byte length with one byte per newline, despite physical CRLF line endings. That example includes a `NOTE MAIN` block for File > Notes. The reader handles the positioned note framing checked in MARKER and leaves the main-note header unsupported.
- **Grid.** SNAPPED and UNSNAP store the resulting endpoint coordinates. The grid settings did not add any records.
- **Ruler.** Saving WIDE after adding the screen ruler gave the same records other than the time in the generated comment. The reopened picture shows only the saved stroke.

## Selection and custom parameter files

**Checked** with each generated .xti. Selection export writes the version comment, blank line, VERSION 4 and the normal object list terminated by END. It omits title, room, scale and visibility settings. STRAIGHT moves from (5,6) at its minimum to (0.353100,0.353100) and preserves the length and bearing. BLUE stays in local coordinates while its DRAW origin moves. The measured margin equals the listed N gauge in these simple exports. Whether that rule applies to other scales and bounds is open. Select All produces no export from EMPTY or HIDDEN. The import command places all imported objects on the receiving current layer. LAYER and SHOWN re-saved on layer 1 in the default room, and importing LAYER with layer 3 current put the object on layer 3.

The designers write a custom parameter library in Wine's Windows directory with the .cus extension. The fixture CUSTOM.xtp is an unchanged copy of that program-generated file, renamed so that the Parameter Files dialog can find it. The file starts with the designer comment and then lists parts. Each header starts at the left edge as **TURNOUT scale "label"** or **STRUCTURE scale "label"**. The geometry is in local units, with the same child syntax and tabbed END. No whole-file END appears in this library. The comment's author field was empty. CUSTOM contains the original regular turnout pair and one structure. DESIGNS holds a 3-way turnout and two sectional pieces from three more designer forms.

## Bitmap print

The supplied bitmaps are direct program output with titles and borders turned off. Standard Windows BMP fields are little-endian. The 14-byte file header puts the absolute pixel offset at byte 10. It is 1078 in these files. A 40-byte BITMAPINFOHEADER starts at byte 14. Its int32 width and height are at 18 and 22. All the examples are positive-height, 8-bit indexed, uncompressed images. The 256 palette entries start at byte 54, four bytes per colour in blue, green, red, reserved order. Rows are bottom-up and 4-byte aligned. The last row ends at the end of the file. The observed dimensions are 480 × 240 at 5 dpi and 960 × 480 at 10 dpi in the 96 × 48 inch room. The file's pixels-per-metre values are retained as written.

**Text-mode expansion.** Where the picture has bytes of value 10 (or the header does), the file on disk has 13, 10 in their place, and is longer than the size field at byte 2. Replacing every 13 10 pair by 10 restores it (210 bytes in `testdata/fine/mixed.bmp`). The reader does this.

## Recorded actions

EXTEND.xtr is original Macro > Record output. It is CRLF text starting with VERSION 4, SCALE and ORIG, followed by PARAMETER settings. COMMAND entries identify the tools and MOUSE entries record the event code with x and y rounded to three decimal places. PAUSE records the time in milliseconds. The recording begins with an empty layout. It replays gestures rather than storing the final drawing objects, and the reader covers layouts, selections, libraries and bitmaps.

## 5.3.1 comparison

The shared 5.3.1GA LINE sample contains one graphical line on layer 0. It is LF text. Its first line names **#XTrackCAD Version: 5.3.1GA**. The third line says **VERSION 12 5.2.0**, separating the program's build version from the format-level version string. There is a MAPSCALE line. ROOMSIZE has six decimals and the sample has a detailed LAYERS record with a quoted name and a separate LAYERS CURRENT line. V4 uses a mask and numeric layer indices. The DRAW header gains a z/reserved value before its angle. The child is L3 with x, y and z at each endpoint and a decimal width. Both z values are zero in LINE. The block and file use END$SEGS and END$TRACKS. The current documentation describes UTF-8 and other new terminators and record types. Only the shared line sample was compared. Opening it in 1.1.2 produced the version 12 exceeds version 4 notice.

## Answers from the finer set (1 January 2027)

The drawings are in [testdata/fine](../testdata/fine/README.md). [check-fine.py](tools/check-fine.py) compares the reader's output with the numbers used to draw them. Byte offsets are not meaningful in this text format; places are given as record and field.

- **Line width** (`L`/`A` field 2) = the Width typed × the view scale in force when drawing: width 1, 3 and 10 at 8:1 store 8, 24 and 80; width 3 at 4:1 stores 12 (`line-width3-at-zoom-in`).
- **Colour** (field 1): Red is 16711680, Green 65280, confirming red × 65536 + green × 256 + blue.
- **Text size** (last field of `TEXT`) = base font size × 0.5, 1 or 2 for Small, Medium, Large (base 72 gives 36, 72, 144). The font face is not stored (`text-font-courier` equals `text-medium`).
- **Quotes** inside a quoted string are doubled: `"Say ""stop"" now"`, and in library names `"6"" Shade Tree"`. Accented characters are single Windows-1252 bytes.
- **Empty text** makes no record. A note closed after File > Modify with nothing in it has **length 0 and no text line**, unlike `MARKER` (length 1, one empty line).
- **Lines** are one `DRAW` object each, also in a chain or a box. A click without a drag saves a zero-length `L`.
- **Arcs** are always a clockwise start and sweep, whichever way they were dragged.
- **Moving and rotating** a drawing object changes only the `DRAW` origin and angle (`ops-moved`, `ops-rotated`); the segments keep their local numbers. Rotation is clockwise: local points turn about the local zero, then the origin is added. A turned turnout can store a negative angle (-45 for 45° counterclockwise).
- **Deleted objects** are not written; the IDs of the others stay.
- **Layers:** the mask keeps its value across File > New, and so does the current layer.
- **Joins with easements:** Sharp gives `JOINT` R 9.75, L 7; Broad R 16.5, L 11.75 (`track-join-sharp`, `-broad`). The third `JOINT` number after the ids and scale fields, `s_curve`, is 1 in `track-scurve-easement`.
- **Link precision:** the two `T` ends of one connection can differ by 0.012 in as written (`track-scurve-easement`, objects 1 and 3). The reader's link tolerance is now 0.02 in.

## Reader and open questions

Run [xtrkcad.py](tools/xtrkcad.py) with Python 3. Give it the fixture paths to validate them, or add **--json** or **--svg** with one input. The reader consumes the final byte and reports unknown records, bad lengths and unresolved links. The SVG is a geometry check. It shows centre lines, outlines and a plain text substitute. Application rail styles, endpoint marks and fonts remain display details. See the [picture comparisons](pictures/README.md).

Private supplied examples also showed TABLEEDGE, NOTE MAIN and older layout revisions. Those are outside the reader's fixture coverage. Unknown lines, other legacy encodings, full-circle tracks, tunnel states, elevation variants, persistent dimensions and untested shape or style records still need independent samples before expanding the reader.

Survey examples cover 1 (exact arcs and transitions), 3 (units and axis direction), 4 (layout scale and view scale versus real model size), 5 (numeric colour), 7 (stored text), 9 and 14 (named inlined compound geometry), 16 (layer visibility), 67 (transition curves), and 68 (connected endpoints). Point 38 is related to the marked exits and 50 is related to the explicit connections. The list of alternative traversable routes through one turnout is useful railway data beyond a plain connection between ends. Keep those paths and their shared segments in the model.

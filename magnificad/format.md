# MagnifiCAD 1.2 file layout

The layouts below were read from files written by MagnifiCAD and checked against both bundled YanoHouse drawings and the supplied symbol library. The reader emits JSON and preserves numeric parameters and raw coordinate pairs. It does not infer missing fields, resolve Amiga library paths, or tessellate curves.

```sh
python3 notes/read_mcad.py testdata/shapes.cd2
python3 notes/read_mcad.py testdata/Symbols/Standard/triangle.symbol
python3 notes/read_mcad.py testdata/screen.mcadprefs
```

## Native project

One field per LF-terminated line. Header tokens, delimiters and numeric text are ASCII. Interpret names, strings and paths as Amiga single-byte text. The reader uses Latin-1 for byte-preserving decoding and accepts CRLF for inspection. The application’s own CRLF problem was verified for DXF only. The program outputs six fractional decimal places for drawing numbers. It stores Z nowhere in the tested 2D files.

| Rows or marker | Data |
| --- | --- |
| `MCAD12`, `2D` | Project signature and kind. |
| 3 | Creation time as seconds since 1978-01-01. The fixture’s value gives the date shown by Project Information. |
| 4 | Project preferences reference. `None` in the checked files. The project requester can point to a preferences file. |
| 5–8 | Work-area minimum X, maximum X, minimum Y, maximum Y. These are not calculated geometry bounds unless explicitly set that way. |
| `PREFS` … `ENDPREFS` | Eleven lines in the checked projects. Counting from 0: value 1 is the grid type (0 dots, 1 lines), 2 the grid spacing, 4 the units (0 m, 1 dm, 2 cm, 3 mm). Changing the unit leaves every coordinate as it was. Preserve the other values verbatim. |
| `VIEWS` … `ENDVIEWS` | Zero or more four-line records with a name, two view offsets and a zoom scalar. The `Sheet` view has scale 0.891608 and the reopened 1:1 aspect display matches about 0.892 drawing units per Amiga screen pixel. |
| `LAYER` | Number, name and state, each on its own line, followed by objects up to the next layer or `EOF`. State 1 is Show, 0 is Hide (`layer-hidden`). The numbers need not be consecutive, and a layer with no objects is written too. |
| `EOF` | End. |

Coordinates are already in drawing units, X right and Y up. In the mm test, Element Information reported the line’s raw first point and its length of 210.777202, which is the difference between the raw X coordinates. In the cm section and plan, the main view reports cm. Keep the declared units alongside raw coordinates.

## Entity records

An entity starts with its integer type followed by two real parameters and four integer fields. The integer fields go **colour**, **line type**, **line weight**, **fill**. Verified from Element Information and the rectangle before and after hatching. Line type 65535 is solid, weight 1 is the thinnest, fill 0 is no hatch, and fill 2 is the diagonal pattern used in the fixtures. The number 13 was the normal line colour in the fixture palette, and 9 appears blue in the bundled cm sample. Keep the colour index independent of an RGB approximation.

| ID | Type | Parameters and payload after attributes |
| --- | --- | --- |
| 1 | Polyline | First parameter is 0 for open, 1 for closed. Alternating X/Y lines ending in `XYEND`. A closed path omits the duplicate first point. A two-point open polyline and ID 10 are distinct element types. |
| 2 | Rectangle | Four corner pairs, then `XYEND`. The example is axis-aligned. Four stored corners should be retained, including for rotated rectangles. |
| 3 | Circle | First parameter is radius. The payload is the centre, then a second (0,0) pair in the checked files, then `XYEND`. |
| 4 | Ellipse | The parameters are X and Y radii. The payload is centre, (0,0), `XYEND` in the checked files. |
| 5 | Text | First parameter is the height. Then the string (Latin-1, may be empty), font name, Amiga `TextAttr` size, style (2 bold, 4 italic) and flags (1 ROM font, 2 disk font, 32 proportional, 64 designed), then placement X and Y. No `XYEND`. |
| 6 | Arc | Two real parameters and three X/Y pairs ending in `XYEND`. The first pair is the centre. The other two are radius-distance points. The right-to-bottom visual quarter arc in the fixture has parameters (90,0), with the remaining pairs below and left of the centre. Keep the raw values and validate a direction convention against the picture before export. |
| 7 | Polycurve | X/Y input pairs and `XYEND`. It has three input points in the fixture. The exact interpolation and end treatment were not established. |
| 8 | Symbol instance | Parameters are scale and rotation (always 1 and 0 here), followed by a filename and placement X and Y, with no `XYEND`. A basename is accepted in the standard library. The program also wrote a `PROGDIR:Symbols/Standard/…` reference during the placement test. A reader should retain the link even when the definition is unavailable. |
| 9 | Polyform | First parameter is the side count. For the hexagon the first pair is its centre, then six perimeter vertices and `XYEND`. |
| 10 | Line | Two endpoints and `XYEND`. |
| 11 | Point | The first pair is the construction point. The program can add a second (0,0) pair after open/save, followed by `XYEND`. A reader should not plot that second pair as another point. |
| 12 | Group | A sequence of ordinary, attributed entity records followed by `END_GROUP`. This includes each child's full type and attributes. The fixture nests a circle and ellipse inside a group on layer 0, with their original coordinates. Nested groups beyond this level were not exercised. |

The reader stops with a line number at an unknown type. A type whose payload is not terminated with `XYEND` cannot safely be skipped by scanning for the next `XYEND`. Compare `line.cd2` and `line-dot.cd2` for the smallest addition and `shapes.cd2` and `grouped.cd2` for changes to entity order and group membership.

## Symbols, settings and plot output

- **`.symbol`** starts `MCAD1` and `2D_SYMBOL`. The remainder is an entity stream with its own terminating `EOF`, with no project header, view or layer section. The native triangle definition has points (0,0), (28.531469,32.097902) and (56.171329,0). Its placement is stored separately in the project at (180,140) with scale 1 and angle 0. The definition was looked up from the installed `Symbols/Standard` folder on reopen.
- **`.mcadprefs`** starts `MCAD1.2` and `PREFS`. The scalar stream ends with either one `EOF` or two consecutive `EOF` lines, both seen in the release. The generated screen preferences contain 640 and 512 on lines 261 and 262, followed by other screen settings, font and drafting options. The saved configuration loaded with PAL 640 × 512 interlaced, 16 colours, on the program’s own public screen. This is a different format from the small `PREFS` block embedded in a project.
- **`.ps`** begins `%!PS-Adobe-3.0` and includes a MagnifiCAD 1.2 prolog and a single page. The created date in the output header is hardcoded in the checked plot. The exported file’s prolog names procedures for lines, curves and symbols. Its transforms can position otherwise valid elements outside the page. The standalone line plot in the fixture set is unchanged MagnifiCAD output and rendered with Ghostscript. Its screenshot is a rasterization of the full page. See the guide for the settings that positioned it.
- **DXF** is an import path in this public build. A minimal LF-only R12 file containing LINE, CIRCLE and ARC loaded on a fresh start. Its project File Type read **MagnifiCAD** and was grey. A CRLF copy of the same test became empty. The DXF probes are import inputs and are outside the fixture set.
- **`.info`** files are optional Amiga Workbench icons. FS-UAE’s `.uaem` host sidecars are emulator metadata. Neither is needed to read the geometry.

## Comparison with the drawing model survey

The checked contents fit existing survey points. Parametric circles, ellipses and the native polycurve fit points 1 and 43. The units selector fits 3, indexed colour fits 5, bitmap font names fit 7, externally referenced symbols and hatch identifiers fit 8, and recursive group payloads fit 9. Named, scaled views and per-layer visibility are already represented by the view and layer entries. The extra point pair on resaving and the text loader stall are reader and application behaviour under point 30. No new shared drawing-model field was identified. Preserve the preferences reference, the undecoded attribute values and all original curve parameters for a faithful round trip.

## Additions (testdata/fine, 29 and 31 Dec 2026)

An entity record is one field per line: +0 type, +1 and +2 the two parameters, +3 colour, +4 line type, +5 weight,
+6 fill, then from +7 the payload.

- **+3 colour:** the eight swatches of the Color Palette, row by row, are 8 to 15 (`colors.cd2`). 9 is blue, 13 the default.
- **+4 line type is a 16-bit dash pattern**, decimal. Lines menu from the top: 65535, 65280, 61680, 52428, 34952,
  65416, 64250, 58596 (`ltypes.cd2`; `base`/`ltype1` pair).
- **+5 weight** is 1 to 4, the four menu entries (`lweights.cd2`; `base`/`lweight1` pair).
- **+6 fill:** 0 none, 1 to 15 the Hatch Palette swatches row by row (1 solid) (`hatches.cd2`). No pattern, angle or
  spacing is stored beside the number. A Line can carry a fill number (`mixed.cd2`).
- **Rectangle, +1:** 0 from the Rectangle tool, 1 from 3-point Rectangle. Four corners follow in order.
- **Circle, +1:** radius. Pairs: centre, then a second pair.
- **Ellipse, +1 and +2:** dx and *minus* dy of the radius point from the centre, so either can be negative
  (60,-30 and -60,30 in `ellipse`/`ellipse2`). Radii are the absolute values. There is **no rotation**: after Rotate by
  -90 degrees the centre moved and both radii stayed as they were (`ellipse-rotated`).
- **The second pair of Circle and Ellipse** is (0,0) when drawn, but Rotate and Create Symbol transform it like any
  point ((-0,200) in `ellipse-rotated`, (-100,-100) in a symbol file). A reader should ignore it.
- **Arc, +1:** sweep in degrees, counter-clockwise from the second pair about the first (centre). The Arc tool
  (clockwise) stores its *end* click as the second pair. The third pair is the end point for Counter-Arc, but not
  always for Arc: in `arc.cd2` and `arc90.cd2` it is (100,150) although the sweeps from the second pair end at
  (200,150). The screen draws second pair + sweep (checked on reopening). Compute the end from those.
- **Polyline, +1:** 1 closed, 0 open (`pline`/`plinec`). Explode makes one from a rectangle (4 corners) or a circle
  (many points), with +1 = 1.
- **Polycurve:** the input points, the last one twice when finished by double-click.
- **Polyform, +1:** side count; centre, then the vertices counter-clockwise.
- **Point:** one pair in a newly saved file.
- **Group:** type 12, then whole records (groups can nest), then `END_GROUP`.
- **Symbol instance:** +7 is the path below `Symbols/` (`Standard/flag.symbol`), then X and Y. Scale and Rotate did not
  change a placed symbol, so no file has other than 1 and 0. A `.symbol` made by Create Symbol has its origin at the
  lower left of the selected objects. (The program's own `crossed_square` has it at the top left.)
- **Explode of a placed symbol wrote every position negated:** instance at (200,150), rectangles from
  (-200,-150) to (-140,-130) (`symbol-exploded`). Seen once. The numbers are what the file says.
- **`NaN0.000000`** can stand where a decimal is expected: the program wrote four of them after a Scale given by typed
  points (`scale-nan`). It reopens and draws nothing. The reader returns `null`.
- **Views:** name, two offsets, zoom (`view-saved`).
- **Text does not reload.** Every file with a named font, including the ROM font topaz, hangs the loader at "Loading
  MagnifiCAD file". `text-height-nofont` (empty font name, size 0, written by the program) loads and draws no text.
  So the hang is in opening the font. Adding `XYEND` after the text record did not help.
- **Typed coordinates** are rounded to the screen pixel. Work area 0..572 x 0..350 on a 640 x 512 screen gave
  1 pixel = 1 mm and exact values; a larger work area gives fractions (`negative.cd2`). A circle radius follows the
  pointer, not typed values.

## PostScript as a second opinion (testdata/fine/plot)

Objects are written in mm before `drawallelements`: `x y x y w [] g Line`, `cx cy r w [] g Circle`,
`cx cy r a1 a2 w [] g Arc`. Line weights 1 to 4 become 0.5, 1, 1.5, 2; dash patterns are not written; a placed symbol
is a procedure `Symbol<name>`. Two faults in the export: the start angle of an Arc that starts below the centre loses
its sign (`arc90.ps` says 90 180, the drawing is 270 to 360), and a Polycurve becomes one Bezier through four of the
input points, which is not the curve on screen. The page `translate` is written in `cm` with millimetre figures, so
with zero offsets everything lands off the page.

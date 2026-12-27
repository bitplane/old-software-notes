# JIL2D 1b binary drawings

Atari ST, shareware release dated 2 February 1988. The preserved archive is
`Atari Forever 2.iso/serie_v/v_303/v_303.zip`, DiscMaster item 10761.
[DiscMaster item](https://discmaster.textfiles.com/browse/10761)

Archive SHA-256 `dd321b2a75b7432dfebca1da73ebe4cc7942f46b3366642e713615519af33bb5`.
`JIL2D.PRG` SHA-256 `d393ff43a836e317a753200c955b72c17a28e2a0f5f34f199e0dded2dc7da105`.

## File structure

This layout is checked on files written by JIL2D 1b. Offsets are zero-based.
Words are unsigned 16-bit big-endian values. Position components are
big-endian IEEE binary64 values, checked with the fractional points in
`ENDX` and `TWO`.

| File offset | Bytes | Meaning |
| --- | ---: | --- |
| 0 | 2 | `014d` in each native file |
| 2 | 2 | `000f` in each native file. Its meaning and other values are unknown. |
| 4 | 2 | Number of lines. `EMPTY`, `BASE` and `TWO` give 0, 1 and 2. |
| 6 | variable | Line records in drawing order |
| after last line | 2 | Number of figure instances, zero in files without instances |
| following | variable | Instance records, if present |
| following | 2 | 1 when saved with the normal DWG writer's `DWGSCALE` argument. 0 with the FIG writer or with that argument omitted. The numerical scale itself did not change this word. |
| following | 0 | End of file |

An empty drawing is ten bytes. In the retained pairs, DWG and FIG have
the same bytes up to the final word. A DWG saved through the native
writer without the optional argument also matched the FIG byte for byte.
The four-byte marker by itself only identifies the layout seen in this
edition. Use counts and the expected end of file as additional checks.
The bundled `JIL.DWG` and `MOUSE.DWG` begin with `014d 0001` and were
visibly read by 1b. The fixture files below use `014d 000f`.

The default metadata variant needs care on reopening. In the Hatari
GEMDOS setup, `.read-binary` could append two bytes to a writable
DWG after drawing it. A second read could append another byte. The
FIG copies did not acquire this trailer in the test. The fixture
files are the original saves and were kept outside the reopened
working copies. The reader reports extra bytes so that changed loader
outputs remain visible during testing.

## Ordinary line record

| Offset from start of line record | Bytes | Meaning |
| --- | ---: | --- |
| 0 | 2 | Point count for this line |
| 2 | 2 | Layer number. `BASE` and `LAYER` differ here, 0 versus 19. |
| 4 | 18 × count | Points in order |
| 4 + 18 × count | 2 | Line-end word. Observed values for straight lines are 0 and 8. The exact meaning is unknown. |

Each point has a flags word at byte 0, X at byte 2, and Y at byte 10.
The first point has a style in its top three bits, with 1 in `BASE`
and 3 in `DASH`. `STYLES` checks all seven nonzero values. The first-point mask `0800` marks construction
geometry in `CONSTR`. The ordinary point flag words observed after
the first point are 0 and 8. Preserve the raw flag and line-end
words. Their full visibility and navigation meanings are untested.

`TWO` has two independently counted lines. The six bytes after the first
line's last point consist of its end word 8, the next point count 2
and the next layer 0. They are followed by the new first point.

X goes right and Y goes up. `BASE` and the translated `OFFSET` are
byte-identical. In both, the current point became (0, 0) in the saved
drawing, and the same offset was subtracted from the rest of the drawing.
`TWO` uses one shared origin at the last point of its second line.
`ENDED` has the same drawn segments as `BASE`. Ending the line before
saving preserved the original coordinates in that test.

The default interface units are inches. The `UNITS` case changed the
`UNITS` buffer to millimetres before handing the same numbers to `add`,
and the bytes matched `BASE`. `SCALE` set the drawing scale to 2 and
also matched `BASE`. A reader can report the stored coordinates.
These tests establish neither a unit field nor a universal physical
unit for arbitrary files.

## Circular curves

Circles and arcs use the same counted point records, with extra
low flag bits describing curve control points. The clean test cases all
used layer 0 and style 1. The trailing word for the two arc cases is 2.

| Fixture | Point flags and positions in file order |
| --- | --- |
| `ARC` | `2000` (2, 0), `0002` (1, 0), `001b` (0, 0) |
| `ARC2` | `2000` (1, 0), `0013` (2, 0), `000a` (0, 0) |
| `CIRCLE` | `2000` (0, 0), `0000` (1.25, 0), `0002` (0, 0), `001b` (1.25, 0), `0002` (0, 0) |

The repeated centre and rim in `CIRCLE` represent one circle of radius
1.25. `ARC` has an endpoint, centre and endpoint. In the reversed test
the centre occurs first. There is no separate floating-point angle in
these three records. `ARC` reopens as a clockwise lower semicircle, seen looking down on
the drawing with Y up. The tested reversed sequence in `ARC2` reopens
with no segment visible. The reader keeps the control points and
matches that display. Other arc flag combinations and curves
mixed with arbitrary straight segments still need checks.

## Dimensions

The three dimension fixtures use the same outer record header as lines.
The point count is 3 and the layer word is the reserved value `7d01`
(32001). A word `2100` follows the layer. It is followed immediately
by an ASCII number format ending in a NUL, then three ordinary
18-byte point records and the line-end word. No pad byte precedes the
first point. In each test the format is `#.##` and the file occupies
77 bytes. It contains the format, rather than the calculated number
shown on screen.

The point flags at the first point are 1 for `MEASURE` (horizontal),
2 for `VDIM` (vertical) and 0 for `SKDIM` (parallel to the measured
line). The first two points are the measured points. The last point
sets the position of the dimension line. The writer retains them in
the file's coordinate system. JIL2D draws the arrows, extension lines
and label after loading. The preview reader draws approximate linear
dimension graphics. `ANGULAR` has four points with first flag 7 and
format bytes `23 2e 23 01` (`#.#` followed by `01`, the degree marker).
`RADPAIR` has two circles and two three-point dimensions, with first
flags 3 and 5 and format strings `#.##R` and `#.##DIA`. `RADIN` and
`DIAMIN` store the alternate layouts with flags 4 and 6. They each
store the rim point, centre and label placement. `TOLDIM` has flag 1
and `#.##` followed by the byte `14` and the string `0.03`, which
adds the symmetric tolerance to the formatted value. The preview reader
covers the earlier three plain linear modes.

## Hatching

`RHATCH` has its six-point boundary on layer 0, followed by a
37-point hatch record with the reserved layer word `7d03` (32003).
The hatch has the ordinary point layout with no extra header or
spacing fields. The first point has flags `2000`. For this record,
a following point with flag 0 draws a segment from its predecessor.
Flag 8 moves to that point without drawing. Two successive points
with flag 8 near the top-left corner demonstrate why taking adjacent
points in fixed pairs loses a stroke. There are 18 drawn segments
at 45°. The file stores the clipped strokes directly. The SVG
preview shows their centre lines.

## Text, figures and other formats

The `RTEXT` pair stores an ordinary three-point line followed by one
text object. The text record starts at file offset `0x42`. It has one
point, reserved layer word `7d02` (32002), tag `2200` and the
NUL-terminated text. The fields below start at the first byte after
that NUL. The two saves match up to the final footer byte.

| Relative offset | Bytes | Observed value or meaning |
| --- | ---: | --- |
| 0 | 16 | Two binary64 justification values, both −1. |
| 16 | 32 | Zero in the staged pair. Scraps of numeric commands appeared here in an earlier save. |
| 48 | 8 | Angle, 0 in this pair and approximately π/6 in the earlier rotated probe. |
| 56 | 8 | Text height, 0.5. |
| 64 | 2 | Raw word. |
| 66 | 32 | Four binary64 values. They give (2, 3) and (3.5, 3.5) in the horizontal text fixture and fit its bounds. |
| 98 | 18 | A flag word and an XY pair (2, 3). The word varied in repeated saves. |
| 116 | 2 | Zero line-end word. |

JIL2D reopened both formats with the label visible. The SVG preview
uses a generic font and approximate placement. Other label styles and
record layouts need separate examples.

`ROTATED` retains the same text record layout and a 30° angle stored as
approximately π/6. The 32-byte area is left as the program wrote it.

`SYMBOLS` has one line and two separately stored instances, `finish`
and `arrow`, both from `STANDARD.LIB`. Each follows the instance count
and has a NUL-terminated name, X, Y, angle and scale as four big-endian
binary64 values, then the raw word `1003`. The angle is in radians. The
same structure follows the ordinary line and text records in `LABEL`.
The count is followed by the instance records in reverse order of placement
in `SYMBOLS`, then the same final DWG or FIG word. The saved bytes do
not include the figure definition. JIL2D reopened both files with the
standard library loaded at startup.

The FIG fixtures are standalone geometry written by the FIG save command
or the equivalent `.write-binary` form. `.read-binary` reads them as a
drawing, but the separate definition importer `.addfig` rejected a new FIG
with “bad version number.” A write of the active stock library produced an
1887-byte `.LIB` beginning `006f 0001`. The re-export orders the named
definitions differently from the release's supply. Library definition
records have not been mapped here.

`.MON` and `.PI3` screen files written by this release have 32,034 bytes.
The high-resolution Degas header is a 16-bit mode word and 16 two-byte
palette entries, followed by 32,000 bytes of screen bitmap. These saves and
their reopen screenshots show the same original pentagon sheet. `STEP.FNT`
has the same `014d 000f` header and record layout as a plain `.FIG`. It is
a one-polyline font containing an original glyph in the A cell at X = 65.
The font loader accepted it directly and rendered the custom glyph.

The ASC, DXF, IGS, PLT and GEM writers were unavailable in this edition.
The screening polyline has the same header, line structure and final 1 as
the regular native saves.

## Reader and shared drawing model

Run the reader with Python 3.10 or newer. It prints the stored values
as JSON or writes a preview with `--svg PREVIEW.svg`. Its supported
subset covers the first series of test drawings and checks for unknown
records, invalid coordinates, truncation and trailing bytes. The additional
fixtures include mixed straight/arc paths, other dimension modes and
external figure instances. Use JIL2D for those previews. The parser can
read the new plain polylines and rotated text in isolation. Styling,
dimension arrowheads and font rendering are outside its exact preview model.

Relevant survey points are **1** (native curves), **3** (units and Y
direction), **4** (drawing scale versus stored geometry), **10** and
**13** (measured points and regenerated dimension graphics), and
**16** (a layer number on each ordinary line). The retained label confirms **7**. The save origin follows the current point in
the tested writer. For exchange, keep the stored origin and avoid
inferring an absolute reference from the path geometry.

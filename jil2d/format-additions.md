# JIL2D 1b binary drawings

Atari ST, shareware release dated 2 February 1988. The preserved archive is
`Atari Forever 2.iso/serie_v/v_303/v_303.zip`, DiscMaster item 10761.
[DiscMaster item](https://discmaster.textfiles.com/browse/10761)

Archive SHA-256 `dd321b2a75b7432dfebca1da73ebe4cc7942f46b3366642e713615519af33bb5`.
`JIL2D.PRG` SHA-256 `d393ff43a836e317a753200c955b72c17a28e2a0f5f34f199e0dded2dc7da105`.

## File structure

Checked on files written by JIL2D 1b (the first series in `testdata/` and the
larger set in `testdata/fine/`, 232 files read by `tools/jil2d.py` with no bytes
left over). Offsets are zero-based. Words are unsigned 16-bit big-endian,
numbers are big-endian IEEE binary64.

| Offset | Bytes | Meaning |
| --- | ---: | --- |
| 0 | 2 | `014d` |
| 2 | 2 | version. `000f` is written by 1b. `0001` is in the supplied fonts and sample drawings; `.addfig` accepts only this |
| 4 | 2 | number of records |
| 6 | | records, in drawing order |
| | 2 | number of figure instances |
| | | instances |
| | 2 | number of text buffers that follow. The DWG save gives `DWGSCALE` and writes 1, but leaves the buffer itself out |
| | | text buffers, each with a name, its contents and a command that end with a zero. Only after `save-textbuf DWGSCALE` and `.write-binary all NAME.DWG TEXTBUFS` |

When the program opens a file with buffers it sets each, does the command that the
buffer had before if the contents changed, and then takes the new command. So a
scale in a file is only used if `DWGSCALE` is there twice: first `1` with
`.draw-scale $DWGSCALE`, then the real one with `print-title`, which is the usual one.
Without that, `.draw-scale $DWGSCALE` has to be typed.

An empty drawing is ten bytes. A DWG and a FIG of one drawing differ only in
the last word. The command is `.write-binary <attribute> <file> [<savebuffer>]`:
one buffer name at most.

## Records

Every record starts with three words: point count, layer, attribute.

Attribute: bits 13-15 line style 1-7, `0800` construction, `1000` selected (a
copy made with `.copy` and an exploded figure were saved with it set), `0100`
dimension, `0200` text. Layers 0-31999 are drawing layers. 32001 dimension,
32002 text, 32003 hatch.

### Lines and hatching

`count` points of 18 bytes: x (8), y (8), **flag word (2) belonging to that
point**. (An earlier version of these notes put the flags before the
coordinates; that read the attribute word as the first point's flag and the
last flag as an "end word", and got the hatch rule backwards.)

| Flag bit | Meaning |
| --- | --- |
| `0008` | a straight segment runs into this point from the one before. On the first point: from the last point, which closes the path |
| `0002` | the point belongs to an arc |
| `0001` | arc centre: the arc runs from the point before to the point after |
| `0010` | on a centre: clockwise (seen with Y up). Without it, counter-clockwise |

So an arc is start `2` (`a` if a line runs into it), centre `b` or `1b`, end
`2`. `arc+` writes `1b` (clockwise), `arc-` writes `b`. A circle is five points:
centre `0`, rim `2`, centre `1b`, rim `2`, centre `0`. Ellipses and polygons
are plain segments (an ellipse has a point every 5 degrees, 73 for a full one).
`close` rotates the point order and sets bit `0008` on the first point
(`TRICLOSE` starts at its second typed point). A path with one point draws
nothing visible. Arc with its centre first (`testdata/ARC2`, made by `reverse`)
shows nothing in JIL2D.

A hatch is one record of the same shape: pairs of points, flags `0` then `8`,
one stroke per pair, stored already clipped. Type, angle and spacing are not
kept. Iron (type 0) is single lines at the spacing. Steel (type 1) is pairs of
lines a quarter of the spacing apart, and in `HATSTEEL` parts of some strokes
are missing from the file, as they are on the screen. `HATHOLE` holds two
zero-length strokes where the hatch meets the circle.

### Dimensions

Attribute `2100`, then the format string (NUL-terminated, no padding), a word
for the kind, then the points (x, y, flag). Kind: 0 sloping, 1 horizontal,
2 vertical, 3 and 4 radius (from outside, from the centre), 5 and 6 diameter
(from outside, right across), 7 angular. Points: the two measured ones and a place
on the line; centre, a point on the circle and the bend in the line to the number
for the round ones; a point on one leg, the corner, a point on the other and the
middle of the number for 7. `RADPAIR`, `RADIN` and `DIAMIN` have the point on the
circle first, so the program draws their lines around that.
The number shown is not stored.

The program draws them in inches on paper, divided by `DWGSCALE`: letters 3/16 high,
arrows .2 long, lines from .05 past what's measured to .1 past the dimension line.
A sum such as `#:dimval*25.4:` works too, with two decimals. `#:frac:` forgets a
fraction that rounds to 32/32, so 5.99 shows as 5.

Format strings seen: `#.#`, `#.##`, `#.###`, `#:frac:`, `#:ft-in:`,
`#:in2mm:`, `#:in2dual:`, `#:'":`, `#.##R`, `#.##DIA`, `#.#` + byte `01`
(degree), `#.##` + byte `14` + `0.03` (symmetric tolerance). Drawing scale,
overshoot and text size are not in the record: `DIMSCL2` and `DIMOVR` are the
same bytes as `DIMBASE`, and show 4.00 when reopened.

### Text

Count 1, layer 32002, attribute `2200`, then:

| Bytes | Meaning |
| ---: | --- |
| n+1 | the text, NUL-terminated, Atari character codes stored as typed. May be empty |
| 16 | justification x and y |
| 32 | unset memory: zeros, or scraps of earlier strings and macros |
| 8 | angle, radians |
| 8 | height, in inches on paper: on the screen it's divided by `DWGSCALE` |
| 2 | raw word, varies |
| 32 | four numbers: corners of the text's box |
| 2 | raw word, varies |
| 18 | anchor x, y, flag 0 |

A letter's square is as wide as the height, and rows after byte 10 are 1.5 heights apart.
Byte 1 is the degree sign, 15 a diameter sign and 20 plus-minus. A byte from 128 on shows
the glyph for 256 less that, so `9e` shows as `b`, and there is often none. There's none for
`& * @ \ ^ _` and for 96 and 123 to 126. An `@` in a text makes the program draw for ever.

### Figure instances

Name (NUL-terminated, no padding), x, y, angle (radians, only single precision:
45 degrees is `3fe921fb60000000`), scale, attribute word (`1003`, or `0003`
after `unselectall`, scale or mirror). Newest first. One scale for both axes,
no mirror field: mirroring the `finish` instance in `FIGMIRR` about x = 2 moved
it to (3, 2) with angle -63.43 degrees. `.explode` leaves plain line records.
The definition is not in the drawing.

## Figure library (.LIB)

`006f`, version `0001`, number of figures, then for each: name
(NUL-terminated), record count, records as above. A figure holds lines only.
`.addfig` on a file that has instances keeps its lines as the definition and
adds those instances to the current drawing (`NEST.FIG`, then `MYNEST`, which
has loose `flag` and `arrow` instances besides `nest`). `.delfig` of a figure
that something still names can leave an empty entry in a written library.

`.addfig` reads version `0001` only, so a figure saved by 1b is rejected with
"bad version number". With the version word of a copy changed to `0001` it
loads, and `.writefiglib` writes it into a library (`testdata/fine/MY.LIB`).

## Layers

Only each record's layer number is saved. `hide layer` moves the lines into an
internal bin, so a drawing saved while a layer is hidden does not contain them
(`LAYHIDE`).

## Coordinates and units

X goes right and Y up, in the program's units. The unit setting and the drawing
scale are not saved by the usual commands. Opening gets slow with many points in one line:
8 s for 1000, 27 s for 2000, and no end with 4000. A drawing with 5000 lines of two points opened. Saving with a live current point can shift the drawing so
that this point becomes (0, 0) (`testdata/BASE` and `OFFSET`); ending the line
with `newln` first keeps the typed numbers, which all of `fine/` does.

## Other formats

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

## Reader

`tools/jil2d.py FILE` (Python 3.10 or newer) prints the records of a DWG, FIG,
FNT or LIB as JSON; `--svg PREVIEW.svg` draws a rough preview (lines, arcs,
hatching, text in a generic font, dimension points without arrows or figures,
instances as their names). `geometry()` in it applies the flag rule.

Relevant survey points are **1** (native curves), **3** (units and Y
direction), **4** (drawing scale versus stored geometry), **10** and
**13** (measured points and regenerated dimension graphics), and
**16** (a layer number on each record). The retained label confirms **7**.

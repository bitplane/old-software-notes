# Thinking2D .2d format

Both packages contain six samples with the same names and byte content.
They use the [MFC persistent-object structure](https://learn.microsoft.com/en-us/cpp/mfc/tn002-persistent-object-data-format).
The samples are inputs for analysis only.

In Thought2.2d the first two bytes are `fd 00`. The first record starts
`ff ff 03 00 05 00` followed by the ASCII class name `CLine`. This is
the MFC new-class tag, schema 3, and name length 5. Later lines start with
`01 80`, which refers back to that class. The drawing records contain
little-endian values. There is no textual format signature at the start
of this sample.

The reader consumes exactly the declared objects and reaches EOF in all
nine samples from the 3.0 archive. The leading word is the item count in
those files. The load map starts at index 1 and grows by one for each class
declaration and each new object. Class references use the high bit of the tag.
The drawing order is the list order.

Every class seen in the samples uses schema 3. Record lengths below
exclude the archive tag and any class declaration.

| Class | Bytes | Fields after coordinates and colour |
| --- | ---: | --- |
| `CLine` | 28 | Two 32-bit pen fields |
| `CRectangle`, `CRectRound`, `CCircle` | 32 | Three 32-bit fields |
| `CCircleFill`, `CRectFill`, `CRectRoundFill` | 28 | Pen width, centre cross flag, fill style (see "Corrections") |
| `CFloodFill` | 28 | Fill style and brush colour |
| `CArc`, `CChord`, `CPie`, `CBezier` | 48 | Two further XY pairs and three 32-bit fields |
| `CPieFill` | 44 | Two further XY pairs, pen width, centre cross flag, fill style |
| `CTrigon` | 28 | Thread distance setting and vertical-axis flag |
| `CText` | 21 + text length | Length-prefixed string |
| `CMeasure` | 25 + text length | Length-prefixed string, then a 32-bit flag |

The common first 20 bytes are four signed 32-bit coordinates and a
32-bit Windows colour value. In the tested default settings, the status
bar's positive down-screen Y is stored as a negative number. For arcs
and pies, the first pairs describe the elliptical box and the extra
pairs describe the directional picks. In the Bézier test the pairs are
start, first control, second control and end, in that order. Radial
Circle and Ellipse both
write `CCircle`. Radial Circle Fill and Ellipse Fill both write
`CCircleFill`. Filled Chord and Filled Pie both wrote `CPieFill` and
both displayed sectors in the tested drawing.

`red-solid.2d` and `red-dash.2d` differ only in the last 32-bit field
of the line. Solid is 0 and Dash is 1. The line width field is 1 in
both. At the same endpoints `black-solid.2d` confirms that pure red
changes the first byte of the Windows colour word to 255.
`red-box.2d` and `hatch.2d` have the same bounds and colour. Their fill
styles are 1 and 4 for Solid Fill and Diagonal Cross. In `fill-styles.2d`,
the values for all fourteen menu choices in menu order are 1, 2, 3, 4,
5, 6, 7, 8, 10, 9, 12, 14, 13 and 11. The five pen style indices are 0
through 4 in menu order. Moving the width slider changed the saved width
from 1 to 4 in `pen-styles.2d`.

The Fill Brush wrote `CFloodFill` with its seed in the first point and
(0, 0) in the second. The usual colour word was zero in both controlled
examples. The last DWORD contains the brush colour in Windows COLORREF
order. It changes from 0 to 255 between the black and red brush fixtures,
with the other 93 bytes identical. The visible interior did not fill in
these Wine runs. The role of the common colour word for this class is
still unverified.

`threads.2d` confirmed that increasing the Thread Distance slider changes
the first `CTrigon` parameter and checking Flip to Vertical Axis changes
the second from 0 to 1. The rendering formula is still unverified.
Free Drawing and Rubber both wrote ordinary line records. Rubber used
RGB (255, 255, 255) and width 12. Parallel Line wrote the input line and a
second line offset by the same vector at both ends. Contiguous lines,
concentric outlines and generated joints also persist as separate
objects, using the normal classes.

Text is stored as a length-prefixed string. For plain text the XY pair
is repeated. Measured lines keep the displayed label, including a
trailing space in the test. The strings in the samples and test files
all use a one-byte length. The reader decodes them as Windows-1252.
There is no font name or point size in the tested text payload.

An empty save is exactly two zero bytes. None of the checked drawings
has a trailing block. File content is a list of drawing actions. The
position in that history at open defaults to the start in the tested
versions.

Run `python3 -I notes/tools/read_2d.py drawing.2d` from this handoff's root.
It checks bounds and reports unsupported classes with their record
offset. The parser preserves any trailing bytes in the output so they
remain visible during analysis.

The axis inversion and magnifier buttons can change the stored geometry.
Compared with `line-box.2d`, `invert-x.2d` writes X′ = 27195 − X
and `invert-y.2d` writes Y′ = −20396 − Y at the tested window size.
`zoom-in.2d` stores both coordinates scaled by 1.25 and truncated toward
zero. The explicit test of a right-button pan written using Save As
gave identical bytes, as did switching the display to Low Metric.

## Additions (from `testdata/fine/`)

Offsets are from the start of a file that holds one object: two bytes of count, then
`ff ff 03 00`, a two-byte name length and the class name, then the data. All values are
little-endian, 32-bit unless said.

### CPolygon (new: not in any sample or earlier drawing), 40 data bytes, file of 56

| Offset | Field | Settled by |
| ---: | --- | --- |
| 16 | x1, y1, x2, y2: the base line | `polygon` |
| 32 | colour | |
| 36 | x3, y3: the third point | `polygon` / `polyoff` differ at 36–37 |
| 44 | pen width | `polywide`: 4 instead of 1 |
| 48 | pen style | `polydash`: 1 instead of 0 |
| 52 | always 2. A constant in the program's constructor call; the drawing code branches on it (1 to 4) | |

It comes from the last button of the lower toolbar, which has no tooltip (command 32842).
Replay draws the base line only. `read_2d.py` now reads it.

### CTrigon, data at 15

Offset 35 is the Thread Distance value d (10, 13, 20 in `thr-a`, `-b`, `-c`), offset 39 the
vertical flag. The curve is a cosine that is fixed to the sheet, not to the drag. In High
Metric units, with Y counted down and the box (x1, y1)-(x2, y2), centre (xc, yc), width w
and height h:

- flag 0: `y(x) = yc - (h/2) * cos(x / (25*d))` for x from x1 to x2
- flag 1: `x(y) = xc + (w/2) * cos(y / (25*d))` for y from y1 to y2

So the period is `2*pi*25*d` (1571, 2042, 3142 units). This was compared by eye with the four
reopened pictures and agrees to a few pixels. It was not tried in other units or after zooming.

### CMeasure

The 32-bit value after the string was 1 for horizontal, vertical, diagonal and hand-labelled
dimensions, so it is not orientation or custom-label. Meaning still open. Only the automatic
label ends in a space.

### CText

String length byte at 33, characters from 34, Windows-1252 (`text-8bit`). The program keeps
at most 20 typed characters: with 300 typed (one trial) the length was 23 and the last three
bytes were `bc 14 45`, apparently read past the end of an unterminated 20-byte buffer. A
reader should not assume that bytes past the 20th are text. The Add Your Text box opens with
the previous text still in it.

### CLine colour, CFloodFill

Colour at 29 is R, G, B, 0 (`col-org`: `ff 80 40 00`). In the two-object flood files the
brush fill style is at offset 86 (`flood-a` 1, `flood-b` 4).

### What is not stored

- View → Centre: `cen-on` and `cen-off2` are identical, and the first of the three fields
  after a CRectangle's colour is 1 in both. So that "centre flag" is not the menu setting.
- History position: saving after Go Back keeps every step (`back` = `two`).

### Classes in the program

`2DCad.exe` registers these serializable classes, all schema 3: CLine, CRectangle, CRectFill,
CRectRound, CRectRoundFill, CCircle, CCircleFill, CArc, CChord, CChordFill, CPie, CPieFill,
CBezier, CMeasure, CPolygon, CTrigon, CText, CFloodFill (and the base CFigure, schema 2).
Only CChordFill has not been produced: Filled Chord, from the button and from the menu,
writes CPieFill. `read_2d.py` does not read CChordFill.

## Corrections, found by writing files

- The field that these notes call the centre flag is the pen width. The flag for the cross in the centre comes after it, and then the style.
- A `CChordFill` that's written by hand opens and is drawn, though no command in the program makes one.
- An empty drawing is two zero bytes. The program opens a drawing of 70,000 objects.

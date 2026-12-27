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
| `CCircleFill`, `CRectFill`, `CRectRoundFill` | 28 | Fill style and centre flag |
| `CFloodFill` | 28 | Fill style and brush colour |
| `CArc`, `CChord`, `CPie`, `CBezier` | 48 | Two further XY pairs and three 32-bit fields |
| `CPieFill` | 44 | Two further XY pairs, fill style and centre flag |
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

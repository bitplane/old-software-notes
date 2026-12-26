# mCAD 1.2.5 drawing files

These observations come from mCAD 1.2.5 saves, the bundled `stage.cad`,
`OptoDAC.cad` and `Part/` files, and the input-format example in Tim Mooney’s
`mCAD.doc`. Native drawing and part files share one grammar. Plot and print
output use separate device protocols.

## Native drawings and parts

A saved drawing is ASCII text with LF line endings. Its first line is a
coordinate pair. There is no magic value or version, units, scale or bounds
header. The `.cad` suffix is conventional. Part Save As writes the same
records under a bare name.

Each object starts with one or more lines of whitespace-separated `X Y`
coordinates, followed by zero or more trailer directives and a blank line.
The drawing uses user coordinates with positive X right and positive Y up.
mCAD writes five digits after the decimal point. The original manual’s example
uses integers and trailing prose comments after the two coordinate values.
Connect vertices consecutively in file order. An object’s closure is explicit
when it repeats its first point. The following is the complete simple-line
fixture.

```text
203.44289 503.33332
416.27543 503.33332
*C 4

```

| Trailer | Meaning | Evidence |
| --- | --- | --- |
| `*C n` | Pen index in the 16-slot mCAD palette. | All fresh fixtures store `*C 4` for the default black pen. Bundled drawings include other indices. |
| `*L n` | Line style index. | In the controlled line pair, changing the solid line to the third LineType menu sample adds `*L 2`; geometry and `*C 4` remain identical. The solid fixture omits `*L`. |
| `*>` | Joins the current object to the next object. A run of links makes one group. | In the controlled grouping pair, only one `*>` is added after the box vertices. The circle is next and ends the group. The arc remains separate. |

Trailers are in the same block as their points. In the grouped fixture the
writer emits `*>` before `*C 4`. The manual’s example also shows `*L` after
`*C`. Multiple consecutive marked objects in the bundled parts establish
longer groups. The writer observed here represents membership as contiguous
runs of primitives. There is no observed marker for a group tree or group
name. The manual describes merging groups when regrouping their members.

The **Box**, **Circle**, **Arc** and text commands all serialize as the same
connected-stroke representation as **Line**.

- The box test has five vertices, with the first repeated at the end.
- The circle has 37 vertices including its closing repetition. The arc in the
  same file has 11 vertices and an open path. These counts are for these exact
  drawings. Preserve the stored vertices rather than inferring analytic
  geometry from a point count.
- The **CAD** lettering has three separate open strokes of 8, 5 and 7
  vertices. The visible letters come from the shape of the strokes. There are
  no literal glyph codes in this save.
- The saved part contains the first two strokes of the grouped drawing.
  Reopening that drawing and saving the selected part changed three X values
  from `150.23475` to `150.23476`. This documents a small load/save
  roundoff. The input units and source file precision are retained in the
  fixtures.

Display bounds can be obtained from the full set of points. On Project Open,
mCAD automatically fits the content. A solid line spanned nearly the full
viewport in the reopening capture. A Part Open places the group with the
mouse, so its screen capture shows insertion coordinates. The disk’s
`mCAD.rgb` holds 16 whitespace-separated hex RGB values, using one nibble per
channel. It is independent of native drawing files.

### Reader

```bash
python3 programs/mcad-amiga/new/read_mcad.py programs/mcad-amiga/new/testdata/grouped.cad
```

`read_mcad.read(path)` returns a `Drawing` whose `groups` are tuples of
polylines in file order. Standalone objects are one-element groups. A
`Polyline` carries its point pairs, pen index and line type. Missing style or
pen fields are represented by `None` so callers can apply their own defaults.
The CLI emits the same structure as JSON.

The reader accepts whitespace and trailing comments on point lines. It also
accepts an object boundary immediately after an explicit trailer and skips
nonnumeric comment lines as a reader convenience. Those additional
tolerances do not establish how mCAD handles all hand-written files. It
reports malformed coordinates, unknown star directives and a group link at
end of file. There is no extension check. It was checked with all seven native
fixtures, the two bundled drawings and the 16 bundled parts.

## HP-GL output

`line.plt` is the whole-drawing plot from mCAD’s **Plot** command. It starts
with `DF;` and `SC 0 10000 0 10000;`. The next bytes are ESC-dot
handshaking commands ending with colons. They are embedded in the raw file.
`SP4;` selects pen 4 for the observed line, followed by
`PU2233 6665;PD4218 6666 ;`. Numbers here are in plot coordinates, with
whitespace between the X and Y values. The slight difference between Y
values is present in the actual plot even though the corresponding CAD
coordinates have equal Y. `SP;` occurs throughout the file, including empty
pen slots. The manual describes plot coordinates being scaled to the
0–10000 range and cautions that the stream layout can vary by release.

**..1 Pen** creates `.plt0` through `.pltF`. In this sample, suffix 0
contains the initialization and no path. Suffix 4 contains the same
pen-up/pen-down path, with pen 1 selected. The other fourteen files contain
only the pen-selection and end commands. These empty pen files are kept as
part of the complete output. The preview plots each stream on the same
0–10000 square. It draws pen-down paths and ignores device setup.

## Printer output captured to a file

The extension `.prn` is a chosen filename. mCAD takes the destination from
line 2 of `mCAD.prtdef`. The specimen uses the bundled rotated Epson-style
definition with only this destination changed. Its 94,680 bytes contain
these components.

1. Nine setup bytes, `1B 40 1B 23 1B 3C 1B 41 08`.
2. 98 bands of 966 bytes. Each starts with `1B 4C C0 03`, then contains
   960 bytes of pin masks, then `0D 0A`.
3. Three closing bytes, `0C 1B 40`.

Bytes advance across each band left to right. Bit 7 is the top dot in a
band and bit 0 is the bottom. The definition requests 780 rows. The stream
emits full eight-pin bands, giving a decoded image 784 rows high. The PNG is
the decoded raster at 960 by 784 pixels. Its vertical stroke corresponds to
the native horizontal line, rotated by the selected printer definition.
These field lengths apply to this particular definition. Other printer
definitions change the prefix and suffix sequences, size, orientation and
pins.

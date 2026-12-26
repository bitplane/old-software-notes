# Generic CADD drawing records

This note covers the six unmodified `.GCD` files that ship with the 6.0 Limited Demo Version and the workshop's original drawings saved by retail 6.0. The retail writer identifies its files as `GENERIC CADD Ver 6.0.1`. The reader checks record boundaries and retains unknown fields and payloads. Run it on a local copy of a drawing.

```sh
python3 -I tools/read_gcd.py DRAWING.GCD
python3 -I tools/read_gcd.py --entities DRAWING.GCD
```

## Checked against the files

Offsets start at zero. Integers and coordinates below are little-endian.

| File on the disk | Version in header | Record stream offset | 10-byte records | Entity headers |
| --- | --- | ---: | ---: | ---: |
| `COFFEE4.GCD` | 5.0 | 539 | 1,989 | 385 |
| `ELECT.GCD` | 5.0 | 558 | 12,312 | 2,904 |
| `DEMO.GCD` | 6.0.0.2 | 1,258 | 10,430 | 2,304 |
| `ENVIRON.GCD` | 6.0.0.2 | 1,258 | 0 | 0 |
| `FONTS.GCD` | 6.0 | 1,258 | 15,126 | 4,400 |
| `HATCHES.GCD` | 6.0 | 1,258 | 12,542 | 3,527 |

Entity totals include definition boundaries and drawing metadata. They differ from the count of objects visible on screen.

| File offset | Bytes | Meaning |
| --- | ---: | --- |
| `0x00` | 1 | Header variant. The 5.0 files have 1 and the 6.0 files have 3. |
| `0x01` | 4 | Offset of the first record. The two 5.0 headers have different lengths. |
| `0x05` | 1 | Byte count of the version label. |
| `0x06` | Variable | Version label, starting with `GENERIC CADD`. Ignore bytes after the declared length. |
| `0x42` | 4 | Number of 10-byte records, including the end marker where present. |

For all five nonempty files, the stream fills the rest of the file. The last record has two `ff` bytes followed by eight zeros. The empty environment file has a single DOS end-of-file byte `1a` past the header.

### Entity boundaries

An entity starts with a 10-byte record. The first two bytes are zero. Byte 2 is the entity type. Bytes 3 through 7 vary with the entity. Bytes 8 and 9 give the number of following records. Coordinate records for simple shapes have a two-byte index starting at 1, followed by two IEEE binary32 numbers. Other payloads use those ten bytes for names, flags, pointers, or other data.

There is a useful 5.0 exception. In the two samples, type 32 headers declaring 7 payload records use 5, and types 42 and 52 declaring 6 use 4. In those cases the next entity starts two records sooner. The reader checks for the earlier boundary. The 6.0 samples use the shorter counts in their headers. This finding is limited to the supplied files.

### Fields read by the tool

| Type in decimal | Reading |
| --- | --- |
| 1 | One point record for a standard drawing point. |
| 2 | Two point records give line endpoints. |
| 10 | Two point records fit a circle center and a point on its rim. |
| 11 | Three point records fit an arc through three points. |
| 12 | True ellipse. First and second points are the major-axis endpoints. Third and fourth are the minor-axis endpoints. |
| 13 | Interpolating spline through at least three supplied points. |
| 14 | Cubic Bézier in start, first control, second control, end order. |
| 30 and 31 | Start and end of a component definition. The name is in the second payload record of type 30. |
| 32 | Component placement. The first two records fit insertion X/Y and scale X/Y. The fourth is a name. |
| 100 | Named view. The first two records are coordinate pairs and the third is a name. |
| 102 | Layer name. The first byte of the payload gives its length. |

Types 20/21, 40/41, 50/51 and 70/71 also pair up as definition boundaries in the samples. Coordinates inside a definition are local to it. The reader keeps their depth and preserves all payloads. It does not expand placements or render the drawing. Some component and view names are longer than nine bytes. Their first data record gives the full length, and the rest continues in the following record after a `0a` tag. It uses DOS code page 437 for strings. These samples mainly establish ASCII names.

### Results from controlled retail saves

- The four counterparts to `LINE.GCD` change the entity header at exactly one byte apiece. Offsets from the start of the 10-byte entity header are 3 for layer, 5 for color, 6 for line type and 7 for width. Values in the pairs are layer 0→7, color 11→14, type 0→2 and width 0→3. Session settings in the drawing header can also change. Byte 4 remains zero in these top-level line pairs and is 1 for the PAD definition's member geometry. The pairs leave byte 4's full meaning open.
- `CIRC2` and `CIRC3` store identical entity records despite the different construction inputs. `ARC2` and `ARC3` both store type 11. The calculated endpoint in `ARC2` differs from the exact `ARC3` endpoint by about 0.00000024 drawing units in Y. The two fixtures also differ in color.
- `HATCH` has definition records 50/51 and a type 52 placement. `FILL` has 40/41 and a type 42 placement. The four-sided test boundaries and their endpoint order are known. `TEXT` uses type 20/21 glyph definitions and a type 24 line placement. Its text is MAIN-font `PANEL A`.
- `DIMS`, `ANG45`, `RADIAL` and `DIAMETR` put types 62, 63, 64 and 65 alongside their reference lines or circle. `LAYVIEW` confirms type 102 is a layer name record and type 100 a named view, with the 7-character names OUTLINE and OVERALL respectively. `TAGPAD` has types 70, 71, 72 and 73 alongside its component definition and placement. Its corresponding ASC and Lotus files expose the attribute's field and value independently.
- `PAD.CMP` begins with a type 30 definition, without a GCD file header. Its type 31 record declares one payload record. The end record's first two bytes are `ff ff` and its final four bytes happen to be binary32 1.0. The Level 3 `LINE.DWG` is also a bare stream of ten-byte records, one line and the end marker. Use the GCD inspector on the headered files.
- `TAG.ATB` is sixteen ten-byte records without a GCD file header. It starts with type 70 and contains the definition name TAG, field label ID, and default A17. Type 71 and one payload record precede the `ff ff` end record.

### Fields that need another check

- Four floats at `0x46` fit minimum X, maximum X, minimum Y and maximum Y. Four more at `0x78` fit a stored view rectangle in X/Y corner order. `DEMO` and the empty `ENVIRON` share both sets of values, so a reader should not assume that these are current geometry extents.
- The reader keeps entity attributes in hex. Style inheritance on placements, and any differences in the flags on built-in shapes versus definition boundaries, need further paired files.
- Definition records carry numbers that look like record references. Names are present in component definitions and placements. The workshop survey warns that the recorded numbers can be stale. No placement resolution is attempted.
- Text, dimensions and hatches need their own decoder. The survey describes embedded definitions for glyphs and hatch patterns and stores dimensions with generated graphics. The current samples establish record boundaries for those groups. Their full meaning and behavior on older or newer variants still need checking.

The Generic CADD row in `shared/notes/survey.md` and its notes on fonts, dimensions and component names cover more object types. The survey suggests a 65,535 limit. The field at `0x42` occupies four bytes in these files, and none tests that limit.

## Display cross-check

I loaded both 5.0 drawings into the demo at the default insert origin and fit the drawings. I fit a common translation and scale to the on-screen line endpoints. The same mapping put the decoded arc paths on the ink to within a median of one pixel in both pictures. Circle projections were also close to the ink, with some larger errors on individual circles. This supports the line, center/rim and three-point arc readings. It does not test dimension construction, clipping, line styles, font strokes or exact rasterization.

## Plot formats

The HP 7475A disk output, with suffix `.DPF`, is HP-GL. The captured stream begins with an escape sequence for the device, then `IN`, `PA`, `VS`, `IP` and `SC`. Pen positions after setup are absolute integer pairs, with `PU` and `PD` separating pen-up and drawing movements and `SP` selecting a pen. The holes are short straight pen segments. This is page-space data.

The PostScript driver writes `.DEV` and `.EPS` files with an EPSF-1.2 header, a bounding box and a small path prolog. The device file includes `showpage` and a final Control-D. Both plotted files render to the same page marks if the viewer supplies a page for the EPS. All three plot exports include a demo stamp made of paths. The HP-GL output has no textual labels describing the entities. PostScript has no embedded font in the fixture.

In review, a second reader reached the end of all six bundled drawing
streams and matched the header counts above. The demo reopened
`COFFEE4.GCD` from a separate DOS drive copy. Its 5.0 drawing showed
the vessel and dimensions when fitted to the screen.

### Retail printer and raster files

The Epson 8-pin high-resolution printer produces an ESC/P stream in `.PRF`. This line fixture uses `ESC L` blocks of eight vertical dots per byte and `ESC 3`, `ESC J`, line feeds and carriage returns to position successive strips. These bytes describe a page, as do the existing three plots.

The six raster exports each contain the same 510 dark pixels. PCX, GEM IMG and MSP 2 reproduce the same 640 × 480 bitmap. The BMP, TIFF and MSP 1 outputs each carry 410 complete bitmap rows, even though the headers report 480, 479 and 480 respectively. The BMP file-size field is zero. TIFF omits the strip-byte-count tag. Their previews show the rows written to the disk. In top-down order those are the first 410 rows for TIFF and MSP 1 and the last 410 rows for BMP. No file was padded or repaired. The small [raster and printer fixture renderer](tools/render_exports.py) covers these specific monochrome outputs. Format references for its packet interpretation are [GEM IMG](https://www.seasip.info/Gem/ff_img.html) and [Microsoft Paint MSP](https://www.fileformat.info/format/mspaint/egff.htm).

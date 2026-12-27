# GFX-CAD native drawings and symbols

The [source manifest](../../info.json) has the four archive URLs and SHA-256 hashes. The five XDR sheet templates and ten SYM files came from X-SHELL, disk 3. Disk 4 includes `xmdocs/DATABASE.doc`, a binary-format specification for X-CAD 1.3 and 1.4 and X-Sketch. Its record structure largely matches the GFX-CAD templates. In these notes, **checked** means verified in that archive's bytes. **Documented** means the disk specification describes the field. Refer to the [startup check](how-to.md) for the limit on editor testing.

## XDR header and record framing

Checked on all five templates. Values are big-endian. Structure fields have the sizes below without 4-byte alignment gaps. In the tables, `u16` and `u32` are unsigned integers, `s16` is a signed integer and `f64` is IEEE 754 binary64. The 32-bit float in the symbol softfont block follows the manual's IEEE-sized C structure.

| File offset | Size | Meaning |
| --- | --- | --- |
| `0x00` | 4 | ASCII `ACDR`. |
| `0x04` | 2 | Revision, `3` in all five. |
| `0x06` | 4 | Entity count, `9` in all five. |
| `0x0a` | 4 | Byte count after the 16-byte header. |
| `0x0e` | 2 | Flags, zero in these files. Bit 0 is documented as omission of the graphics cache. |

An entity starts with a `u16` index, a 12-byte HIBLOCK and a 12-byte EHBLOCK. Offsets in the following table are relative to the index.

| Entity offset | Field |
| --- | --- |
| 0 | Index. Index 1 is drawing settings and 2 is the sheet. The template viewports are 3–7 and the two actual drawing entities are 1025–1026. |
| 2 | HIBLOCK's 4-byte saved header pointer. The value has no role in disk traversal. |
| 6 | Flags 1, `u16`. Bits 0–4 give the type, bit 6 is visibility and bits 8–15 give the layer. |
| 8 | Flags 2, `u16`. Bits 0–4 give the viewport number, whose entity index is that value plus 2. Bits 5–8 give depth. The specification also describes edit and display flags. |
| 10 | `u32` graphics pointer. Nonzero means a graphics group follows the entity data, subject to the file's cache flag. |
| 14 | `u32` first data pointer. Nonzero means at least one data block follows. |
| 18 | Four `u16` values for entity flags and three application words. |
| 26 | First EDBLOCK, where present. |

Each EDBLOCK has a 10-byte header. It starts with a `u32` continuation pointer, then one byte each for block ID and sub-ID, then a `u32` payload size. Read that many bytes immediately after the header. The size is even. Continue through successive blocks until the continuation pointer is zero. The nonzero stored pointers in these templates are memory-shaped values and differ between equivalent sections. Treat them as presence markers without seeking.

After the data blocks, each GIBLOCK has the same 10-byte packing. Its first `u32` marks another GIBLOCK, the two bytes add to the entity's layer and depth, and its final `u32` marks the first graphics block in that group. A GBBLOCK uses the 10-byte layout with a continuation pointer, type byte, flags byte and byte count. Consume all GBBLOCKs for the current group before reading the next GIBLOCK. The next entity starts immediately after the current entity's final block. In all five templates the entity count and final graphics payload take parsing to exact EOF. There is no separate trailer in those files.

The manual assigns entity types 0–16 to drawing settings, viewport, attribute, string, arc, ellipse, construction point, polygon, line, spline, crosshatch, text, text node, dimension, symbol, terminal and netline, respectively. Types 0, 1 and 3 occur in the templates. Types 3, 4, 5 and 8 occur in the separate symbol files.

## Data blocks checked in the archive

Offsets here are relative to the payload.

| ID/sub-ID | Size | Fields |
| --- | --- | --- |
| `1/0` | 98 | Viewport. Name at +0 (22 bytes), width and height at +22 and +30 (`f64`), units at +38 (`u16`), origin X/Y and display scale at +40, +48 and +56 (`f64`). Nine `s16` fields start at +64 for display X/Y offset, display width/height, four clip values and open/closed. Sheet X/Y offset doubles at +82 and +90. The name ends at the first NUL. |
| `2/1` | 18 | NUL-terminated layer name in first 16 bytes and `u16` layer number. |
| `2/2` | 48 | Name in first 16 bytes and 16 big-endian visibility words. The reader exposes the words. |
| `2/3`, `2/6` | 18 | Nine 12-bit RGB words stored as `u16`. The manual documents sub-ID 6. In D-Size the otherwise undocumented sub-ID 3 payload is byte-for-byte identical to the additional sub-ID 6 payload. |
| `2/4` | 256 | One color assignment byte per layer. The manual gives the lower seven bits as color index. All 256 entries in each template have the high bit set. Its role is unverified. |
| `3/0` | Multiple of 16 | Pairs of `f64` X/Y in local viewport coordinates. The template frames are each five points, repeating the first at the end. The manual also documents sub-IDs 2 and 3 for outer and inner polygon boundaries and 4 for a closed spline. |
| `4/1` | 2 | Hardfont thickness and style, one byte each. The inner frame of each template has values 1 and 2. These match the style word in its cached strokes. |
| `4/3` | 104 | Softfont found in the symbol files. Flags and units at +0/+1, name at +2 (16 bytes), fill flags and color at +18/+19, pattern name at +20 (12 bytes), style at +32 (`u16`), width at +34 (`f32`), spacing count at +38 (`u16`) and 16 `f32` values at +40. Meanings follow the manual. |
| `5/0` | 24 | Symbol arc radius, start and end as three `f64` values. Angles are radians per the manual, consistent with values near π and 2π in the symbols. The centre is a separate `3/0` block. |
| `6/0` | 40 | Symbol ellipse major/minor radius, inclination and start/end angles as five `f64` values. Centre is a separate `3/0` block. Angles are documented as radians. |
| `18/0` | 8 | The viewport's scale denominator (`f64`). In four templates the DETAIL viewport uses the value 4 and A-Size uses 0.25. |

Viewport unit numbers 0–6 are documented as mm, cm, m, km, inches, feet and miles. The five SHEET records use code 4 and have widths of 22, 34, 72, 84 and 96 inches, respectively. Their heights are 13.75, 21.25, 45, 52.5 and 60 inches. These are values from the saved templates. The blank 22 × 17 inch display during launch was a separate state. For other documented EDBLOCK payloads, including text, dimensions, attributes and symbol insertions, consult the disk 4 specification. Their presence and byte layout in this build remain unverified.

## Cached vectors and units

All ten GBBLOCKs in the templates are type 1, stroke lists. Read the payload as big-endian words. The first word has thickness in the high byte and line style in the low byte. The next word starts a four-word bounds field. If it equals `0xffff`, the three remaining bounds words are absent. A `u16` stroke count follows. Each stroke comprises an extent word, a segment count and one more X/Y word pair than the segment count. The display cache uses unsigned 16-bit coordinates.

The templates use a bottom-left drawing origin and a top-left display origin. For each of their sheet-frame points, the following matches the cached coordinates within half a display unit. Here `display_width` and `display_height` are in display units, and `scale` is the viewport's stored display scale.

```text
display_x = (x + origin_x) * scale
display_y = display_height - (y + origin_y) * scale
cached_x  = display_x + 16384
cached_y  = display_y + 16384
```

All templates use display width 32767 and height 20479. The documented secondary-viewport mapping adds its display X/Y offset after removing the cache bias. No cached object in a secondary viewport was available to verify that step. The document describes types 2 and 3 as filled vectors and type 4 as unscaled marks. Actual print order, layer visibility, fills and line styles were untestable in the editor. The reader's monochrome SVG draws visible cached strokes in file order, and approximates their thickness.

## SYM symbol definitions

Checked on all ten symbols. Each file starts with `ACSY`. A `u16` at +4 is zero in all examples. The `u32` at +6 is exactly file size minus 128, and the `u32` at +10 is the record count. The word at +14 is 4 in every symbol, probably the same inch unit code used by XDR. Bytes +16 to +127 remain opaque. Two plausible doubles at +48 and +56 need an independent example to identify their purpose.

At offset 128, each record has a `u16` kind (always 1), `u32` length counting bytes **after** that 6-byte prefix, then four `u16` values for entity index, the two XDR flag words and the number of data blocks. XDR-style EDBLOCKs follow, bounded by that count and record length. All 87 records end at their declared boundaries and EOF matches exactly. `lav.sym` has three records with an ellipse, a string and a line. `dbsink.sym` has 26 records and includes arcs. This framed symbol layout has no cached graphics groups in the supplied files.

## Reader

```sh
python3 notes/tools/gfx_cad.py PATH_TO_DRAWING.xdr
python3 notes/tools/gfx_cad.py PATH_TO_SYMBOL.sym --json
python3 notes/tools/gfx_cad.py PATH_TO_DRAWING.xdr --svg preview.svg
```

The reader validates file lengths and framing, flags unknown block payloads while retaining their bytes, and can render XDR type-1 display strokes. It reads the five supplied templates and ten symbol files to EOF. Template previews were checked against the analytic coordinates in the same files. An editor comparison needs a working installation. There are no new editor-generated XDR or SYM fixtures or copies of the supplied files here.

The archive illustrates survey points 1 (geometry plus display cache), 3 (explicit units), 4 (viewport scale and sheet size), 5–6 (layer color and palette values), 8 (external symbols), 16 (layer names and masks) and 30 (opaque record fields). Independent drawing depth and graphics-group offsets are also worth retaining beside layer and viewport metadata. Their visible effect needs an overlapping pair drawn in the program.

## Standalone converter outputs

The original [line and triangle fixtures](../testdata/README.md) exercise the Cadvision XPP and XSCRIPT tools supplied on X-FILES. Both tools consumed the same HPGL path and emitted text. This is a separate route from XCAD’s database or plotting overlays.

- XPP labels its output Professional Page structured drawing. In these two files, the first line starts with `81086` followed by minimum X/Y and width/height. After an initial `-1` line, a record starting `1 36` holds minimum X/Y and maximum X/Y, followed by the observed pen value 1 and four zeroes. Each `1 x y` line gives a path vertex in the HPGL coordinates. Lines containing `0` and `-1` end the record and file in these fixtures. The triangle repeats the first vertex to close the path. The wrapper’s `.adg` suffix alone does not establish Aegis Draw compatibility.
- XSCRIPT writes a sequence of parenthesized, comma-separated `(x,y,z)` tuples joined by hyphens. The two outputs have Z=0 for the whole path. An extra `(0,0,0)` is written on its own line and is outside the hyphen-separated path. The line file has two path vertices and the triangle has four, including closure.

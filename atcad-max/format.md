# ATcad Max drawings and symbols

ATcad Max 3.35 writes comma-delimited ASCII with LF line ends and decimal points. The
filenames can be extensionless. Use the first line to identify the role. It is
`atc` for a drawing or template and `ats` for an insertion symbol. There is no embedded
release number, drawing filename, account, font string or unit token in the fixture data.

The layout below follows the files written by the running editor and the save/load
routines in `Basic/ATcadMAX.BAS`. The bundled drawings, templates and symbols provide
larger independent examples for checking the reader. Converter behavior comes from the
matching `Basic/*-NG.bas` and `Basic/Plott-v33.bas` sources and the trial exports.

## Drawing layout

1. The literal `atc` followed by LF.
2. Ten values in this order.

   | Position | Value |
   | --- | --- |
   | 1 | Grid enabled flag, 0 or 1 |
   | 2 | Grid spacing |
   | 3–4 | Maximum X and Y grid bounds |
   | 5–6 | Minimum X and Y grid bounds |
   | 7 | View scale, screen pixels per model unit |
   | 8–9 | Integer X and Y view offsets in screen pixels |
   | 10 | Number of element rows before the terminator |

3. One six-field row per element, in drawing order.
4. A type-0 terminator. Editor saves end with `0,0,0,0,0,0`. The BASIC loader reads
   records from index 0 through the header count inclusive, so the sentinel is one
   extra row. A blank drawing has count 0 and still has a terminator. TXT_in uses
   layer 10 in its otherwise zero terminator.

All positions use the editor's downward-positive Y axis. Its drawing units behave as
millimetres. The on-screen view is `pixel_x = x * scale + offset_x` and
`pixel_y = y * scale + offset_y`, before the window offset. The saved grid extents can
differ from the actual geometry extents. Visible layer list, active layer, incremental
origin and the other zoom bookmarks are editor state.

## Element records

Each line has `type,x,y,a,b,layer`. Layers 0–9 imply both the line style and the colour.
Use the layer number as written. The reader deliberately leaves coordinates in native
orientation.

| Type | Interpretation |
| --- | --- |
| 0 | Unused/deleted slot or end record. The main editor drops deleted records when saving. Converter output can contain unused slots. |
| 1 | Line from `x,y` to `a,b`. |
| 2 | Axis-aligned rectangle, with opposite corners `x,y` and `a,b`. Preserve their input order or normalize only for display. |
| 3 | Circle centred at `x,y` with radius `a`. Field `b` is unused by the native circle renderer. It can be nonzero. |

The standalone circle fixture writes `3,170,130,30,125,4`. The radius is 30 and the
unused field is 125. The same circle drawn into a fresh slot in the plate writes a 0
in that field. The earlier line in the reused record had a second-end Y of 125.
Treat either circle identically and retain the raw field for round-trip work.

Polyline chains, lettering, dimension lines and numerals, and inserted symbols save
as primitives. The geometry gives no reliable recovery of the original input string or
group boundaries. Coordinates and radius may use leading decimal points and
scientific notation such as `7.500077E-02`.

## Symbol layout

After the literal `ats`, read six-field rows until EOF. A symbol has no view header,
record count or drawing terminator. The editor saves coordinates relative to the chosen
origin. On insertion, it adds the chosen point to positions. For a circle it translates
only the centre, preserving its radius and unused field. For lines and rectangles it
translates both pairs. Symbol selection uses the visible layers and the supplied bounds.

## Exchange and sidecars

- **DXF:** The exporter emits ASCII group code/value pairs with `TABLES` and
  `ENTITIES`. The rectangle becomes four LINEs and the circle stays a CIRCLE.
  Y is negated. Layer and colour values are derived from the original layer.
- **HPGL:** Plotter uses a temporary DXF internally, then writes HPGL moves at 40
  plotter units per millimetre. A circle becomes segmented linework. The file can
  include initialization and ending text outside the coordinate operations, including
  an ESC character. Keep the exported bytes as written.
- **IFF printing:** Garrick Meeker’s IFF_Printer writes an ILBM bitmap via printer.device.
  The real 240 dpi colour test page has `FORM ILBM` and `BMHD`, `CMAP` and `BODY`
  chunks. Its bitmap is 1920 × 2400 with three bitplanes and ByteRun1 compression.
- **Workbench icons:** The optional companion `.info` file is copied from
  `aconfig/icon-de.info` when `"icons"` is selected. It is separate from both native
  geometry formats.

## Reader

Run from the delivered directory with Python 3.10 or later.

```sh
python3 notes/read_atcad.py testdata/plate-hole.atc
python3 notes/read_atcad.py testdata/plate-hole.ats
```

The standard-library reader returns view parameters and element geometry as JSON. It
validates the file signature, drawing record count and terminator. It keeps the
unused circle value and unfamiliar numeric record types. It reads drawing and symbol
data directly without inspecting file extensions or sidecars.

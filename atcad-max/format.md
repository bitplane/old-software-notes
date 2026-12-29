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

## Additions from the one-thing drawings (`../testdata/fine/`, 29 December 2026)

The files are text; positions are given as line and comma field, counted from 1.

### Header (line 2)

- Field 1 is the grid-shown flag (`empty` 0, `gridon` 1). Field 2 is the spacing (`grid2_5`).
- Fields 3-6 are xmax, ymax, xmin, ymin of the grid. 935,495,0,0 at start-up (from `config.ini`),
  615,315,0,0 after **Normal**, the window's corners after Window Zoom (`viewzoom`: 280,180,80,80).
- Fields 7-9: zoom and screen offsets. A pan by (50,20) model units at zoom 2 adds (100,40) to 8-9.
- DXF_in and HPGL_In write `1,1,0,0,0,0,1,0,0,N`.

### Records

- **Type 0 occurs inside symbols.** The symbol writer tests only that both stored points lie in the
  box (BASIC label `Syl`), not the type, so unused slots with left-over values go into the `.ats`
  (`sym1.ats` line 4). Skip type 0. Drawings saved by the editor drop them.
- Circle field 5 is left over from whatever used the slot before (60, 160, 91.6 here). Move, copy,
  rotate and scale leave it alone.
- Records stay in drawing order; copies and exploded parts are appended.
- Rectangle corners are not normalised: after a mirror the first Y can be the larger.
- Rotate and Explode use pi = 3.1415, so right angles come out slightly off
  (`rot90`: 80.00047,100.0005 for 80,100; `explcirc` ends at y=129.9907, not 130).
- An exploded circle begins with a zero-length line, and the circle itself stays.
- Scale `x;y` moves a circle's centre by both factors but multiplies the radius by X only.
- Numbers are BASIC single precision: no leading zero (`.001`), `E-04` notation below .001.
  Typed coordinates are clamped to +/-3000.
- Text and dimensions are only type-1 lines. Arrow type 1 is one stroke per end, 2 two, 3 three.

### Layers in the exchange files (`layers.atc` and its exports)

| Layer | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DXF entity colour (62) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| DXF `LAYER` table colour | 1 | 7 | 6 | 2 | 3 | 4 | 4 | 4 | 4 | 4 |
| HPGL pen (`SP`) | 1 | 2 | 4 | 3 | 3 | 5 | 6 | 1 | 1 | 1 |
| Layer after DXF_in | 0 | 1 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 9 |
| Layer after HPGL_In | 1 | 2 | 4 | 3 | 3 | 5 | 6 | 1 | 1 | 1 |

DXF layer names are `Ebene0`..`Ebene9`. Line types: layer 1 `STRICH-ZWEIPUNKTLINIE`, 5 `GESTRICHELT`,
9 `STRICHPUNKTLINIE`, others `AUSGEZOGEN`. DXF_in evidently goes by the line type, not the layer name:
only the three patterned layers come back. HPGL_In takes the pen number as the layer.

### Noticed while drawing (not format)

- **Change layer** showed no box when the second point had been typed; with both corners clicked it did.
  By the source the box takes Return (still the last key) as OK, keeping the preselected active layer.
- Entering a grid spacing also turns grid and grid snap on.
- Not drawn: hidden layers (they are left out of edits and symbols), delete by type or layer,
  templates from `Vorlagen`, a new IFF print (two exist already).

# PatternMaker 7.5 PAT drawings and MTB tables

PatternMaker 7.5.2.3 Basic generates full-size editable garment geometry from text macros and saves it as a PAT. The seven new drawings were generated and saved by the program. The two pocket files isolate the interactive Offset operation. The cuff files isolate native notches, a grading rule and marker data. The placket adds a reusable symbol and a dimension. See [the drawings and reopen pictures](../testdata/README.md).

## The text drawing

A build 7.5.2.3 save begins with a blank line and `// Created by Version 7.5.2.3`. The file uses CRLF. It consists of declarations, optionally some named helpers, and a `main()` function. Earlier bundled examples have the same general structure with no version comment, simpler colour arguments and older helper names. All text payloads in the new fixtures are ASCII. The reader uses Windows-1252 as its legacy text assumption. Encoding outside those strings has not been proved against a non-Western installation.

`main()` calls helpers and creates geometry through statements. Creation order is drawing order in the tested files. Object and point variables are handles within the program in the file. For example, `addpoint` normally appends to the latest object and returns a handle that can be named or given a notch. Recover the order from calls in `main()`, including indirect calls, rather than the position of a helper's definition. Do not infer persistent IDs from `LoadObject3`, `GroupObject3`, `LoadGroup2` or an index into `group_obj`. Three Save As copies made after a fresh launch kept each point, outline state and group's membership while the program reordered group references or renumbered helpers.

| Statement or object | Meaning in the checked files |
| --- | --- |
| `newobject("POLY", colour, fill, line_style, layer[, width])` | Flat ordered path. The layer is zero-based. Compare the width 2 outlines and width 1 grainlines in the cuffs. Older files can omit width. |
| `addpoint(x,y,"LINE")` / `"OPEN"` | Decimal inch X and Y, Y up. A polygon with a final LINE closes to its first point. An OPEN final point leaves the final side unclosed. No duplicated endpoint is needed. |
| `XARC_START`, `XARC_CORNER` | The following endpoint completes the curve. The off-curve corner specifies both tangent directions and belongs to the segment's definition. The start, corner and end of the cuff A test are (6,3), (6,4) and (5,4). Treat the three native point kinds together rather than rendering a line through the corner. The full Xarc evaluation formula remains unverified. |
| `newobject("TEXT", label, angle, width, height, font, colour, fill, line_style, layer)` | A label with one placement point. Angles in the bundled examples are radians. Font names include `LITTLE.CHR` and `PatternMaker`. |
| `newobject("DIM", colour, kind, line_style, layer)` | The two measured points and the annotation point follow. `marks.pat` serializes kind `A` and shows 17.78 cm across two points 7 file units apart. The writer kept inches when the UI displayed centimetres. |
| `symbol(selection, name, anchor_x, anchor_y)` | Save selected geometry as a named definition. The following `erase(selection)` removes the construction objects from the visible drawing while the definition retains them. |
| `newobject("SYMBOL", name, angle, scale_x, scale_y, colour, fill, line_style, layer)` | One placement point. Placket has two placements of the same definition at factors 1 and 1.5. The older tutorial uses negative Y scale for a mirrored symbol. |
| `newselection("OBJECT")`, `select`, `group`, `deselect`, `name_group` | Group a set of independent objects and name the group through one member. The cuff cut contour, grainline and text remain separately editable objects with group membership. |
| `set_layer(index,"ON",name,colour)` | Layer state is near the end. This build wrote 24 entries. The modern colour branch uses packed Win32 RGB integers with red in the low byte, alongside special values. For objects in these files `16777216` and `-1` both have `USELAYERCOLOR` in the alternate branch. Keep the raw values until their distinct circumstances are understood. |
| `if (is_function("version") == 1)` | Serializer emits modern numeric colours in the first branch and compatibility colour names in the second. Both branches describe the same objects. Select one branch. The presence of a fallback does not establish that every old release loads a 7.5.2.3 file. |
| `origin`, `scale`, `grid`, `printer_origin`, `marker_origin` | Document/view settings. In the controlled macros, scale 50 yielded 50 screen pixels per inch at the tested display size. The coordinates remain inches regardless of this view zoom. |

Text, symbol and dimension placement points in 7.5.2.3 output may have `LINE` even when the supplied macro used `NO_TYPE`. Interpret the containing object type. The older examples use `NO_TYPE` as well. See the descriptions of point kinds, object creation and persisted functions in [PatternMaker Macro Language](https://patternmaker.gitlab.io/pdfs/MacroLanguage.pdf).

## Garment data

The comparison files below were reopened. The grade, marker and notch variants were also saved again in a fresh process with display units changed to centimetres. Groups were still associated with their corresponding objects, and the controlled garment calls and values survived.

| Feature | On disk |
| --- | --- |
| Fixed seam allowance | Basic's Offset added a plain second polygon. The half-inch allowance, the source pointer and the side are implicit in the resulting coordinate difference. The offset result can be edited independently. Manual: the full Seam Allowance command creates a separate object too. Storage of a varying allowance has not been checked from that command. |
| Notch | `notch_type(point,"NOTCH",1)` references the vertex. Both cuff notches remained attached to the named vertices. In the fixture that value draws a short tick on the interior of each piece. The manual also lists double notch, single and double tab, and buttonhole. The matching placement and common point name in this example are sufficient for a sewer to align the pieces, but the writer emitted no pair reference between the two particular notches. |
| Grain direction | The controlled case stores it as linework inside the named group. The supplied library uses `GRAINLINE` as a named insertion with linework and text. Both use general drawing objects. A grain constraint for automated packing would need separate evidence. |
| Grading | `addarrow(point,object,dx,dy,name)` stores a named per-point grade in inches. `arrow_break(point,layer,dx,dy)` stores a breakpoint. Cuff A has nominal (0.25, 0.125) and layer 3 breakpoint (0.375, 0.25) on the start of its rounded corner. Basic opens and writes the rule, while the grading editions use it to generate the size geometry. |
| Marker | `marker_piece(object,count)` designates a cut outline and stores its bundle count. The definition survives with counts 2 and 1 and is separate from the group used for moving outlines with their annotation. Document `marker_origin`, `marker_width`, `marker_fabric`, `marker_style` and `marker_notes` survive. This file describes a 20-inch fabric width, origin (−1, −1) and the two piece quantities. Basic can preserve the data without running marker packing. |

### Findings for the shared drawing model

- **A contour vertex carries a fabrication mark with a type and side.** It follows the vertex and its local contour. Existing survey points 71 and 81 cover related display marks and semantic drafting marks. This case adds typed, side-dependent cut or alignment marks to a contour vertex. A fallback can render the tick while preserving the point mark in metadata. A link between two matching notches remains unsupported by the evidence.
- **A single piece carries per-vertex rules for a discrete size series.** Keep the nominal X/Y grade, breakpoint table keyed to the grade's size layer and rule label on the vertex. The survey's alternatives (80) can hold separately drawn sizes, but they lose how the shapes are derived from the base. This is distinct from scaling a block or choosing one of several stored states.
- **Cutting plans carry a manufacturing role and a count on a particular outline.** The count can be used with existing quantity support (86). The association with a specific cut contour within a named group, plus the fabric boundary and job settings, matters for laying out the pieces. Plaid direction and repeat constraints are documented for Marker Studio and await a native file test.
- **PAT is another instance of the reload program described by survey point 88.** Preserve or interpret the static drawing-building calls as appropriate. The pocket offsets fit ordinary geometry and group membership. The evidence for the grainline fits open geometry or symbol placement. No new type is needed for those cases.

## Personal measurement tables

The checked MTB is tab-separated text with CRLF rows. The header contains the master code, display label and unit flag. Each following row is a measurement label, decimal value, macro variable and base name of its help picture. `fixture-measurements.mtb` has master code `default_women`, label `Fixture measurements`, flag `0` and 18 rows in inches. For example, the 40-inch outside-seam row names the macro variable `length` and picture `w_meas_outside`. Basic Pants loaded that table in a separate centimetre session and displayed 101.6 cm. The installed MMT supplies those labels, variables, picture names and defaults. The reader retains the unit flag verbatim. The other code values remain unverified.

A same-stem TXT may appear with both PAT and MTB. The new examples use only automatic creation date and the base macro or master template. Geometry and measurement values are complete in their primary files. Some saves may also create a BAK copy of the old file according to the manual. The companion MACs here are original drawing instructions for reproducing the fixtures.

## Hotkey files

The KEY generated by Configure Defaults > Advanced > Hot Keys is CRLF text. Each nonblank line contains one menu label, a tab and its key combination. Menu mnemonics appear literally, such as `Ca&lculator` in the checked `Ca&lculator<TAB>Ctrl+K` row. Save and Load preserve the mapping. The optional notes sidecar in this case had the generic save prompt text only.

## Reader

From this directory, use Python 3 with no third-party modules.

```sh
python3 read_pat.py ../testdata/cuffs-notches.pat
python3 read_pat.py ../testdata/marks.pat
python3 read_pat.py ../testdata/fixture-measurements.mtb
```

For integration, import `read_pat(path)` or `read_mtb(path)`. The PAT JSON exposes layers, ordered objects and typed points, group member IDs, symbol definitions, and drawing settings. Symbol construction objects remain in the object list with `erased: true`, and their definitions refer to those IDs. Exclude erased objects from the root display list. The reader keeps native Xarc data and symbol placements for downstream rendering. It reads a limited declarative subset with explicit supported operations. Arbitrary macro code, other PAT dialects, unsupported commands and drawing evaluation are outside that subset.

The reader was checked against all new PATs, both installed example patterns, the installed symbol library, and a scratch Basic Pants save generated from the synthetic MTB. DXF, GRD, the actual Marker Studio print/report formats and paid authoring commands require access to the corresponding edition to verify. The Basic Save As and Open dialogs offered only PAT for drawings.

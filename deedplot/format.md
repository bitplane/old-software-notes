# DeedPlot 0.53 drawing format

The writer is David Perry Beiter's DOS `DEEDPLT0.EXE`, build `DPN021+0`, compiled 4 April 1995. `WRITE_EM` in the distribution describes the record layout. The bytes were checked in the eight supplied DeedPlot drawings, including the older 1993 headers, and in the new drawings in [testdata](testdata/README.md) and [testdata/fine](testdata/fine/README.md). `READ_EM` also claims CAVEMAP1 compatibility. No independent file from that program was examined.

## Record layout

The native extension is `.PLT`. The file consists of DOS text lines (CRLF). Shipped files end with a DOS Ctrl+Z byte, `1a` hex. Newly saved files ended with CRLF and no Ctrl+Z. The maker describes ASCII, but 0.53 writes a literal `eb` hex in the original-input line. CP437 decodes it as `δ`. Decode the full text in CP437 and retain spaces and empty lines in unstructured fields. There is no count, length prefix, or binary trailer in the observed files.

Each group begins with four lines:

| Line | Meaning |
| --- | --- |
| 1 | Four comma-separated fields, beginning with a quoted signature and a quoted description. The older signature is `Data for DEEDPLT0.`. New files have `Data for DEEDPLT0. ver DPN021+0`. The two numeric fields were both 0. |
| 2 | Free text with opening date and time. New output includes `for Sue Dough Nim.` when using the program's built-in default name. |
| 3 | Four numeric fields, all zero in the checked headers. |
| 4 | A text description of the station fields, starting `DataStructure:`. |

Each station then takes four lines:

| Line within record | Layout | Meaning |
| --- | --- | --- |
| 1 | `"TO","FROM", azimuth, distance` | Destination station, source station, clockwise azimuth in decimal degrees from north, distance in US survey feet. |
| 2 | One full text line | Original input and conversion context, or the initial station's description. |
| 3 | `north_inc, east_inc, north_sum, east_sum` | Raw increments and saved coordinates, all in US survey feet. |
| 4 | One full text line | Remark. It may be empty or contain commas. |

Read line groups in multiples of four. Numeric fields are ordinary signed decimal text with optional `E` exponent, often in single-precision BASIC formatting. Leading and trailing spaces around numeric values are common. Keep station names as strings to preserve identifiers such as `00`. A new traversal normally starts with a station referencing its own name with zero call and coordinates. Subsequent stations reference named predecessors. A predecessor can be earlier than the record immediately before the call. A second full header can appear after appending another drawing with **R**. The program wrote `MERGED.PLT` as the byte-for-byte concatenation of `RECT.PLT` and `BRANCH.PLT`. It opened that file with **R**, then **M** treated the second header description as a station name and aborted with `Sta A program to plat a deed. missing, plot aborted`. Keep header boundaries, call order and named references. The reader interprets each header as a new group so a preview can show both sets of linework.

The raw input text is deliberately preserved verbatim. New observations include ` c90A t120F δ 0`, ` cN 30/15/30 EA t100/6F δ 0`, and ` c90A t1/25G δ 0`, where `c` precedes the course, `t` the distance, and the field suffixes match the selected input conventions. A title directly follows the declination number in the start record. Direction input in gradians, mils and radians is stored unconverted and plotted as degrees, and reading stops after 99 stations; see [notes/format.md](notes/format.md). Original files also have repeated course and distance fragments and omit some suffixes. The display values can be read from lines 1 and 3 without interpreting this text.

## Geometry and closure

Use east as X and north as Y, with positive north upwards. To reproduce the saved plot, draw a segment from the saved cumulative coordinates of the named `FROM` station to those of the `TO` station. Skip the origin's self-reference. A zero-length call can still hold a station name and remark even if it adds no visible line. Keep the station record.

For a fresh unadjusted call at azimuth θ, north increment is approximately distance × cos θ and east increment is approximately distance × sin θ. For cumulative positions use the actual predecessor, including at branches. Small nonzero residuals at cardinal bearings occur in the original calculations and should survive round-trip storage.

**C** can change the cumulative coordinates while leaving the raw call and its increment fields intact. `GAP70.PLT` and `ADJUST.PLT` show the difference. The first record after the origin keeps azimuth 90°, distance 120 ft and north increment `1.460156E-06` in both files. Its saved northing changes from `1.460156E-06` to `-4.999995`. The endpoint changes from about 10 ft north of the origin to the origin. Reopening `ADJUST.PLT`, using **D** with **Recalculate? Y**, and writing again regenerated `GAP70.PLT` byte for byte. The program writes no explicit closure status, adjustment metadata, or area in those files. The separate source and saved state must both survive a read. A coordinate mismatch alone does not identify the intended closure method.

**W** is the drawing writer. `PARAMTRS.PLT` shares the default extension but is a separate application profile, with an eight-line layout and no drawing header. The default profile contains direction input/output selectors, declination, distance input/output selectors, extension, screen aspect with a message, colour, printer/port/aspect and a trailing control string. The `D` and `L` printer streams are human-readable reports. The tested `M` printer stream starts with `ESC @`, then `ESC A 08` and repeated `ESC K` raster bands for the generic 9-pin driver. The raster includes the on-screen registration notice in this build. Neither printer stream supplies station records that can be loaded with **R**.

## Reader

[read_deedplot.py](read_deedplot.py) runs with Python 3.10 or later and the standard library. It reads the record groups into JSON, preserving both header and station fields. It also provides name-resolved segments. Pass `--svg` to preview the saved linework.

```sh
python3 read_deedplot.py testdata/BRANCH.PLT --svg branch.svg
```

The reader uses the stored coordinates, including adjusted totals, as its geometry. It reports unresolved predecessors and omits those segments from the preview. It retains duplicate or unused records. It does not attempt to reproduce BASIC's single-precision trigonometry or the program's closure algorithm.

## Candidate addition to the shared drawing model

**94. A survey traverse can retain the measured calls and independently adjusted station positions.** DeedPlot's `GAP70` and `ADJUST` retain the same original bearing, distance, and raw increments for every call. The adjusted drawing closes at the origin and moves intermediate stations, with no explicit closure flag. Preserve the named station graph (66), the direction and length measurements, their north reference and original unit notation where supplied, the field remark text (24), and the saved endpoint coordinates. Preserve the input order as it carries measurement and reporting order. Point 43 covers keeping an operation's inputs and finished picture, and 92 covers ordered moves with per-move text. Neither describes that the original increments and fitted positions are simultaneously useful survey values. A bearing and distance alone cannot reconstruct the adjusted drawing, and a DXF/SVG of the adjusted positions cannot recover the original calls. Export the saved strokes and, if possible, carry the call table beside them. Report when the survey observations are lost.

The plot is local east/north in survey feet. No absolute datum, geographic position, or reference grid was found in a drawing header. Point 57 covers georeferencing when available.

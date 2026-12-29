# Professional Power CADD 6.5.0 file formats

These layouts were checked against the 19 October 1992 DOS build, using [original test drawings with reopen pictures](../testdata/README.md) and the eight drawing and symbol samples supplied with the program. Other releases were not tested. Offsets below are hexadecimal. Words are unsigned and little-endian. Stored coordinates and the other floating-point fields examined are little-endian IEEE binary32. The drawing axes are positive right and up.

## Drawings and standard parts

ProCadd uses `.DWG` by convention for its own drawings. The fixture files begin with byte `02` and use the following binary layout. ProCadd accepts explicit DOS filenames and extensions. The `BOX.PRT` fixture is a standard part named with an explicit `.PRT` suffix. Its entity bytes match the same rectangle as a drawing. See the [part and metric comparisons](library-format.md).

| File offset | Contents |
| --- | --- |
| `00` | Header byte `02` in all tested native files. |
| `01` | Drawing or part ID, 15 bytes. |
| `10` | Description, 60 bytes. |
| `4c` | Revision, two bytes. The three strings are padded with spaces in the controlled fixtures. |
| `5d` | Format flag byte. `06` and `02` were verified for inch and centimetre drawings respectively. Other values occur in vendor drawings. The tested part has `00`. |
| `9e` | First entity. An empty drawing has its end marker here. |
| After last entity | Four bytes `ff ff ff ff`. |

The inch rectangle `CSEC0` and metric `METBOX` were saved from the same entered positions. Their header differs only at `5d`, with bit 2 changing, and their geometry differs only by the conversion factor of approximately 2.54. `METBOX` stores bounds of approximately (−5.08, −2.54, 5.08, 2.54). This pair establishes the units for the two exact drawing flag values, with standard parts and other flag combinations left open. See the [controlled metric save](library-format.md).

### Entities

Each record begins with a word at `+00` giving its complete size. The two bytes at `+02` are zero in the checked drawings. The word at `+04` is 1 for an entity with at least one port in the controlled files and 0 for the corresponding plain entity. Four floats at `+06` give minimum X, minimum Y, maximum X and maximum Y. They can enclose more space than the visible element. The elements begin at `+16` (22 decimal) and fill the remaining record bytes. There is no separate element count in the checked layout.

An entity can group elements. A rectangle is one entity of four line elements. `COMBINE` can flatten separate visible geometry and ports into one entity. `SEPARATE` can emit each of those elements as its own entity, retaining the element geometry. Preserve the record boundaries and order. See the [geometry comparisons](geometry-format.md) and [port and entity comparisons](edit-format.md).

### Elements

The 12-byte prefix is shared by the element types below and by elements inside symbol definitions. Type is at `+00`. `+01` is the layer, `+02` the colour index, `+03` the line structure index and `+04` the width. The tested UI layer and width values are stored directly. Its colour and structure numbers start at 1 and their bytes start at 0. The five bytes at `+05` remain unexplained. At `+0a` a word gives the complete element size including the prefix. Attribute tests independently changed the layer on a port and all four bytes on a line. See the [attribute byte comparisons](edit-format.md).

| Type | Size in bytes | Fields after the prefix |
| --- | --- | --- |
| `01` line | 28 | Start XY and end XY, four floats. `GLINEA` and `GLINEB` isolate the change in the end Y and its copy in the entity bounds. |
| `02` circular | 40 | Start XY, end XY, centre XY and radius. Coincident start and end in `GCIRCLE` draw a full circle. `GARC90` gives a quarter circle from (1,0) to (0,1). Other sweep cases were not determined. |
| `03` text | 34 plus text byte count | Four style bytes at `+0c`. Insertion XY, text height and apparent rotation at `+10`. A word at `+20` counts string bytes beginning at `+22`. `CTEXTA` and `CTEXTE` differ in their last letter only. The samples match the same counts. The individual style bytes and nonzero rotation remain open. |
| `04` port | 20 | Point XY. A single port can have its own entity or be grouped in an entity with visible elements. |
| `05` elliptical | 52 | Start XY, end XY, centre XY, two radii and an orientation pair. The last pair is (0,1) in the unrotated horizontal ellipse tested, consistent with sine and cosine. The rotated convention remains open. |
| `06` spline | 22 plus eight bytes per point | Point count word, two end-angle floats, then that many XY pairs. The fixture has four points and both angles are close to π/4, consistent with 45° end directions stored as radians. The exact interpolation and other endpoints were not determined. |

The `CDIM` entity stores one type `03` label and ten finished lines. The tested dimension entity has no additional measurement element. The hatch entities in `CSEC1` and `CSEC2` also store finished linework. Each visible hatch stroke is stored three times consecutively, coincident and byte-identical. Keep the duplicate records. `CSEC1` reopened with the partial hatch generated before the boundary warning. See the [annotation comparisons](annotation-format.md).

## Symbol sets

`.SYM` has the same ID, description and revision offsets. At `70` is a table of 384 four-byte offsets, ending immediately before `670`. Unused entries are `ffffffff`. In the supplied electrical set, one table entry points to a record whose stored page does not equal the entry number. Use each record's own page and slot as labels. The table entries observed point into the symbol record area. The words at `60`, `62` and `64` are `0180`, `0612`, `0180` in all tested sets. Their roles remain open.

Records are stored consecutively beginning at `670` and end at EOF. In `BAR.SYM` the sole record is 76 bytes with one ordinary line from (−2,0) to (2,0). The end marker used for drawings is absent. Each symbol record has these observed fields.

| Record offset | Contents |
| --- | --- |
| `+00` | Complete record size, word. |
| `+02` | Two zero bytes in all checked records. |
| `+04`, `+06` | Page and slot, one word each. |
| `+08` | Four-byte next offset. The sole record in `BAR.SYM` uses `ffffffff`. |
| `+0c` | Picture flag word. Value 1 in the picture-enabled fixture and vendor sets. |
| `+0e` | 16-byte padded symbol name. Two bytes at `+1e` remain unexplained. |
| `+20` | Four bounds floats in the same order as the drawing entity bounds. |
| `+30` | Ordinary elements, filling the rest of the record. |

The definition's geometry is enough to show the tested thumbnail. The reader walks the records in file order and returns the page table and next offsets without following them. This keeps framing and stored indices available for further study. See the [symbol-set comparison](library-format.md) and [reopened and inserted BAR](../testdata/bar-reopened.png).

## Plot files

The supplied `PR` device writes HP‑GL to disk. The `HI` device sends DMPL to COM2, which was captured to a file from DOSBox-X. Both fixture streams describe a four-by-two-inch rectangle. `BOXHP.PLT` spans 4,064 by 2,032 units with 1,016 units per inch. `BOXDM.PLT` spans 4,000 by 2,000 units with 1,000 per inch. The outputs use pen-up and pen-down coordinate moves rather than native entity records. The paired `PR` capture from a line with and without a port was byte-identical. See the [plot and port comparisons](library-format.md) and the [exported files with reconstructed pictures](../testdata/README.md).

## Shared drawing model addition

**A port is an exclusive drafting snap point that can belong to an entity and be omitted from output.** It can lie off the visible element of its owner. When `PORTS ON` is active a pick on the host can snap directly to the port, while `PORTS OFF` allows an ordinary pick on the same geometry. The two controlled drawings hold the new line as coordinates with no stored connection to the owner. Preserve the point's layer and membership in the owning entity, including independent ports, and preserve its editor-only display role separately from stroke output. Survey point 9 covers grouping, point 66 covers construction points and points 50, 68 and 83 cover links or joints. In these files the port's role can affect editing even when no linked geometry exists. See the [port controls and byte comparisons](edit-format.md) and [plot test](library-format.md).

## Read the files

The [Python 3 reader](tools/read_propower.py) uses the standard library. From the workshop root, run it against a fixture such as `METBOX.DWG`.

```sh
python3 programs/power-cadd/new/notes/tools/read_propower.py \
  programs/power-cadd/new/testdata/METBOX.DWG
```

`--kind drawing`, `--kind part` or `--kind symbols` selects the layout for a custom extension. The resulting JSON includes identity, raw header bytes, units where established, offsets, bounds, attributes and ordered elements. Text uses CP437 for display and retains its original bytes. Unclassified element payloads remain as hex. The implementation checks declared record bounds and the drawing end marker. It does not render the drawing or interpret the plot streams. Element variants without a verified payload layout are preserved without interpretation. The eight supplied files and all 27 native authored fixtures were decoded to the end, including six drawing samples and two multi-page supplied sets of 83 and 40 symbols. Structural checks included damaged record lengths and truncated files.

## Added 29 December (finishing session)

TSTYLE.DWG (underline, right justified) has text style bytes `00 00 03 02`; the dimension label in DIMDEF.DWG has `00 00 00 01`. Which byte means what is not settled from these alone.

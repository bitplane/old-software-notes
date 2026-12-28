# Valentina 0.3.3 file formats

The 2015 release writes editable garment geometry to `.val` and editable individual measurements to `.vit`. It loads standard sizing tables from `.vst`. Its Layout window writes six derived formats. The evidence here comes from files made and reopened in 0.3.3, the linked schemas, and the release's parser and writer. [Pattern schema and older schemas](https://github.com/dismine/valentina/tree/v0.3.3/src/libs/ifc/schema) · [Pattern parser](https://github.com/dismine/valentina/blob/v0.3.3/src/app/xml/vpattern.cpp)

## Native pattern XML

The files are UTF-8 XML. The root is `pattern` and its `version` child is `0.1.3` in files saved by this build. Preserve order inside the document and ignore the order of attributes. `author`, `description` and `notes` are optional metadata. `gradation` can store allowed size and height checkboxes. The sizing choice immediately on opening comes from the table defaults. The working detail position is stored with each detail, and the packed page placement is calculated in Layout.

| Element | Contents |
| --- | --- |
| `measurements` | Attributes `type` (individual or standard), `unit` (cm, mm or inch) and `path` to the companion XML. The observed writer used absolute paths for tables chosen with the file picker. The test copies carry only the basenames. Valentina 0.3.3 resolves a bare relative link against the current working directory, which the Linux build switches to its logging directory at startup. If needed, use its missing-measurements prompt to locate the table. |
| `increments/increment` | Pattern-local variable with an object ID, name, description, base, size step `ksize` and height step `kgrowth`. |
| `draw` | One named drafting piece, containing `calculation`, `modeling` and `details` in that order. A draft can have empty modeling and details sections. |
| `calculation` | Ordered point, line, arc and spline records. Evaluate each tool against the existing objects and variables when it is reached. |
| `modeling` | Referenced copies of drafting objects with their own IDs. `idObject` points back to the source geometry. Some records can carry `idTool` referring to a modeling operation. Union is a `tools` record carrying two `det` definitions with ordered nodes and joining edge indices. |
| `details/detail` | Name, independent ID, display translation `mx/my`, seam width `width`, whether the allowance is enabled (`supplement`), whether the allowance follows the closing edge (`closed`), and ordered nodes. |

The converter ships XSDs for 0.1.0, 0.1.1, 0.1.2 and 0.1.3. On opening an older supported file it validates against the incoming schema, saves the converted version in place and validates along the way. A simple test draft adapted to each older schema opened and converted to 0.1.3. Make a copy first. The individual and standard measurements schemas are separate files. Later versions use different XML layouts under some of the same extensions.

### Construction records

Coordinates and offsets use pattern units with X right and Y down. Zero degrees points right, and positive angles turn counterclockwise. A point at distance L and angle a from (x, y) lands at `(x+L*cos(a), y-L*sin(a))` when a is converted from degrees. `mx/my` attached to a calculation point move the label. They do not change this coordinate. The pattern file uses IDs for object dependencies and generated names for formula dependencies. It can contain sparse IDs after deletion. Do not deduce anything from attribute order or from a gap in the numbering.

| Tag and type | Key fields |
| --- | --- |
| `point single` | Absolute `x/y` and point `name`. This is the base point of a draft. |
| `point endLine` | `basePoint` ID and `length/angle` expressions. This tool also registers its length and angle variables. |
| `point alongLine, normal, bisector, shoulder` | A length expression and IDs for the input points. The exact input role depends on the tool. Options can include an additional angle, a connecting line style and colour. |
| `point height, triangle, pointOfIntersection, lineIntersect, lineIntersectAxis, curveIntersectAxis, pointOfContact` | The appropriate line endpoint, base point, axis, arc centre, or curve IDs, and angle or radius when used by the tool. `curveIntersectAxis` is shared with the arc-axis tool. |
| Cut points | `cutArc`, `cutSpline` and `cutSplinePath` use the source curve ID and a distance along it. The tool produces a point and derived curve segments. Check the particular tool when resolving references to these segments. |
| `line` | `firstPoint/secondPoint` IDs with `typeLine` and `lineColor`. The writer uses `hair` for the solid construction style. |
| `arc simple` | `center` point ID, and `radius`, `angle1`, `angle2` expressions. For ordinary angles the sweep is counterclockwise modulo 360°. The pair 0° and 360° is a full circle in either order. |
| `spline simple` | `point1` and `point4` are the ends of a cubic Bézier. The control directions at the ends are `angle1/angle2`. The length of each handle is `distance(ends) / 1.414213 × (4/3) × tan(π/8) × kCurve × kAsmN`. Both directions are measured outward from their respective endpoints toward their control points. |
| `spline path` | An ordered list of `pathPoint` records, with `pSpline` for the anchor and `angle/kAsm1/kAsm2` for its controls. It carries the shared `kCurve` coefficient. |

QMuParser evaluates stored formulas. The files in this set use `waist_girth`, `Line_A_A1`, division and ordinary numerical constants. The source also registers angle variables such as `AngleLine_A_A1` and curve names such as `Arc_A3` and `Spl_A1_A2`. The Qt line angle is in degrees. The parser's trigonometric functions take radians. A straight implied line can register a length or angle even with its pen hidden. A formula-driven point stores no evaluated XY, so a reader must resolve the table, evaluate the formula and replay the dependency chain. [Point and curve writers](https://github.com/dismine/valentina/tree/v0.3.3/src/app/tools/drawTools) · [Curve geometry](https://github.com/dismine/valentina/tree/v0.3.3/src/app/geometry)

### Garment contour, seam and fold

A detail node's `idObject` resolves to a modeling ID and then to a calculation ID. Keep both links, the node order, its `type` (`NodePoint`, `NodeArc`, `NodeSpline` or `NodeSplinePath`) and `reverse` for curves. Consecutive points are joined by straight segments. The adjacent point nodes can specify the start and end of a selected curve segment. A modeling point can also carry its label offset. Deleting a detail can leave unused modeling records, as in `pocket-curve.val`. Build the garment perimeter from nodes referenced by a detail.

For the allowance, the program applies node bias `mx/my` to the source points or curve samples, offsets the ordered contour by `width`, resolves corners and removes loops. The node biases affect the allowance input while leaving the seam path intact. The native file holds the recipe. It does not hold the calculated cutting-edge vertices. The sewing outline always closes. When `closed=0`, as in `pocket-fold.val`, the offset is open from the first to last node, and the closing edge is available as a fold edge. In this fixture the omitted offset is at the left edge A3→A. [Detail generation](https://github.com/dismine/valentina/blob/v0.3.3/src/app/geometry/vdetail.cpp) · [Offset and join implementation](https://github.com/dismine/valentina/blob/v0.3.3/src/libs/vlayout/vabstractdetail.cpp)

## Companion measurements

| Type | Representation |
| --- | --- |
| Individual `.vit` | Root `vit`, version `0.2.0`. `personal` contains the template's demographics and email fields. `body-measurements/unit` sets the units. Under the body groups, the measurement variable is the element name and its numerical value is the `value` attribute. |
| Standard `.vst` | Root `vst`, version `0.3.0`. Top-level unit, description, table ID, `size/@base` and `height/@base`. The catalog is grouped under `body-measurements`. Each measure has `value`, `size_increase` and `height_increase`. The editor shows these values read-only. `grade.vst` is a synthetic input written from the schema, which Valentina opened. It is supplied to make the fixture independent of the stock table. |

Convert the table's lengths and increments to pattern units when they differ. Size and height base values provide the selector defaults. The implementation in 0.3.3 uses a fixed reference for the grading equation, 50 cm size and 176 cm height, with 2 cm size and 6 cm height steps. At selected size S and height H expressed in centimetres, a measurement or incremental value is

```text
base + (S - 50) / 2 × per_size + (H - 176) / 6 × per_height
```

The grading code does not support inches. In the worked standard fixture, the table's waist value is 480 mm with steps of 40 mm and 8 mm. At 500/1760 mm it produces a 120 mm line. At 520/1820 mm it produces a 132 mm line. The individual fixture instead changes one waist entry from 48 to 56 cm, which changes a rectangular detail from 12 × 8 to 14 × 8 cm. No calculation record changes between those two pattern files. [Measurement loader](https://github.com/dismine/valentina/blob/v0.3.3/src/app/xml/vstandardmeasurements.cpp) · [Grading calculation](https://github.com/dismine/valentina/blob/v0.3.3/src/app/container/variables/vvariable.cpp)

## Exported layout

The six `pocket_1` layouts were generated from the 12 × 8 cm pocket with a 1 cm closed allowance on A4 at 96 ppi, with rotation off. SVG contains two closed contours in the same path. The coordinate differences are 454 × 302 SVG units on the seam and 529 × 378 units on the cutting edge, approximately 120 × 80 and 140 × 100 mm at 96 units per inch. The raster PNG uses the same 793 × 1122 page grid and has an alpha channel. PDF reports an A4 page of 595 × 842 points. At 96 ppi its mark bounds are about 13 pixels to the right and below the SVG render, while the extents agree to about one pixel. PS and EPS have the same outlines as the PDF, generated through Poppler's `pdftops`. The OBJ is one planar mesh with 20 vertices and six faces (four triangles and two quads), with repeated vertices between faces and six-decimal coordinates at Z=0. Its plane coordinates are normalized by the exporter and lack real-world units. This layout's OBJ has a filled central face as well as the outer strip. Do not read its mesh as a set of native sewing and cutting edges. None of these formats carries the construction and measurement graph. [Layout export code](https://github.com/dismine/valentina/blob/v0.3.3/src/app/tablewindow.cpp) · [OBJ paint engine](https://github.com/dismine/valentina/blob/v0.3.3/src/libs/vobj/vobjengine.cpp)

## Reader

Run the standard-library Python reader from this directory.

```sh
python3 read_valentina.py testdata/patterns/pocket-curve.val
python3 read_valentina.py testdata/patterns/grade.val --size-cm 52 --height-cm 182
python3 read_valentina.py testdata/patterns/measure-large.vit
python3 read_valentina.py testdata/patterns/pocket-fit.val --measurements testdata/patterns/measure-large.vit
```

It emits JSON with source units, the ordered XML records and recovered geometry. It preserves modeled references and node settings so another reader can apply the contour and allowance rules. The arithmetic evaluator supports the fixture expressions, basic arithmetic and selected mathematical functions. The geometry resolver covers base points, distance/angle and along-line points, perpendicular and XY points, several line intersections, straight lines, circular arcs and the simple cubic. Spline length used in subsequent formulas is approximate. Unsupported or unresolved operations produce warnings and remain available in the XML records. The reader currently leaves cut-curve constructions, spline paths, unions, clipping of curves to their detail neighbours and the seam offset to a downstream implementation. For relative links it first uses the pattern's folder. Use `--measurements` to supply a relocated companion. The reader neither changes the XML files nor runs the program.

See [the fixture list](testdata/README.md) for contents and reopen pictures, and [the survey findings](survey-notes.md) for what Valentina adds to the shared drawing model.

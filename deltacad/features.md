# Commands seen in DeltaCad 2.4

| Menu | Commands seen |
| --- | --- |
| File | New from template, Open, Symbols, Close, Save, Save As, Delete File, Print, Printer Setup, Set Print Region, Print Preview, recent files, Exit |
| Edit | Undo, clipboard, Delete, Select All and Unselect All. Select submenu has base point, move, rotate, mirror, scale, group, erase, edit text and change layer. Edit Object submenu has endpoint edits, erase, corner, chamfer, radius, split and stacking order |
| Draw | Point, Line, Circle, Shape, Text and Dimension submenus, with F6 through F11 listed |
| View | Zoom, All, Scale, Box and Point views, Previous, Set Layer, View Layer, snap modes, grid, Offset, Extended Keyboard, calculator and toolbar controls |
| Options | Drawing Scale, initial size and position, Drawing Data, settings by tool, and Extract Group Data |
| Window | New Window, tile, cascade, arrange icons and Close All |
| Help | Contents, search, current toolbar-button help, registration, shareware and About |

## Draw tools

- Point includes equally spaced points, object points, midpoints and temporary points. A permanent point with the default red color survived save and reopen.
- Line includes independent or continued segments, horizontal, vertical, angled, perpendicular, parallel and spline tools. A test of the hidden line style also changed the toolbar weight to Thin.
- Circle includes center-radius, box, three points, tangent, two arc tools, ellipse, parallelogram and elliptical arc. The tests covered a center-radius circle and arc and an axis-aligned ellipse.
- Shape includes corners and center rectangles, parallelogram, triangle, multisided shape, polygon and continuous spline. Outline rectangle and triangle were tested.
- Text includes single and multiline entry. A short single-line label survived export and reopen.
- Dimension includes horizontal, vertical, angled, arrow, diameter, radius and angle tools. A horizontal dimension survived native save and produced a label and drawn parts in DXF.

The bundled README describes filled shapes and as many as 256 layers. The trial used outline shapes and two layers. It did not establish a hatching workflow, elaborate edits, the other dimension variants, nested groups, the printer path or the post-evaluation behavior. The menus show no 3D tool.

## Practice

The practice drawing is a four-by-two mounting plate outline with two holes of different diameters at unequal offsets. A horizontal dimension labels its width. The same pieces went into a named group. Extract Group Data with Bill of Materials and File output wrote one row with quantity 1 and the group name.

## Follow-up editor tests

The follow-up exercised every dimension tool, the filled version of the rectangular fixture, four- and five-sided polygons, a closed spline, a rotated ellipse and an elliptical arc. It copied and transformed instances of a single group, added a separate group containing another group, and built a symbol library with a simple drawing and a nested group in different sections. The bill of materials for GRPNEST listed quantity 1 for each group with nested groups enabled, and quantity 1 for the outer group alone with the setting disabled. The [fixture list](../testdata/README.md) describes the saved and reopened drawings. Print Preview on the isolated Wine setup reached the editor's default-printer error. The [guide](../guide.md) uses the bundled help for the remaining printer instructions.

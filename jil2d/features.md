# JIL2D 1b features

## Menus and icon pads

The three System pages cycle through **prev** and **next**. Hover over a title to see its entries. Move down through the drop-down and click an entry. An upper-case entry usually posts a separate menu title. The bar can hold several at once. Click in the scroll area or press **Insert** when the menu is closed to type a command.

| Page | Entries between prev and next | What was exercised |
| --- | --- | --- |
| System1 | Setup, Icons, Bins, Parms, Screen | Bins menu, grid toggle, units, drawing scale |
| System2 | View, Lines, File, Delete, Select, Unselect | Fit, ending a line, selecting lines, deleting all, writing and reading drawings |
| System3 | What, Layers, Fonts, Figures, Attributes, Management | Numbered layers, short text, macro loading. Remaining commands are listed in the configuration and were only partly tried. |

The pad selectors cover Construction, Geometry, Drawing, Change, Calculator, File, Dimension, Text and Figures. Hold the right button in the drawing and move while holding it. The graphic cursor stays where it was. The selected icon's hint appears below the drawing. Releasing runs the tool. The pad definitions and the three System pages are also listed in the configuration bundled with the program.

## Geometry and annotations

- Left clicks can be snapped. The position diamond follows the current point. A line can contain one point or a series of segments. Enter `newln` or press **S** to start another.
- Exact entries work through `add (x y) (x y) (x y)` and individual `add-pt x y` commands. For a longer outline, enter more individual points. Repeating the first point at the end makes the closing segment explicit.
- Styles and numbered layers are properties of lines. The default style is 1 and the default layer is 0. `set-style current 3` and `set-layer current 19` change the current line. The screen has separate zoom and drawing scale values. The tested files kept their geometry when the scale or the display unit setting changed.
- Construction lines have a separate saved flag. The construction-only fixture reopened and displayed.
- `circle` accepts a radius after a centre point. `arc3` changes the three current points into a circular arc. `reverse` can change which semicircle is displayed.
- Horizontal, vertical and parallel dimensions work on a current line with three points. The third point places the dimension. The first two supply the measured distance. Native files retain the points and the number format. The program supplies arrows, extension lines and lettering.
- Text can be placed at a point with a specified height and angle. The zero-degree and 30-degree tests stored the short text we typed. The saved text records carried unexplained payload bytes. The first text-only test had no visible lettering after fitting. A new test with an outline around the label reopened with the lettering visible in both formats.
- The program made an ellipse, a filleted corner, a pentagon, a visibility case, rotated lettering, a leader label and a balloon. Both native outputs of each reopened. The dimension cases also cover angular, radial and diameter layouts and a symmetric tolerance.
- Running `crosshatch all 1 0.45 45` on the ended outline produced steel hatching. Both saves reopened with the diagonal strokes.
- Two named instances from `STANDARD.LIB` saved and reopened in the `SYMBOLS` pair. The definition importer rejected a newly saved standalone FIG with “bad version number.” The same FIG read successfully as a drawing through `.read-binary`.
- The source material describes left-button strokes for zoom and other commands. The file and geometry tests used typed commands and menus. No 3D tool was exercised in JIL2D.

## Files and restrictions

File1 offers load, edit, save selection, save all, snapshot, Plotter and Metafile. File2 offers read figure, save figure, IGES, DXF and ASCII. The ASC, DXF, IGS, PLT and GEM drawing writers all gave a JILCOMP-only alert on the test shape. JIL2D wrote and reopened both MON and PI3 screen pictures of a new pentagon. It also wrote and loaded an original one-glyph FNT. Printer and direct plotter output were not tested.

The startup notice gives a limit of 400 saved lines. The large macro probe was stopped before its save completed. MONOVIEW and the separate advertised modeller and translator were outside the drawing tests.

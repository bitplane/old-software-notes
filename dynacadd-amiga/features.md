# Features checked in DynaCADD 2.04

The program uses six title-strip menus and banks of command icons. Hold the right button over the title strip to see **DynaCADD**, **Datei**, **Setze**, **Tools**, **Bilder** and **GCP**. The same button in the sheet finishes drawing chains, finalizes selections and accepts the default bounds of a view.

| Group | What was checked |
| --- | --- |
| File | Part and sheet setup, native Save and Save As, restart, transfer dialogs, DEF and DXF import/export, 3D export, exit |
| Settings | Units and scale, named active layer, pen colour and width, line style, hatch pattern |
| Insert | Point, free line chain, rectangle, centre/rim circle, circular arc, ellipse, text at a point, closed-pattern hatch and subfigure |
| Curves | Bézier and B-spline with four control points each |
| Dimension | Endpoints and offset position for an aligned dimension, and a horizontal object dimension that was undone |
| View and model | Defined rectangular and full-sheet views, top, front, right and isometric projections, three-corner face and a line with a raised end |
| Fonts and symbols | Existing short text font and creating a reusable two-line figure with a reference point |
| Keyboard | F1 free location, F2 endpoint, F6 selection window, typed calculator entry, Right Amiga+S/X/Q |

The lower-left prompt describes what to pick next. Selection icons change when a command needs objects instead of positions. A correctly selected hatch boundary highlights before the confirming click. Selecting an ellipse for hatching did not produce hatching in this run. Four individually selected edges of the rectangle did.

The other menu entries and icons include stored pictures, coordinate display and snapping settings, plotting and printing, geometric transformations, projection, hidden-line calculation, line-style editing and object reports. The first run checked their presence in the menus or help. Their output and geometry were not systematically tested. The drawing tests did not cover all construction modes, styles, layer numbers, drivers, curve variants or different releases of the import formats.

## Guide walkthrough

The follow-up run checked all six title-strip menus and the command families against the bundled help. It confirmed command tokens with trailing spaces, exact coordinate entry through Return, explicit 2D solid insertion, a line hatch around a round hole, the area report, native lettering, and a measured outward offset. The same 3D profile was extruded along Z with the face option, producing two panels. The native file, DEF and 3D DXF were opened again. The hidden-line display showed the face projections and temporarily suppressed the independent 2D shape.

The point-file command was in **OUTPUT** in this Amiga build. The plot, printer and PostScript dialogs produced HP-GL, DMPL, Calcomp, GEM metafile, EPS, PS, ILBM, GEM IMG, LaserJet raster and Epson raster files on disk. The decoded renderings are linked from the fixture list. FontEdit 1.18 and MakePlot 1.12 opened in the same Amiga configuration. Physical output, networking and the remaining in-command variations are described from the supplied documentation where available.

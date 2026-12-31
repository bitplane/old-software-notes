# AllyCAD 3.60 (Windows) test drawings: one of each

@N@ small drawings, each in every format that the program writes, made 31 December 2026 in AllyCAD 3.6 Freeware, "Version 3.60 (Build 3) 04/01/2008", by Knowledge Base Software, under Wine 11. All are our own. The drawings in the folder above (T01 to T43, BUSLOOP) are older and mostly in surveyor coordinates.

**How they were made.** Each is one macro, `macros/NAME.mac`, run in the program: it clears the drawing, sets everything that matters, draws with typed coordinates, saves the DRG and writes the exports. So the macro has the exact numbers. Then the program was started afresh, each DRG opened, Zoom All (and Draw All Hatch where there is one), and the picture taken.

**Settings, unless the table says otherwise:** Cartesian coordinates, millimetres, A3 landscape, 1:1, pen 1 (red), line type 1 (continuous), width 0, layer 0, Arial. Widths and text sizes in the macros are in tenths of a millimetre on paper.

| Folder | What |
|---|---|
| here | NAME.drg, the program's own file; geometry-*.geo, the construction lines beside it |
| `dump/` | the program's own listing (Tools > Dump Data) of every object with its coordinates: **compare a reader with this** |
| `listing/` | Export Macro, which draws the same again. The program leaves the inserts of blocks out of it |
| `dxf/`, `dwg/` | AutoCAD release 12 (AC1009), Save As |
| `cex/` | Caddie exchange, text. Widths, pen 200, bulges, blocks and pictures are lost in it, ellipses become circles and hatches plain black fills |
| `dos/` | the drawing for AllyCAD for DOS (also .drg, another format) and its .ini. It leaves out polylines, blocks and texts of several lines, so those files are empty |
| `versions/` | `everything` as DWG and DXF of AutoCAD 13, 14, 2000, 2004 and 2007 |
| `pictures/` | the DRG opened again |
| `picture-in/` | tiles.bmp, the picture that `bitmap` points to as C:\in\tiles.bmp |

The reader `new/notes/tools/allycad_drg.py` reads all of them, and `allycad_drg.py --check . dump` finds every coordinate, pen, type, width, size and text the same as in the program's listing.

Good to know:

- **Opened again:** every DRG here, after a restart. Of the exports, these ten in each of dxf, dwg, cex and dos: everything, block-uneven, ellipse-30deg, polyline-bulged, text-lines-centred, hatch-hole, symbol-attribute, dim-horizontal, circle, line-chain. They came back as they should, less what the table above says is lost; dashed lines in DXF and DWG come back continuous.
- `bitmap` opens, but its picture is blank: the program under Wine draws no pictures, only the placeholder (`bitmap-placeholder`).
- Zoom All goes by the drawing's points, so an arrow's head, a text or an ordinate can run over the edge of a picture.
- A small x in some pictures is the program's cursor, and the dashed magenta frame is the paper.
- An ellipse is typed with one axis and a ratio; the axis goes along the angle, and across it the ellipse is axis / ratio wide.
- `INSERT ... 30` turned the block clockwise, `ROTATE` and `ADDSYM` turn anticlockwise.
- The hatch pen given to STARTHATCHEX is not kept. The hatch has the outline's pen.
- The machine had no Windows fonts, so the letters in the pictures are stand-ins; the font names in the files are the real ones.
- An object called AFTER or P160 with nothing in it is what the program leaves after a hatch or a symbol.
- The preview inside each DRG (record 1000) holds a few leftover bytes of memory and differs from save to save.

@TABLE@

## Not here

- Line spacing of running dimensions (DIMPARM ignores the number in a macro), balloon with an arrow, freehand sketch and grouping by mouse: the macro commands made nothing or the plain thing.
- Plots and prints: the program needs a Windows printer for them.
- Import of HPGL, text and ArcView shapes; ArcView export (needs polygons with data).
- Turning-path runs and the ToolKit's walls, stairs, bolts and so on. They draw ordinary lines, arcs and texts.
- The program has no 3D and no materials or lights.

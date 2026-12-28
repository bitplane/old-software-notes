# EasyCAD 4.07 features

The twelve menu headings were visible in the running demo. The supplied menu definition lists 190 action entries, including the same action in several places. The counts below include submenu entries and exclude separators. Commands listed as menu entries were inventoried from that definition. The last column gives checks in the live program.

| Menu | Entries | What it covers | Observed |
| --- | ---: | --- | --- |
| File | 16 | New, open, save, print, DXF, restore, rename, discard, delete, update, menu file, script, exit | Open, import, Save/Save As limits, print setup dependency |
| Clip | 4 | Copy, cut, paste and clipboard options | Menu only |
| View | 23 | Redraw, background, origin, pan, zoom, saved views and layer visibility | Zoom Extents. Layer colours and backgrounds change when different samples open |
| Draw | 53 | Points and lines, circles and arcs, ellipses, polygons, wide paths, splines and Béziers, arrows, text, dimensions, fillet, chamfer, multipart polygons and symbols | Point, Line, Box, Polygon, Path, Circle, Arc, Ellipse, Cubic B-Spline, Text, Horizontal Dimension |
| Edit | 30 | Undo, entity edit, offsets, break/split, trims, nodes, arrowheads, erase, properties, move, stretch, scale, rotate, join, mirror, front and explode | Selection workflow checked with List. Transform commands listed in the menu |
| Copy | 7 | Ordinary, scaled, rotated, mirrored and layer copies, rectangular and circular arrays | Menu only |
| Insert | 10 | Parts and part arrays, group and ungroup, define/list/delete/place symbol | Group, symbol and hatch examples viewed in the samples |
| Specs | 11 | Grid, frames, crosshairs, group lock, styles, text, units, selection and external modules | Module installation and use |
| Mod | 17 | Location aids, including endpoint, midpoint, centre, nearest, intersection, angles and bearings | Menu and key labels only |
| Info | 9 | List, counts, coordinates, distance, bearing, length, area, calculation | List and the selection dialogs worked. The listed `COUNTA` command was rejected when typed. |
| Macros | 4 | Load, edit, save and clear a macro set | Menu only |
| Help | 6 | Help contents/search, command help, About, status | About and resource status worked. Full help navigation was outside the checks. |

`LAYERS` opens Layer Management. Choose **New**, name the layer, select **Set Current**, then confirm with **OK**. The demo marked the current layer with an arrow. The next red geometry went on the new layer. It also lets you select a colour independently from the layer. In a list, the normal starting layer is Standard (#1).

Most drawing tools accept typed points or clicks. The common selection dialog offers each entity, a window, layer, all entities, type, colour, style and the previous selection. The next dialog combines scopes with And, Or and Not or confirms with **Do It**.

FILLS and SAMPLE showed hatches, filled shapes and wide strokes. SAMPLE also showed rotated and vertical text, radius and diameter dimensions and curves. EXETER displayed more complex symbols and details. All observed drawing and inspection work was planar. No 3D drawing command was found in the supplied menu definition. Grid and snap buttons were visible and the grid appeared in several samples. The individual snap modes and plotting were outside the checks.

## Guide follow-up

The table above records the original 4.07 pass. The [expanded guide](../guide.md) now covers every stock menu entry and uses the shipped command Help for individual prompts and options. Further live checks covered the WinHelp viewer, selection and array scripts, a solid multipoly with holes, a reusable symbol with rotated references, the units, grid and style dialogs, and saving and reloading macros. The 4.50 pass exercised native saving, Write Part and Part Array, DXF export and re-import, Windows Metafile export, and PostScript printing. The 4.50 Specs additions for styles and Auto Save opened in Windows 3.1. See the [original drawings and their reopen checks](drawings/README.md).

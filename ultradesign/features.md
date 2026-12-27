# Commands and checks

| Menu | Commands |
| --- | --- |
| Project | Load, Save As, Save, Merge at root or current group, New, Quit |
| Display | Repaint, view zoom and centre, palette, colour by pen, layer or group |
| Draw | Seek to endpoint, midpoint, perpendicular, centre or intersection, then lines, ellipses, lettering, dimensions or hatching |
| Edit | Find or delete an object, mark it for the clip buffer, hook or unhook lines, move a vertex, extend, fillet, razor, edit text |
| Clip Buffer | Box selection, save, delete, drag, clone, scale, rotate, flip, change attributes, sort and move paint order |
| Setup | Margins, dimensions, pen styles, layers, groups, lettering styles, origins, scan limits, grid and snap, units, reports |
| Libraries | Use a library, choose and place assemblies, maintain a library |
| Dialog | Open on the drawing or Workbench screen, close, run commands |

The menu list is from the supplied menu definition. The drawing screen showed these eight menus. The tests used native load and save, the line tool, the ellipse tool and the Dialog commands for geometry. The line tool keeps a preview chain until it is ended. The ellipse tool waits for Render, even after its centre and radii are set. Native text retains the string, position and a style index.

The drawing program is 2D. The first session focused on the main primitives rather than clip operations or assembly insertion.

Follow-up tests also rendered a witness dimension and a solid fill. Library maintenance saved the tile as ULB. The tested dimension wrote two new lines and text. The solid fill wrote a native `HATC` record. CADVerter wrote DXF drawings, a raster ILBM picture and a UHAT hatch-pattern library. Its load menu also offered IntroCAD, Aegis Draw, HPGL and Roland DXY. Those four imports were not tried.
The saved ULB reported a successful load after a restart. The custom UHAT opened in the hatch setup requester, where the single pattern appeared as `Tile`. After rendering it inside the bracket outline, the drawing reopened with the pattern visible.

The guide session verified a partial elliptical arc and Clip Buffer Save, reopened the native pair and the clipped subset, and exported and reloaded the arc DXF. PasteUp saved and reloaded a portable two-view composition and a partial printer preset, and wrote EPS, printer PostScript, HPGL, DMPL and Roland plots. The HPGL plot opened in CADVerter. The Roland plot contains valid pen movement records and gave a blank preview in a fresh CADVerter session. The printed manual and physical output devices were unavailable.

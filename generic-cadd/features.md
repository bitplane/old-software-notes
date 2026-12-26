# Generic CADD 6.0 feature notes

## Tested in the editor

| Task | Command | Observed behavior |
| --- | --- | --- |
| Clear drawing | `DX`, then `Y` | Clears the geometry in memory. The old drawing name can remain in the status line. |
| Open native drawing | `DL` | Lists `.GCD` drawings. A typed basename works. On the samples with geometry, the program asked for an insertion point. Enter took `0,0`. |
| Manual coordinates | `MO`, `MR` | Origin mode uses drawing coordinates. In Relative mode a second pair was added to the first point of a line. |
| Straight lines | `L1`, `LI` | `L1` ends after a pair of points. `LI` continues a chain. Esc finishes the chain without removing the segments already drawn. |
| Circle | `C2` | Center, then point on the rim. |
| Color and layer | `LC`, `YC` | A typed color number changes the current color. A typed layer number selects the current layer. |
| Text | `TL` | A point and a typed line are accepted. The default height can make text too small to read when zoomed to fit a plate. Esc ends text placement. |
| Undo and redo | `OO`, `UU` | Both reported success on the practice drawing. |
| Fit and redraw | `ZA`, `RD` | Fit is useful after opening a drawing or typing off-screen coordinates. |
| Name in memory | `DN` | Presents the old name for editing before Enter. |
| Help | Alt+H, F10 | Opens a separate help viewer. F10 returns to CADD. |
| Native save | `DS` | Limited-demo message. No new GCD. |
| Other saves | `SA` | Component, Level 3, PCX and DXF choices refused. `SB` refused a batch file. |
| Plot | `DP` | The HP 7475A driver wrote HP-GL as `.DPF`. The PostScript driver wrote device and EPS files. All added the demo stamp. |
| AutoCAD DWG import | `LO`, then `A` | A Release 11/12 file reached a font prompt and produced a conversion report with sequence-end errors. No complete drawing was verified. |
| DXF import | `LO`, then `X` | The selector listed both inputs. A Release 11/12 export and a simpler line file stayed on the loading screen. The line file showed no drawing after 30 seconds. |

## Overview from the menus

I opened all 14 root menu groups and the Shortcuts, Attributes, Menus and Convert submenus. The table describes their entries. The earlier table and the practice notes record the commands I ran.

| Menu | What it covers |
| --- | --- |
| Draw | Points, joined and separate lines, rectangles, regular polygons, circles, arcs, ellipse, three curve tools, double lines and repeated drawing. |
| Snaps | Point, object, midpoint, percentage, intersection, parallel, perpendicular, tangent, arc center, grid and component snaps. |
| Trims | Trim, extend, fillet, chamfer, intersection and multiple-object options. |
| Constraints | Orthogonal mode and angle, tracking, grid, cursor and manual-entry controls. |
| Edits | Point movement, move, copy, mirror copy, radial copy, rotation, scale, change, break, stretch, Bézier editing and erase. Shortcuts apply several of these to an object, a window or a drawing. |
| Text | Line placement, character operations, text settings, font creation and ASCII loading. |
| Components | Creation, insertion, scale, rotation, explosion, removal and file commands. The Attributes submenu lists attachment, edit and file commands. |
| Zooms | Fit, window, in and out, pan, previous view, redraw, named views and multiple views. |
| Dimensions | Horizontal, vertical, aligned, angular, radius and diameter, plus leaders and settings. |
| Layers | Selection, visibility, naming, changes, layer transform and layer files. |
| Hatch/Fill | Window, object, fit and boundary methods, plus settings and fill color. |
| Display | Color, line type, width and scale, units, coordinate display, points and redraw controls. |
| Utilities | Measure, explode, object information, filters, selection, limits, batch and macros. |
| File | Plot, print, PostScript, environment, file paths, load and save. The Menus and Convert submenus list editor and digitizer menus, AutoCAD and DXF exchange, HP-GL conversion and ASCII load. |

The drawing plane is 2D. The Level 3 save choice is not evidence of a 3D editor in this demo.

## Practice runs

The stepped plate took one chain of six lines and two two-point circles. The offset step and the two distinct hole positions make orientation easy to check. Retyping the outline in Relative mode would move each successive point from the previous one. `MO` is a useful first step for an absolute-coordinate exercise.

A second run checked `RE` with opposite corners, then stepped through `A3` (start, middle point, end) and `C3` (three points on the circle). The rectangle appeared. The three-point entries returned to the command prompt without visible new geometry in that pass. `EP`, `BV` and `CV` reached their point prompts. I opened the text, hatch, dimension and measure settings menus. This run did not verify a completed ellipse, spline, hatch, dimension or component.

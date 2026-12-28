# Commands observed

The [guide](../guide.md) is the command reference. It combines the editor menus and prompts, the archive README and the chapters embedded in SUNHELP.EXE. The [fixture index](../testdata/README.md) links each verified SSD and its reopened image.

| Area | Evidence |
|---|---|
| File | Populated SSDs saved and reopened after a restart. An empty drawing gave a write error. The three supplied SSDs opened in 1.00. Print reported that it could not open a printer in the test setup. |
| Draw | Line, Box, Circle, Arc, Polyline, Bezier, Point and Text produced the documented fixture records. Line, Box, Circle, Arc, Point and Text accepted numeric entry. Alternate circle and arc construction instructions also draw on the built-in manual. |
| Edit | Verified Copy, Move, Erase, Scale, Rotate, Mirror, rectangular and polar Array, Extend, Trim, Break, Fillet, Chamfer and Explode in separate SSDs based on BASE. Copy Image reported success, with clipboard image retrieval unverified. |
| View and Window | Zoom Window generated a second drawing view, and Cascade, Tile, New Window, Zoom Page and Zoom All were observed. Redraw is in the Toolbox and described by the built-in manual. |
| Toggles and Settings | Quarter-inch Snap produced exact increments, and Orthogonal changed the same mouse gesture from a sloping line to a horizontal one. Named layers, color, dash style, protection, visibility, drawing scale and origin are recorded in the fixtures. |
| Help | The supplied SUNHELP.EXE is the built-in manual. It includes the basics, drawing aids, layers, all eight drawing tools, pick modes, all edits and Print/Plot. |

The menus offered 2D drawing with SSD and printer output. The program had no separate dimension, hatch, symbol, 3D or file interchange command.

# Commands and limits

This is the inventory from the initial fixture run. See the [expanded guide](../guide.md) and [guide verification](guide-verification.md) for the subsequent checks.

Commands in the last column were offered by the interface or listed in the installed menu definitions. They were not tested unless the middle column says otherwise.

| Menu | Used | Other listed commands |
| --- | --- | --- |
| File | `DL` load, `DS` save, `DI` read commands, `BS` save block, `BL` load block, `QU` quit. `DO` reached the output prompt and produced no file. `PL`, `DF`, `RX`, `ST` showed the demo restriction, and `LP` reached file selection. | Run script/program, DOS shell, calculator, load/save configuration |
| Snaps | Right-button nearest point during dimensioning | Parallel, perpendicular, midpoint, intersection, centre, fillet, extend and trim |
| Text | Text place `TP`, size `TZ`, angle `TA` | Width, line spacing, erase, read plain text, date and time |
| Dimension | Horizontal `DX` | Vertical, aligned, angular, arrow pointer, dimension text, text placement, cumulative, extension, Y rotation, arrow type, distance, horizontal, vertical and angle measurements |
| Window | Window selection for block creation | Zoom, erase, copy, mirror, resize, move, rotate, stretch, extend and change |
| Zoom | `ZA` fits the drawing. `ZO` reached the centre prompt | Zoom window, zoom in, pan and last view |
| Edits | Erase drawing `ED`, units `DU`, decimal places `DP` | Redraw, regen, object erase/copy/move/change, segment line, erase last, text erase, two window erase modes, unerase, drawing resize, side menu toggle and coordinate display |
| Draw | Free chains, `RE` rectangle, `CI` circle, `PO` polygon, `AR` arc, `C3` and `C4` curves, `DD` double lines, `TH` offsets, `LT` line type, colour, `BC` create block, `BA` block angle, `BP` place block, `LS` and `LH` layers | Cursor colour, radial copy, unload block, fillet radius and chamfer |

The program dealt in flat lines, stroke lettering and circles. The menu inventory showed no hatch, solid fill, ellipse, surface or 3D tool. The maximum layer number of 499 and the 20-block in-memory limit are from the supplied instructions. Layers 1 and 17 were exercised. Circles and text display in grey in the tested examples. Solid and dashed were the two line types offered. Colour 4 was red and colour 5 was magenta.

The demo had no observed key or clock prompt during repeated starts. The screening entry calls it a demo and reports a successful native save. The DXF and plot claims in the full instructions describe options unavailable in the copy tested here.

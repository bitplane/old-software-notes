# IBM CAD/3SX features

## Checked in the DOS editor

| Area | Observation |
| --- | --- |
| Draw | Line, Box, Arcs, Point, Text, Polygn and Xhatch made working shapes. A box remained a closed line path. The circle remained a curved shape with its own center and radius. |
| Color and line type | Color → Lines set white, red and green for new lines. Customize → Line Type set short dash for a matching line. A new drawing can inherit the previous color or line type. |
| Views | Level → New View added a second named view. Lines made in the two views remained separate in the file. |
| Files | New Drawing cleared the working drawing. Save Drawing and Compress+Save both wrote native DWG. The compressed plate occupied 15 blocks and the ordinary save occupied 21. A fresh launch opened all 15 native fixtures. |
| Plot | Start Plot wrote HP-GL for all 15 fixtures using the supplied HPGLPLTR driver. The file contains pen moves, lines and circle instructions. Start CGM reported a missing configuration. |
| Macros | The editor ran original drawing and saving macros from its startup macro. Invalid numeric input suspended playback. |

The main menu offers Draw, Dimension, Files, Plot, Text Menu, Customize, Globals, Color and Readout. The Draw menu includes shape selection, zoom and level controls, editing, curves, symbols, hatching and analysis. The Files menu offers merge, drawing notes, macro playback and recording, symbol files and text import/export.

The guide expansion checked the menus against the running DOS editor and the supplied help. The additional fixtures include ellipses, splines, center marks, arcs, standalone and associated annotations, filled and offset outlines, a double box, a Boolean union, chamfered and filleted corners, line widths and named geometry, a second layer, a second pattern, and formatted text. Native files were reopened with a fresh working database. Save Raster Image wrote a TIFF that Draw → Image placed successfully. Text File exported a line of ASCII and imported it again. A fresh session listed the original RAMP entry in the new symbol library.

## Read in the DOS manual

The manual and help also describe fill patterns, grids and input aids, IFF under Merge Drawing, and CGM under Plot. The DOS copy did not offer an IFF save entry in Files. The shared help describes 3D operations omitted from the observed DOS Arc Options, Rotate and Scale prompts. The guide labels the documented branches separately from the verified transfers and fixtures.

Drawing methods were rehearsed from the menus with a fresh hand-placed plate. The bottom line guided corner, center and circumference picks. The DOS documentation lists function keys, but the tested F3 input did not switch menus during a line command.

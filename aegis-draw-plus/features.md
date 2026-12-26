# Features

The menu names and tool labels below were seen in DRAW Plus 2.01.
Working examples are in the fixture list.

| Menu | Commands seen |
| --- | --- |
| Project | New Drawing, Open, Save, Save As, Plot, Print, Pick Plotter, Plot Size, Kill Drawing, Fast Menu, Quit, About Draw |
| Edit | Undo, Cut, Copy, Paste, Erase, Modify, Group, Mirror, Array, Numeric |
| Tools | Line, Rectangle, Polygon, FreeHand, Arc, Circle, Ellipse, Text, Dimension, Part, Drag it, Rotator, Clone, Eraser, Explode, Sizer, Back, Color, Stats, Hook |
| Display | Zoom, Full Display, Grid On/Off, Ruler On/Off, CrossHair On/Off, Set Color, Repaint Grid, Layers Shown, Resolution |
| Options | Line Pattern, Line Weight, Fill Pattern, Grid Size, Grid Pattern, Units, Orient Plot, Set Rounding, Format, Font Size |
| Preferences | Layer, Filled, Numeric Display, Grid Snap, Data Snap, Rounding, Smoothing |
| Colors | 16 palette swatches and Modify Colors |

- Rectangle and circle commit when the second point is picked. A
  chain of straight segments or closed polygon needs a double-click
  at its final point. Pressing Return during an unfinished line
  discarded the preview in this run.
- Text stayed editable as text in the native file. A path drawn with
  FreeHand saved sampled intermediate coordinates. The arc and
  ellipse saved their own parameters.
- Edit > Numeric selected an area and brought up an area coordinate
  requester. Tools > Stats showed fields for a single feature, including
  the length, angle and layer of a rectangle edge. Undo removed the
  last dimension when tested on BRACKET, and restored a cut circle in
  the COPYBOX test.
- The active-layer requester showed a grid of columns A through Y
  and rows 0 through 9. A0, B0 and B1 were tested. When a cell is not
  shown, enable it with Display > Layers Shown before selecting it as
  the active layer. The startup mask showed A0 through P0.
- Drawing controls can take a moment to redraw or accept the next
  input. Consecutive circle clicks sometimes lost the first point
  of a second circle when sent too soon.
- A native drawing can carry its stock parts. A standalone part stores
  its shapes in local coordinates. One part was placed twice in PLACED.
- The supplied plotter drawer offered several drivers. File export
  was tested with HP 7475A, Epson HI80, Mannesmann PIXY 3 and HI DMP 52 MP.
- Tab entry created an exact line at 30°. A smoothed Line path used
  the same saved vertices as its unsmoothed counterpart and recorded
  a flag for the curved rendering.
- Array, clipboard paste, single-object rotate and drag, Mirror, and
  area numeric scaling and rotation produced saved fixtures.
- Zoom > Window opened a detail view of the same drawing. The Mode
  change under Resolution redrew the open drawing, and the interlaced
  display exported a 640 × 400 bitmap.
- Hardware printing, a physical plotter, other plotter drivers and
  alternative Amiga ROM versions were not tried. The available menus
  were for planar drawing. The guide distinguishes the settings and
  commands tested from those described by their visible controls.

# SURFCAM: raw notes

SURFCAM 6.1 for Windows, demo, from Surfware, 1996. "Build 27". Run under Wine 11 on a hidden 1024x768 screen. Everything here was seen in the program unless it is marked *(read)* or *(not tried)*.

## Terms

- `DEMO3.TXT` in the package: a non-exclusive licence "to demonstrate the use of the software". No translating, changing or taking apart.
- Start screen: for demonstration, evaluation or education only, not for commercial work. Files saved by it open only in the demo or the teaching version.
- From DiscMaster item 23262, `CHIP Mart 1997.iso`, folder `SurfCam`. 15 MB packed, 36 MB unpacked.

## What the demo refuses

| What | Result |
|---|---|
| Save as `.DSN` | it only saves `.DEM` |
| Write DXF, CADL, STL | "DEMO version cannot write ...". DXF and CADL leave an empty file |
| Plot | "cannot plot". Print in the System menu is grey |
| Verify | "RELEASE VERSION ONLY" |
| IGES out, in the utilities | "Software Interface Module is not responding", which means the dongle |
| Involute, in the utilities | "Sim is not active" |
| Tool path file, Files > Inc > Start new | it opens the file and leaves it empty, without a word |

It does allow: opening `.DSN` and `.DEM`, reading DXF and CADL, IGES to `.DSN` in the utilities, and copying the picture to the clipboard. None of the limits was worked around.

## Installing

The installer crashed under Wine. The files were unpacked and put where the installer's own script puts them:

- the common folders and the inch set (`.ICH`) into `C:\SURFCAM`. The millimetre set is `.MET`
- the three tool folders (`MTOOL`, `LTOOL`, `ETOOL`) together into `C:\SURFCAM\TOOL`, or it can't show the cutter: "Unable to open cutter display file"
- `DEMO.PST` as `SURFCAM.PST`
- `MFC30.DLL` and `MSVCRT20.DLL` from the package's `WINNT` folder next to the program, for the utilities
- an empty folder `STL`

Program: `SURFWIN.EXE`. Utilities: `SWINUTIL.EXE`.

## The screen

Menu of buttons on the left. Each has an underlined letter, which works as a key. Esc goes back, and pressed twice it goes to the main menu. Prompts are in the line at the top. Icons for the views are above it.

Status box, bottom left. Every line can be clicked:

| Line | What |
|---|---|
| color | 0 to 15, from a list. 10 green, 11 cyan, 12 red, 13 magenta, 14 yellow, 15 white, 9 blue |
| view | 1 top, 2 front, 3 back, 4 bottom, 5 right, 6 left, 7 isometric, 8 axonometric |
| cview | the plane that is drawn in, same numbers. 0 follows the view |
| layer | the current one, by number |
| D | depth |
| S | scale |
| coord | WRD or VIEW |
| mask | what can be picked *(not tried)* |

## Menus

- **Create:** Point, Line, Arc, Circle, Spline, Surface, Text/Dim, Vector.
- **Line:** Tangent, Endpoints, String, Horiz, Vert, Both, Angle, Cross prod, Offset, Rectangle.
- **Arc:** 3 points, Center/Rad, Center/Dia, 2 pnts dia, Ctr/st/end, Tangent 2, Tangent 3, Offset.
- **Spline:** Points, Elements, Optimize, Ellipse, Sprl Helix, Surf. Flow, X-section, Surf. int, Cutter int, Project, Blend.
- **Surface:** Points, Cross sect, Drive curv, Offset, Fillet, Composite, Primitives, Revolution, Extrude, Blend, Trim Plane, Options.
- **Primitives:** Cylinder, Cone, Sphere, Torus, Wedge, Cuboid, Plane.
- **Text/Dim:** Linear, Align, Radius, Diameter, Angular, Leader, Text, Style, Change stl, MouseText.
- **Edit:** Color, Flip elem, Trim/break, Increment, Splines, Surfaces, Poly lines, NC, Tangency, Join, Extend, Text/Dim, Cntl_pts.
- **Edit > Surfaces:** Side, Direction, Corner, Arrow, Decompose, Twist Vecs, Polygon, Display, Align, Untrim.
- **Display:** Fit, Rotate, Zoom, Unzoom, Pan, Last view, Next view, Redraw, Shade.
- **Transform:** Distance, Location, Rotate, Scale, Scale XYZ, Mirror, To View, Offset. Copy or Move.
- **Files:** Get, Append, Save, CADL, DXF, Plot, Inc, Digitized, STL, New.
- **Layers:** Make, Current, Set, Change.
- **NC:** modes Wire Edm, Lathe, 2, 3, 4 and 5 axis. 2 axis: Pocket, Contour, Drill, Contour 3D, Options, Edit, Post. 3 axis: Cut, Project, Auto rough, Planar, Contour 3D, Drill, Options, Edit, Post.
- **Analyze:** Angle, Distance, Min/Max, Elements, Location, Time, Status, Version, Tangency, Surf Pnts, Curvature.
- **Options:** Display, Tolerances, Inches or Millimeter, Mill Axis, Create.
- **System:** Clip to DDB, Clip to DIB, Font, Print, Print Setup.
- **Utilities** *(menu read)*: read IGES (used), CSF, DES, FST, MESH, NCAL, SPAC, SUP, VDA. Write the same kinds and old DSN. APT and NC to and from INC, setup sheets, gears and cams.

## Giving a place

A menu comes up each time: Sketch (anywhere), Point, Endpoint, Center, Intersect, Relative, Keyboard, Quadrant. The choice stays for the next place.

Keyboard: `K`, x, Tab, y, Tab, z, Return. Commas don't work.

## Surfaces, step by step

- **Ruled, or through sections:** Cross sect, Sections, Single. Click the curves in order, or Visible for all. Done, then the direction or method, Return.
- **From four edges:** Cross sect, Grid. All four curves in one go, Done, method Bicubic.
- **Swept:** Drive curv. The path, then each section and its place on the path (Center, and click the circle), Done.
- **Turned:** Revolution, Element, the axis, the curve, the angles.
- **From a grid of points:** Points, Points. ControlPts with rows, columns and degree. 16 places for 4 x 4.
- **Between edges:** Blend, two to four edges, Done.
- **Copy at a distance:** Offset. Two questions: distance and side, then colour and layer. Both need Return, or nothing is made.
- **Rounding:** Fillet, radius, two surfaces. It lies on the sides that the arrows point to. Variable radius also asks for a reference curve, and wasn't finished.
- **Trim:** Composite, the surface, Single, the curve on it, then click the side to keep. Done. A plain circle isn't taken. It first has to be laid on the surface: Spline, Project.
- **Flat with holes:** Trim Plane, Auto (with the mouse), Visible, Done. Takes plain lines and circles.
- **Cut back to a rounding:** Composite on each surface, with the edge of the rounding as the curve.

## Shading

Display, Shade, Select, Visible, Done, Shade. In Options, set Sort type to Full and Shade type to Smooth. Quick, the default, gets crossing surfaces wrong and shows facets. The settings last until the program ends. Redraw takes the shading away.

## Turning, mirroring, layers

- **Rotate:** Display, Rotate, then the arrow keys. Only the net turns. Then Esc and shade it again. The view number becomes 0.
- **Mirror:** works in the plane of cview. For a copy across z = 0, cview 2 and two points on the x axis, such as 0,0,0 and 10,0,0. Then "Copy to layer" on current, or it stays on the layers of the original.
- **Project:** pushes the curve straight at the plane of cview.
- **Hiding layers:** Layers, Set, Invisible, first and last number, Return, Done. Visible works the same way. A click on a name in the list renames the layer.
- **Text of sizes:** Text/Dim, Style, Text, Text height. 0.2 is too small for a part of 15 inches.

## Milling

NC, NC mode, 3 axis, Cut. Click a surface, choose the tool from the library, Return, then a page of speeds, Return. The cutter is drawn as a wire ball that runs over the surface and leaves its path.

- The cutter works on the side that the arrow points to. On the scoop that was the outside, on the cowl the inside. Edit, Surfaces, Side and a click on the surface turn it round. The arrow is small, so zoom in on the corner to see it change.
- Options, Display, "Tool animation wait" slows the cutter. Double-click the field and type. At 0 the cowl's half was done in a third of a second, at 1 a pass took five seconds, at 3 about fifteen. Esc stops it.
- Set it before NC, Cut. Opening Options closes the box with the cutter.
- "Scallop value" is the height of the ridges between the passes. With the 1 inch ball cutter, 0.02 gave passes about 0.28 apart. Clear the field first, as typed figures are added to the old ones.
- The path stays on the screen after Redraw. Opening the part again clears it, and it isn't saved.
- The centre of a ball cutter's path at the edge runs lower than the part, here half an inch under the middle line.
- Planar cuts parallel lines over many surfaces *(opened, not finished)*.
- After a restart it is back in 2 axis.

## What goes wrong

- **Dialogs and menus remember.** Points stayed on ControlPts and Drive curv on Chain, and the same clicks then gave a twisted handle. Look before the first click, or press S for Single.
- Things are drawn in the plane you look at, as long as cview is 0.
- Visible means at once: it picks everything and goes on. No Done is needed in Transform.
- Clicks where two lines cross, or near a surface's grid lines, take the wrong thing.
- Append gives the part the name of the file that was added. **A save after it goes to that name.**
- Asking to open another part asks first whether to throw the changes away.
- In millimetres, the start-up scale is still made for inches. Fit first.
- The Options menu shows the unit that is set now, and its letter changes with it.
- **Leave with Exit.** When the program is killed, it leaves `dsn0.tmp` next to itself, and the next start complains about an illegal type.
- Delete is the only command with an undo.
- F1 does nothing. Help > Contents works.

## A practice piece: a scoop

`drawings/scoop.dem`, made with `tools/scoop.sh`. In the side plane (cview 5), three arcs through Sections make the bowl. A curve and three circles through Drive curv make the handle. The bowl is appended to it. There is a small gap between them, as nothing closes the back of the bowl.

# Round 3, part B (claude-sonnet, 29 December 2026)

All tried in the running program. Screenshots are `screens/r3b-*.png`. Left = left button, right = right button, both = both together.

## Sidebar
- **Pen #, Lintyp, Layer** set the values for new items. Pen list: 0 White, 1-15 Black (mono), prompt `Pen is # 1 - 1 - Black` (r3b-n7). Lintyp list: 0 Solid to 7 Border, `Linetype is 0 - 0 Solid`. Layer: `Current layer is # 0`, list 0-15 with a tick on layers in use (r3b-n5). Click a row. Saved file confirmed pen 2, layer 3, linetypes 1, 3, 5 (LTYPES.DWG).
- **Point modes**, tried with Check > Coord; they can be changed while the command waits:
  - Endpt: `Select item endpoint` -> the end nearest the pick (r3b-end2).
  - Intsec: `Select 1st item of intersect`, `Select 2nd item of intersect` -> crossing point (r3b-int3).
  - Midpt: `Select arc or line midpoint` -> midpoint of the item picked.
  - ArcCen: `Select arc or circle center` -> centre (r3b-cen2).
  - OnItem: `Select point on line or arc` (prompt only; no result obtained from the picks made).
  - Coord: `Enter absolute coordinate >`, type `1,2`, Return: a marker is drawn; **left again to accept** (r3b-co5). Result x 1.000, y 2.000.
  - Rel: `Enter relative coordinate >`; `1,1` on a freshly loaded drawing gave x 1, y 1.
  - Polar: `Enter polar coordinate >`; `2,90` (distance, angle) gave `x -1.021e-11"  y 2.000"` (r3b-po2).
  - While a typed-coordinate prompt is up the pointer does not move; right button leaves the command (once it needed a second press).
- **Angle 2pt**: Check > Angle, two points (0,0), (2,2) -> `Angle = 45.000°` (r3b-a3). **Angle Item**: pick a line -> `Angle = 217.147°` for the line dimensioned as 37.147°, i.e. measured in the line's own direction (r3b-b2).
- **Dist Item**: pick a line -> `Distance = 5.175"` (its length, r3b-c2). Picking a circle gave no new result (once).

## Display
- **Zoom**: `Zoom screen view`, legend In / Cancel / Out. In = left at one corner, a rubber box follows, left at the other: that window fills the view (r3b-z6, z7). Out = both buttons: the view shrinks. Display > Reset goes back.

## Check
- **Area**: `No area found` on a plain drawing and also with a rectangle grouped by Group > Region; no result ever obtained.
- **Disk**: `Select drive`, list A: to E:; chose C: -> `536870912 bytes available on drive C:` (r3b-d5; the figure is the emulated drive).
- **Item** on an exploded shape reads `Line 0 pen 1 layer 0` with both end points (r3b-u5).
- Symbol, Symlist: not tried (need an inserted symbol).

## Mask
- **Item**: `Select item to mask` (Mask / Cancel); the picked item is hidden, the command stays for more. The screen may not show it until Display > Redraw (r3b-m11).
- **Region**: two corners, `All in region or Limit -` (All / Cancel / Limit), then Mask / Cancel / Unmask: left hides what was chosen.
- **Layer**: range list, layer list, then `Select layer to mask or unmask` with Mask / Cancel / Unmask. Masking layer 0 emptied the drawing (r3b-l3); **Mask > Clear** brought it all back (r3b-l5).

## Group
- **Region** legend is All / Cancel / Limit (Limit not tried).
- **Path**: `Select starting line or arc in path`, Add / Cancel / Remove. One pick on a line took it and the connected line and arc with it (r3b-p4).

## Shape
- **Draw > Shape > Poly, Side**: both buttons at `Polygon center or side`, then `Polygon side endpoint or midpoint`, Endpt / Cancel / Midpt. A point, then left 1.5" to the right, gave a hexagon about 1.5" wide between the two points; how the points define the size was not worked out. Midpt not tried (r3b-p1, p2).
- **Ellipse, Skew**: at `Point on side of ellipse` both buttons = Skew: a tilted ellipse, then Open / Cancel / Filled (r3b-q3).
- **Modify > Shape > Undo** (explode): `Pick poly to explode` (Pick / Exit), pick the outline, then **Accept / Reject**. After Accept the poly is separate lines (checked with Check > Item and in a saved file: the 24-point ellipse became 23 lines) (r3b-u2, u5).
- **Modify > Shape > Smooth**: `Select poly smooth or straighten`, Smooth / Exit / Edge. Left on a filled pentagon and on a triangle made by Path, and both buttons on the pentagon: no visible change, saved point lists unchanged. Open.
- **Modify > Shape > Edges**: `Select poly to show or hide edges`, Show / Exit / Hide. Hide (both) on an ellipse and Show on a pentagon: nothing visible changed. Open.

## Hatch
- **Pattrn** list: click a row. Prompt `Crosshatch pattern - 0  Iron (31)?`. Chose Square grid; Build showed the grid, Accept (r3b-h1, h5; HATCH2.DWG).
- **Angle**, **Space**: `Crosshatch angle - 0.000° :` / `Crosshatch spacing - 0.100" :` with Set / Okay. Typed values never showed and the prompt stayed (tried twice each, with and without Set first); right (Okay) left it. Open, possibly a driving fault.

## File
- **Drawing > Merge**: file list, `Merge rotation angle - 0.000° :`, `Current Merge scaling factor - 1.0000` / `Merge scale from size - 1.000" :`, `Merge scale to size - 1.000" :` (Okay keeps each), then `Select origin for Merged drawing` (Origin / Cancel) and a grid point (r3b-a1). No merged items appeared on screen (twice; not redrawn or saved to check). Open.
- **Drawing > Delete**: file list, `CONFIRM DELETE of drawing file - C:\shape2.dwg`, Delete / Cancel; the file was removed (r3b-dl2).
- **Slide > Dir** with no slides: `There were no files that matched C:\*.pic` / `Push any key to continue.` (r3b-sd2).
- **Library > Close**: `Select library type`: Drawing library, Symbol library, Slide library (r3b-lc). No library was open to close.
- **Print > Setup**: clicking it showed no prompt or dialog (once).
- **End**: `** VERIFY session end.  You have an active drawing`, End / Cancel; End returns to the GEM desktop (r3b-en).
- Plot: left alone, as asked.

## Traps
- While a point is being picked, the pointer stays inside the drawing area: menus cannot be reached until the command is cancelled with the right button. Most commands repeat until cancelled.

## Driving
- Own `h.py` op `x` moves the pointer into the drawing (raw 180 90) and holds the right button, to cancel a command before the next menu click.
- Left-hand rows: click about 5 px above the label centre (Pen 44, Lintyp 55, Layer 65, Coord 80, Rel 90, Polar 100, Gridpt 110, Endpt 120, Intsec 130, ArcCen 150, OnItem 160, 2pt 185, 3pt 195, Item 205, Dist 2pt 231, Item 241; x = 30).

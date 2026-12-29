# A9CAD guide: review notes (29 December 2026)

## Tried in the program
The guide's first drawing, followed in order in a freshly started program (rectangle, circle, zoom, layer, text, horizontal dimension, Save As, restart, Open): it worked; layer `notes` was current after reopening. At step 10 the first menu click missed; File > Exit was verified afterwards, with unchanged and changed drawings. Also: draw and modify commands, dimensions, layers, clipboard, zooms, EMF, old files (see explored.md); SNAP, ORTHO, endpoint/midpoint/nearest snaps, Select/Deselect, Cut, Redraw/Regen, scroll bars, Window menu, one value in General Settings, Active Document Settings, Dim Style and Text Style, exit prompt.

## Only from the help or the program's texts
Marked (help) in the guide: Windows versions, uninstalling 1.x, uninstall steps, BMP for Image, Draw > Block (no such item), several snaps at once, Clear OSnaps meaning, several drawings open, the printing "Known Issues".

## Snap, pan and save retest (second pass, Wine 11, GrabPointer=N)
Line (10,10)-(50,30), circle (80,40) r10, fresh program per snap kind, values read in the properties panel (`shots/retest-*.png`). Endpoint, midpoint, nearest, centre (clicked on the circle), insert (text), intersect (two clicks): correct as first and second point. Perpendicular: (36,23) twice as second point; as first point it dropped from the last clicked place (2). Centre clicked at the centre: no snap (4). Intersect with one click: no line. Clear OSnaps: three points afterwards unsnapped. **The earlier "not on the first point" and "Clear does not clear" were a testing error: the icons are toggles and each trial clicked them again.** The snap entries in `explored.md` from the first pass are superseded. Pan (held drag) and Zoom Previous (after Extends and after Window) work. Plain Save: Save As box when unnamed, then silent overwrite. File > Print box matches the guide. Offset made its parallel line again; Help window blank again. GrabPointer was not compared with and without, so its effect is unproven.

## Still open (for a next pass, not for the guide)
OSNAP button clicked by itself; several snaps together; insert snap on blocks; printing with a printer. Seen once and not retested (a script to redo Break, Fillet, Join, Extend, text rotation and PolyLine arcs started none of the commands, so it shows nothing): Join, Break, Extend, Fillet radius last, dim style change updating dimensions, text style height, rotation in radians, PolyLine arc toggle. Also untried: New/Rename of styles, Point Style/Justify/Font/Background lists, Grip and Pick Size, deleting an empty layer, Window Close/Close All, Check Web for Update, grid limits.

## For a reviewer
The DXF reader `tools/dxf_list.py` ran over all test drawings without error on 29 December. The walkthrough's saved plate.dwg was not added to testdata.

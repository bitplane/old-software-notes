# GammaCAD PRO 3.00: feature table

- Film is how good it looks, from 1 (skip) to 5 (a highlight). This is my judgement.
- Seconds are at hand speed. "~" is worked out from the number of clicks. The program itself answers at once.
- Works: yes = did its job each time; care = works, with the trap named; no = it didn't work here.
- Most were tried once or twice. It isn't a long test.

## Tried

| Feature | Menu | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| Line, chain of lines | Draw, Ctrl+L | ~4 | 3 | yes | |
| Rectangle | Draw | 5 | 3 | yes | 13 of them took a minute |
| Circle | Draw, Ctrl+I | ~4 | 3 | yes | |
| Arc | Draw, Ctrl+A | ~5 | 4 | care | start, centre, end |
| Ellipse | Draw | ~5 | 3 | yes | becomes a polyline |
| Point, four kinds | Draw, Ctrl+P | ~3 | 1 | yes | |
| Polyline, open and closed | Draw | ~6 | 3 | yes | |
| Fill and six hatches | Draw | 3 | 5 | care | polylines only; starts as solid black |
| Text | Draw, Ctrl+T | ~6 | 3 | care | words first; System font ignores the height |
| Font, angle, width, justification | Options | ~5 | 2 | care | font box is empty in Wine; set by automation |
| Dimensions, five kinds | Draw | 7 | 4 | yes | they don't follow the object |
| Bitmap | Draw | ~8 | 3 | care | came out upside down here |
| Typed coordinates | right button | ~4 | 2 | yes | |
| Grid and grid snap | Options, Snaps | ~8 | 3 | yes | does most of the work |
| Snaps: end, centre | Snaps | 2 | 3 | yes | |
| Select by a box, add, remove | drag, + and - | 2 | 3 | care | clicking doesn't select |
| Move, copy | Edit | ~6 | 4 | yes | |
| Rotate, scale | Edit | ~6 | 4 | yes | shows a moving outline |
| Mirror | Edit | ~8 | 5 | yes | |
| Move by the middle box | drag box | ~3 | 4 | yes | |
| Change a setting | Edit | 10 | 4 | yes | |
| List | Edit | ~3 | 1 | yes | |
| Delete, undo | Edit | 3 | 2 | care | the keys often failed in Wine |
| Cut and paste | Edit | ~7 | 2 | yes | only copy and paste tried |
| Break, extend | Modify | ~6 | 3 | care | boundary first |
| Offset | Modify | ~6 | 4 | yes | |
| Fillet | Modify | ~7 | 5 | yes | |
| Explode, change text | Modify | ~5 | 1 | yes | |
| Symbol from a file | Draw | ~8 | 4 | care | type the scale |
| Symbol library | File | ~6 | 5 | yes | a column of picture buttons |
| Own symbol | Save As, SYM | ~10 | 4 | yes | saved by automation |
| Layers | Options, Ctrl+Y | ~10 | 2 | yes | box opened by hand, layers made by automation |
| Zoom window, extents, page; pan | View | ~4 | 3 | yes | |
| Fit drawing to page | File | ~5 | 2 | yes | |
| Print | File | | 1 | no | asked for a file name, made no file |
| Open, save, DXF in and out | File | ~6 | 1 | yes | fills and bitmaps don't go to DXF |
| Automation (OLE) | none | | 1 | care | dimensions made this way wouldn't save |

## Only opened or read about

Adjust coordinates, zoom factor, query coordinates and grid density boxes were opened, or their prompts seen, but not used. Redefine symbol, open or close a polyline, copy bitmap to clipboard, midpoint, point, nearest, intersection, tangent and perpendicular snaps, the digitizer, scanner, plotter, Send, Run and add-on programs, and putting drawings into other programs' documents weren't tried. Nor were the ten tutorials, though I read their text.

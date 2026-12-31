# TigerCad 1.004: one of each

COUNT small drawings made in TigerCad 1.004 (Windows, TigerCad.com, 2003), each as the program's own `.tgc` and as the `.dxf` that TigerCad wrote of it. Most differ from another one in one thing: the last column names it.

- Drawn with typed coordinates (key `x`), so the numbers are exact. Lengths are drawing units, y goes up, angles are in degrees anticlockwise from east. Lines and arcs are standard thickness, continuous, plain and black unless the table says otherwise. *Arrow length* and *bullet diameter* are the drawing's settings, where it has them.
- `pictures/` has each `.tgc` opened again after the program was started afresh, zoomed to fit and then one step out. The small square is the cursor's reference point at (0,0) and not part of the drawing.
- **All of them opened again**, in the installation that made them. The program refuses drawings from another free trial; these carry the value 10962 in the header, the ones in `../` 10961. A TigerCad with a different trial says "Sorry you can't open this drawing because it was created during a TigerCad free trial different from the one you are enjoying now." For a file reader it makes no difference.
- The "exact contents" come from `new/notes/tools/tgcread.py`. Its lines, arcs and circles are the same as in TigerCad's DXF in every file here (`new/notes/tools/check.py`). The DXF has no text, dimensions, hatching or line styles, so those rest on the `.tgc`, what was typed and the pictures.

Not here: layers, colours, line widths in millimetres, fonts, symbols, splines, solid fill, groups, units and paper size, because TigerCad has none. It has no older file version and no other export. There are no prints: File > Print needs a printer installed in Windows, and there was none. A region is always one closed outline, so there is no hatching with a hole. Curves and ellipses are stored as short lines. See the drawings in `../` for Arc Tangent and a tangent to two circles.

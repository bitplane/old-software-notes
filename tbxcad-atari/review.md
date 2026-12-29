# tbxCAD 2.23 demo: what the guide rests on (29 December 2026, after the third proof pass)

## Tried to completion
Earlier: start box, Load, Zooms All/Default, New, the refused saves, Save Settings, Quit box (not confirmed), About; the line tools, Join, Trim to Corner/Intersection; Rectangle, Hexagon, circles, Fast/Closed ellipse, Bezier, Fillet; Insert Label; Angled and Horizontal dimension; Xhatch; Delete, Copy, Move, Undo; Measure point to point; Status; Show Grid; DXF converter; the guide's first drawing.
This pass, on the loaded MIXED drawing: Rotate (single), Mirror (vertical mirror line), Scale, Scale X, Scale Y, Project (with rays), Move to Layer (Yes), Break to Length, Trim to Length, Fast/Standard/3-Point/Trim Arc, Specific Location menu (opened, by Space and bar), REMOVE visible layer, CHANGE working, layer status, High-Lite, thickness, Snap ON with spacing 25, settings back after restart, Vector and Window Pan, Move and Delete Label, Vertical, Radius and Diameter dimensions.

## Left after two tries or for lack of room
Break Equally Divided and to Specific Loc (the pick did not register); Alter Label (box seen, change not made); Edit Label (prompt seen, text unchanged); Angle dimension (crash); Parallel dimension and all of Edit Dim (lost to that crash); no Specific Location entry was used; Multiple Rotation; Break Arc's result not checked; Trim to Specific Loc; Open Ellipse; Parallel Standard; other tangents; DIGITIZE copy; INSTALL/REMOVE active layer; Delete Xhatch; Purge; Display "Not Visible"; Block Load placement; colour screen.

## Seen once
Every command of this pass. In particular: which end Break to Length measures from; 3-Point Arc running anticlockwise from first to second end whatever side the third point is on; labels not mirrored, projected or scaled by X/Y; Join drawing a line between the clicked places; Load replacing a drawing without a question.

## Test files
The demo cannot save, so the wanted pairs from the program (rotated, mirrored, scaled, layer, thickness, dimensions) cannot exist. In their place: three hand-edited one-value variants of MIXED.TBX (THICK, DASHED, LAYER3) and a program-written settings pair (TBXCAD.DEF, TBXSNAP.DEF).

## For a reviewer to retry
Angle dimension and the Trim to Intersection crash (original TOS not tried, may be EmuTOS only); the list under "Left".

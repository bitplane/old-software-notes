# Inquire Design 2.05 guide: what stands behind it

## Later pass (29 Dec, Sonnet): the latest word where the sections below differ
Window 900x480 (`xdotool windowsize`) makes the whole 3D view paint; the Move/Rotate/Scale handles are tiny and dragging them works.
Checked by saved files: Scale drag, Smooth (cube collapses at the smooth end), Simplify (11532 -> 9250 triangles, minutes), COB centring,
export/import of all types. Seen on screen: Move and Rotate drags, Message History, names of toolbox buttons 16-19.
The earlier Smooth/Message History/drag failures are explained or gone. "Item 4" was taken to be Simplify or Smooth.
Open: Polymesh vertex (click did not pick it; three drags changed nothing); Undo twice; manipulation tools needing two objects;
feature line draw/edit/intersect; extrusion vertex tools; New Model/Set, Import Set/Item; milestones Open/Delete; Views, Display
items (worth a look now the view paints); pop-up menus; hand tool.

## Tried in the running program
Install, start, reminder; Insert Simple Shape; Select All; Group; Move, Rotate, Scale, Mirroring (saved files checked);
Properties colour; Duplicate, Delete, Undo, Copy/Paste; Extrusion (straight, NURBS, rotational); feature line by picking,
close, select, reverse; Save, Save As, Open, recent list, reopen after restart; Export types and Import round trips;
Milestone Manager (opened); Preferences General; Print without printer; About; all menus read off the screen.
Save/Mirroring: settled by comparing the points in the `.iv` files (4 losses, 1 control each for key and menu after Open).

## Only from the help or the program's texts
What Combine, Deform by Drawing, Interchange, Substitute, Exchange, Snap, Stretch, Extraction, Glue, Polymesh
Manipulation, Simplify and Smooth do; feature line drawing, editing, intersections, edge detection, matching; hand-tool
mouse actions; viewer and browser pop-up menus; New Model/Model Set; Advanced Selection; Color tab; Fog, Grid, Axes,
Views, Multiple Views, Parallel; milestone Open/Delete; SpaceBall buttons; the lock-file and black-border advice.

## Not working or not seen here (left out of the guide as claims)
- Manipulation tools chosen with Cube1 + Sphere1 selected showed nothing (menu and button).
- Color tab did not switch on click; Message History window not seen; Print Preview with a selection showed nothing.
- The 3D view repaints only its upper part here.

## Seen once
Hidden Line drawing; Cloud of points etc. boxes greyed per type; "plain click does not select" (not put in the guide);
extrusion preview size reading half (not in the guide).

## Check of the finished guide (write stage)
Walkthrough: insert, isometric, Select All, DXF export (`walk7.dxf` written), Save As, Exit, restart, open from the recent
list: worked in one run. Its Move and colour steps were ignored in that run (clicks had no effect, three tries); both had
worked and were checked in the saved files earlier the same day. Export, Print and Print Preview grey with nothing
selected: seen. The lock file seen as `lock`.

## A reviewer should retry
The walkthrough's Move + Enter (Enter rather than the green arrow was never confirmed by a saved file) and the Properties
colour in one run; Undo twice; one manipulation tool with suitable objects (two shapes with named feature lines);
Simplify or Smooth on a sphere; the Color tab.

## Proof pass (29 Dec, Sonnet)
Cause of the ignored clicks: Wine's full-screen input-only clip window (under xdotool) lay over everything; with GrabPointer=N it did not come back. Whether a real mouse meets it is unknown.
Walkthrough in one run: insert, isometric, Select All, Move 2 + green arrow (Enter in the X box did nothing), red, Save As, Exit, restart, Open: saved `.iv` has X moved by 2 and diffuse red. DXF was NOT written in two tries (type picked with the key `a`; Save clicked or Enter); picking `.obj` with Enter wrote a file. The guide's "click the type in the list" wording for step 7 has not been tried.
One cube, front view: all 15 of the first 15 manipulation buttons identified by their status text (`shots/proof_tools.png`); buttons 16-19 not tried. Drags on the object (Move, Rotate, Scale) changed nothing; in isometric wireframe, Move drags at 10 points changed no field. Enter accepted Move after a viewer drag. Polymesh vertex drag: not judged (first try missed the vertex, second not looked at). Smooth: slider drags; view blank 8 s after the green button, result unseen. Rotate/Scale in isometric not tried (timed out).
Color tab opens once Default Directory is a full path (seen once). Print Preview: no-printer message. Message History (Windows menu, Up, Enter): no window, one try.
Still from help only, not retried: hand-tool mouse actions, pop-up menus, Views, New Model/Set, milestones, Undo twice.

# Review notes for guide.md (BobCAD-CAM V16.0 demo), 29 December 2026

## Checked against the running program
The worked example was followed in a freshly started program (Entities 4, 8, 10, 23 as the guide says) and the listing in the
guide is the one that run produced. The program also started with
CTL3D.DLL only in C:\BOBCAD16.

Tried (this pass, besides what `explored.md` lists): scale; modify colour and style; chain, region, layer, colour
selection; deselect all; blank, unblank all; all five trim kinds; break screen, point, angle, many, divide; hatch by
region; clean circle; manual pocket (horizontal); simulate; smash text; other-distance dimension; move dimension; Move to
Z single (seen in the 3-D view, Z value not read back); auto ruled and radial surface; Setup Incremental and its output;
Renumber, Replace and Receive File boxes; Tools and Custom menus, one Custom entry inserted.

## From the help or the program's texts only
Merge, Print setup, Exit; Pick and Match Layer; Show Entity Layer, Two Entities, Area/Circumference; Point Center arc; the
four toolboxes; Line Continuous beyond its second box; Offset Connect; Cross Section, Interpolate, Skin, Ruled, Follow
Curve, Revolved, Z From Point.Y, Turn Inc Mode; Align dimensions; Shift Center, Previous/Reduce/Increase, the 3-D view
buttons other than Default and Iso; Move to Point, Single, Auto, New Zero At; Send File's fields, .CNC/.TAP; Help menu
items other than by name.

## Seen only once: a reviewer should retry
- Setup change kept after a restart (seen once, by chance).
- DXF polyline fault (one file, inch mode), DGN behaviour, IGES report.
- Hatch with Chain giving nothing (first pass).
- Break Angle (one arc, 90 degrees: 1 entity became 2). On a full circle the count stayed 1.
- Gear drawing one tooth only.
- Escape closes the "Enter Text" box but not the editor's Replace box.

## Open
- Whether the depth Z-25.4 can be set other than by editing the text (Initial position in Coordinates, or entity Z).
- No .CAD of ours exists (the demo cannot save), so `tools/cad.py` was not run again: testdata holds no drawing it reads.

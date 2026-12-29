# Review notes for guide.md (SolveSpace 2.0, 29 December 2026, Wine 11 in the box)

## Followed in the program while writing
The plate walkthrough from New to Ctrl+O after a restart: rectangle, two length dimensions, circle, diameter, extrude
(inner circle became a hole), depth dimensioned to 5, volume 11646.447 mm^3, save, Exit, reopen. Corrected from it: click
edges away from the H/V marks; drag the diameter label off the centre point; the initial depth can be large (80 mm).
Also the items listed under "Done by the writer" in explored.md, and everything marked [x] there from the first session.

## From the program's own texts only (marked *(program)* in the guide, or listed as such)
Workplane tool; periodic spline; text/arc/rectangle needing a workplane; Regenerate All; Rotate Imported 90; cut/paste
only in a workplane; Select Edge Chain; tangent needing On Point; perspective note; registry storage (strings
RecentFile_%d, ExportScale, RegSetValueExA; user.reg showed no entry under Wine, so check this); Help's URL; all the
"what to select" lists for constraints (error messages); Nearest Ortho, Center View, inches and toolbar menu items
(menu names only). "Released under the GPL" comes from programs/solvespace-2/info.json and the project's release, not
from the About box, which says "All Rights Reserved".

## Not tried
See "Open" in explored.md.

## Seen only once
Trace/step/CSV; difference solid; the plain-Bezier method; symmetric; length ratio; equal radius; lock point;
supplementary angle; snap to grid; Paste Transformed; arithmetic in the value box; the dimension label over the origin
not opening on double-click (first session, not retried).

## A reviewer should retry
1. The plain Bezier method (first session thought it impossible; here the second click was on a line's end point).
2. Symmetric with a line or workplane selected as the mirror (only the one-line form was done).
3. Lathe with "a point and a line or normal", and Step Rotating about a line.
4. Whether settings survive a restart, and where they are kept.

## Files
The EPS has no showpage (ghostscript needs `-c showpage`); SVG renders with rsvg-convert. librsvg2-bin was installed in
the running box for that and is not in tools/container/Containerfile.

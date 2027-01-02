# Restart and file checks

The save trial used a new, asymmetric two-line drawing. Each of its
three drawing files opened in a fresh Workbench and MaxonCAD session.
The two lines came back in the same orientation. A separate statistics
check showed two visible lines.

Later fixtures were made in the full release and saved through its
own requesters. The native file reader was checked against the drawings
and the corresponding legacy and DXF files. DXF can flatten groups
and curves. For that reason the object counts can differ even when the
outline looks right.

EPS, IFF and TIFF are drawing-output formats. They were checked as
files. The EPS for `angle` contains two straight paths at the expected
scale. Direct decompression found full rasters in both image files.
The raster checks concern their stored picture data.

All 39 drawing files were opened again after restarting MaxonCAD, covering
the 13 fixtures in three drawing formats. The symbol test reopened with
both instances visible and the standalone library available under its
filename. The point markers are visible in native MaxonCAD. The
legacy and DXF editions omit them.

The drawing files were compared byte for byte with the application output.
The text fields and longer printable strings were inspected for personal
identifiers, hostnames and paths. The symbol reference path fields are
empty. Only the drawings and library made for this job were collected. Workbench icons and
emulator sidecars remain in the private working folder.

Both symbol library files reopened in separate MaxonCAD launches.
The rectangle named `pad` was placed from each. Each of the thirteen
HP-GL streams has the default 1:1 plot setup and page terminator. The
thirteen plain PostScript streams match their EPS page bodies and add
`showpage`.

## Independent review

A separate reader decoded the two expected lines from the three
`angle` drawings. Both endpoints of each line agreed in millimetres.
The full release reopened all three copies in the review session.
Their drawing areas showed the same two strokes in the same orientation.

The older workshop guide covers the 2.5 demo. Its printing and drafting
tests still apply to that edition. The demo refuses drawing, DXF and
library saves and plotting. Its PostScript and image commands did
nothing in the older test. The full 2.5 release wrote and reopened
drawings in MaxonCAD 2.0, MaxonCAD 1.x and DXF. It saved a symbol
library, and its output dialogs wrote PostScript, EPS, IFF, TIFF and
HP-GL files. The full setup adds the `NOR:` assign and launches
`MaxonCAD` from the installed drawer.

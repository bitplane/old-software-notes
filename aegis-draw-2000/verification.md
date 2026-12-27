# Verification

DRAW 2000 V1.00 booted on a hidden display from the archive's
program floppy. The successful application launches used the
private writable Data volume. A cold boot followed the original
native saves. Seven native drawings were reopened and inspected.
The separate CLIP part was loaded into an empty drawing and
placed at a new location.

The reader consumed the seven new drawings, the new standalone
part, all 12 stock drawings and all 218 stock parts. The native
test data contains only the original test labels and names with
Amiga drawer paths. Workbench icon files and host emulator sidecars
were omitted. The HP-GL files were checked for expected commands
and the closing pen-lift command. All seven ILBMs were decoded to
their final scanline. The palettes, bitmap headers and trailing
padding were checked.

The first slow bitmap trial was interrupted while it was writing.
The next run used faster CPU timing and produced complete FORM
chunks. Grid visibility was turned off for the fit plots so the
HP-GL output shows the fixture geometry. The grid is present in
the blank bitmap as a separate raster check.

Physical printing and plotting remain untested.

## Expanded guide pass

The menu labels, requester text, built-in coordinate prompts and
About credits were checked against DRAW 2000 V1.00 on private
hidden displays. The disk's ReadMe only identifies the data disk.
The program has no Help menu or manual file. The guide uses the
supplied plotter profiles and saved files as primary evidence and
links contemporary reports where they describe hardware behavior.
The printed manual was unavailable.

Exact entries for Line, Rectangle, Polygon, Arc, Circle, Ellipse
and Dimension saved the expected values. The numeric Polygon
remained open without a final copy of the first vertex. Stats
reported the specified line length and angle. Array, Mirror,
Copy and Paste, Numeric, Undo, Smoothing, and the Drag it, Clone,
Sizer, Color and Eraser tools were exercised. The two identical
vertex lists in ANGLES and SMOOTH differ in their smoothing flag.
The nonuniform, rotated part in PARTFORM kept the same stock
definition. A pick on the transformed part from A0 did not decompose it. With
B0 active, double-clicking the untransformed B0 CLIP outline did
decompose the instance into two independent paths on B0. The mouse-based Rotator trials did not produce a
saved angle change. The guide describes the exact transform route
verified with Edit > Numeric.

New fixtures were reopened and inspected, including cold reopens
for PRECISION, ARRAY, MIRROR, NUMERIC, COPY, ANGLES, SMOOTH,
PARTFORM, SHEET and BREAKOUT. MOTION was saved, reopened and exported in
the same emulator session. Native output was checked with the
existing reader. Each native drawing now has a separate reopen
picture, and the standalone CLIP has a placed view. The HP 7475A
fit plots and both high- and medium-resolution ILBMs were checked.
The SHEET scale plot independently confirmed the origin offset and
the scale factor. LINE was also exported with the supplied Apple,
Mannesmann, HI and Enter Computer profiles. The earlier Epson plot
is retained.

The emulator displayed the same drawing through High, Medium and
Workbench. Zoom In changes the active view, whereas Zoom Window
opens another view of the drawing. SETGRID restored 4-by-7 grid
spacing after a restart. TINT changed swatch 3 and was loaded back
after replacing it with the stock palette. Its raw palette header
was kept as written. DRAW 2000 V1.00 also opened the workshop's
one-line DRAW Plus 2.01 fixture.

Print Window reached the Print Size requester. Full Page reached
the display-removal and scale prompts and returned to the drawing
after briefly showing Workbench. Physical printing and plotting
were unavailable.

The direct Plot command produced a DRAWPLOTDUMP byte-identical to the
SHEET fit plot written by Save As > Plot. It did not exercise a
physical device.

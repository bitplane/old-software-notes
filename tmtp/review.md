# Review notes (29 Dec 2026)

**Tried** (PyPy 2.7 + pysvg 0.2.1, unchanged code, in the sandbox): installation and the guide's walkthrough from
an empty folder with its own code blocks (install block, tests command, skirt, panel design, rsvg PDF); all
options; config files; measurement types and errors; both garments with both sample clients; all tests/
designs; the manual-frame snippet, TestGrid, custom group, DiamondM, path shortcuts; geometry claims;
the addToPath endless loop; the size loop. See explored.md.

**From the source or the package's texts only:** CPython 2.7 and Windows steps (INSTALL); the Inkscape outset
remark (README; `--verb` removal and the Path > Outset menu are general knowledge of Inkscape, not tried);
tooltip behaviour in a browser; PyPy for Windows/macOS exists (not tried); connectObjects, controlPoints,
interpolateBezierCurve, angleOfVectorP; arcs unsupported; a path must start with M.

**Worth a retry:** open an SVG in current Inkscape and a browser (scale 93.75 % follows from the SVG/CSS unit
rule and from rsvg-convert's default, not seen in Inkscape itself); --tooltips in a browser; CPython 2.7.

**No Python 3 patch was made**: PyPy 2.7 runs the code as it is. Nothing was added to the box's image.

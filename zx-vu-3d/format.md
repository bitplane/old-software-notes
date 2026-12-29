# VU-3D data file

A Spectrum tape file of type CODE: start 32812, length 12,330. It is a dump of a fixed piece of memory. Words are signed 16-bit, low byte first. Reader: `tools/vu3d.py`.

| Offset | Holds | How sure |
|--------|-------|----------|
| 0 | word: byte offset of the last vertex = (count-1)*6; then the vertices, 3 words each | checked |
| 1822 | same count word, then 3 words per vertex: values of the last Display (screen position and depth) | inferred; changes only after Display |
| 4156 | word: number of faces; each face is a word n and n words of vertex numbers (from 0) | checked |
| 6232 | a second face list, rewritten by Display | inferred |
| 8310, 10385, 11182 | working tables | not decoded |
| 12283 | word: viewing distance (Display `Z=`) | checked |
| 12288 | word: magnification x 96 | checked |
| 12292 | byte: light, 1-9 = above, centre, below (+0 left, +3 centre, +6 right) | from the BASIC listing, 3 values seen |
| 12306, 12307 | low bytes of the two ROT angles, 1024 = a full turn; high bytes at 12309, 12310 | checked for both angles |

**Vertices** are (62 - Y, X - 116, floor(Zmax/2) - 1 - Z), where X, Y are the cursor position, Z the plane and Zmax the last plane. The third was checked for Zmax 1 to 4.

A ring of vertices is stored for the first plane, for each plane where a shape changed, and for the closing plane; identical planes between are not stored.

**Faces**: the first cap when a figure is first left, the end cap at Close (missing with "top open"), and one quadrilateral per side between successive rings. See `testdata/` for the order.

Colours are not in the file (they are at 52396, outside it).

**Leftovers**: the program's tape already holds this stretch of memory, with Psion's goblet and cube in it (both sides identical). Saved straight after loading, the file equals the tape bytes (0 differences). Everything past the counts, and working tables not yet rewritten, is from that model.

# VU-3D data file

A Spectrum tape file of type CODE: start 32812, length 12,330. It is a dump of a fixed piece of memory. Words are signed 16-bit, low byte first. Reader: `tools/vu3d.py`.

| Offset | Holds | How sure |
|--------|-------|----------|
| 0 | word: byte offset of the last vertex = (count-1)*6; then the vertices, 3 words each | checked |
| 1822 | same count word, then per vertex 3 words from the last Display: two screen coordinates and the depth = distance (12283) + the vertex's third coordinate after rotation | depth checked in the unrotated view; changes only with Display |
| 4156 | word: number of faces; each face is a word n and n words of vertex numbers (from 0) | checked |
| 6232 | after Display, a copy of the face list at 4156 (count and faces) | equal in 13 displayed files |
| 8310, 10385, 11182 | working tables | not decoded |
| 12283 | word: viewing distance (Display `Z=`) | checked |
| 12288 | word: magnification x 96 | checked |
| 12292 | byte: light, 1-9 = above, centre, below (+0 left, +3 centre, +6 right) | 1 above left, 4 above centre, 7 above right, 2 centre left (default), 5 centre centre, 9 below right checked |
| 12306, 12307 | low bytes of the two ROT angles, 1024 = a full turn; high bytes at 12309, 12310 | checked for both angles |

**Vertices** are (62 - Y, X - 116, floor(Zmax/2) - 1 - Z), where X, Y are the cursor position, Z the plane and Zmax the last plane. The third was checked for Zmax 1 to 4.

A ring of vertices is stored for the first plane, for each plane where a shape changed, and for the closing plane; identical planes between are not stored.

**Faces**: the first cap when a figure is first left, the end cap at Close (missing with "top open"), and one quadrilateral per side between successive rings. See `testdata/` for the order.

Colours are not in the file (they are at 52396, outside it).

**Leftovers**: the program's tape already holds this stretch of memory, with Psion's goblet and cube in it (both sides identical). Saved straight after loading, the file equals the tape bytes (0 differences). Everything past the counts, and working tables not yet rewritten, is from that model.

## From the finer set (`testdata/fine/`)

- An empty model (Create, then Quit) has -6 as its first word, so (-6/6)+1 = 0 vertices, and face count 0. Display says `No data present`.
- Magnify and Reduce in Create and Modify change `MAG` by 0.2 a press, on a linear scale. At `MAG= .00` all the figure's vertices are one point; they are stored separately, not merged.
- Lines removed with Delete leave no trace: the file equals one drawn without them.
- The working tables at 10385 and 11182 change during Create; 8310 changes with Display. Not decoded. Byte 12269 differs between an open and a closed top.
- **A very large model overwrites the view.** 16 sides over 13 planes until `MEMORY FULL` (224 vertices, 209 faces; vertex table ends at 1346, face list at about 6272, past the 6232 copy) left 310 at 12283, 2.45 x 96 at 12288 and angles 176, 120 although Display never ran. Display then says `Out of memory`. A reader should treat the view of such a file as meaningless.

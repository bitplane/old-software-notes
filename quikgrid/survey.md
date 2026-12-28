# QuikGrid evidence for the drawing survey

The queue asked for features beyond the existing survey. The proposed
addition belongs beside the surface and measured-point entries. Evidence
and loss cases are listed in the [format notes](formats.md) and
[fixture table](../testdata/README.md).

**A surface can be a sampled height field with missing nodes.** A single
height or no height belongs to each intersection of two stored coordinate
axes. In QuikGrid, the same 5 × 5 grid has 19 defined nodes in `rise.qg`
and five in `cutoff.qg`. The remaining values are explicitly undefined,
including some inside the rectangular extent. A defined zero is a real
value, and an empty cell is not flat ground. The 3.1 10 × 10 grid has a
different mask and spacing. Keep the coordinate arrays, the height
matrix and the validity mask, with a separate optional geographic
coordinate mode. A mesh export can use two triangles for each complete
cell, as QuikGrid does. Keep the original field if possible because the
mesh omits valid but isolated nodes. Point 21 covers control nets and
point 61 covers boundary-defined surfaces. These heights are the
sampled surface itself and do not behave like control points.

**Point measurements and derived grid nodes are separate data.** This
extends points 43 and 66. The five commented measurements in `points.xyz`
and the 19 recalculated heights in `nodes.xyz` are both XYZ tables.
Only their creation history says which points are measurements. The
native grid saves the derived values and their mask; it loses the
source measurements and gridding recipe. An importer must not promote
computed heights to evidence of measurements. Associate contour curves
or a raster with the height field where the association is known.
The ordinary DXF stores contours with elevation and labels, including
display gaps at labels. QG stores the underlying heights instead.

**A raster coordinate can refer to a cell corner or a sample centre.**
This widens point 57. The 5.4 ER Mapper header places its northwest
corner half a cell west and north of the first measured grid location.
3.1's RAW header gives the original southwest sample coordinate and
writes the same north-first physical scan direction. The two versions
use different keys. Preserve the coordinate space, registration, origin
convention, sample increments and scan direction. The local WGS84
header does not place this particular test on Earth. The QG
`LatLonData` flag does give genuine angular coordinates when known.

The 5.4 help also describes colour, speed and direction grids aligned
by a locked template. They can render data independently of the shape or
produce differences and wind arrows. These are live auxiliary arrays,
not fields found in either version's QG. VRML preserves the resulting
per-face material and geometry only. An oldcad model can reuse a height
field's coordinate axes for aligned channels if another format
actually stores their values. The outline here was only overlaid
on the drawing. It is not a break line, grid boundary or trim
of the kind in point 89.

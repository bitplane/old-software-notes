# SolveSpace 2.0 .slvs

Text, one `Object.field=value` per line, after the bytes `B1 B2 B3` + `SolveSpaceREVa` on the first line. Fields of one
object are followed by `AddGroup`, `AddParam`, `AddRequest`, `AddEntity`, `AddConstraint` or `AddStyle`. Fields that are
zero or empty are left out. Handles (`h.v`) are hex; other numbers decimal; floats with 20 decimals. Units are mm.

- Group: type 5000 sketch in 3d (#references), 5001 sketch in workplane, 5100 extrude, 5101 lathe, 5200 step rotating,
  5201 step translating, 5300 import (`impFile`, `impFileRel`, `scale`). `remap={` ... `}` is a multi-line block.
- Request (what the user drew): type 100 workplane, 101 datum point, 200 line, 300 cubic, 400 circle, 500 arc, 600 TTF
  text (`str`, `font`); `construction`, `style`, `workplane.v`, `group.v`. Requests 1-3 are the XY, YZ, ZX planes.
  (301 = periodic cubic is assumed from the program's strings; we made none.)
- Param: the solver's unknowns (`val`). Entity: the solved result; points carry `actPoint.x/y/z`, normals
  `actNormal.w/vx/vy/vz`, distances `actDistance`, so a reader needs no solver.
- Constraint: type, `valA` (the dimension), `reference`, `ptA/ptB`, `entityA..D`, `comment`, `disp.offset` (label).
  Seen: 20 coincident, 30 distance, 42 point on line, 50 equal length, 70 midpoint, 80 H, 81 V, 90 diameter, 120 angle,
  121 parallel, 122 perpendicular, 123 arc-line tangent, 1000 comment, 51 length ratio (`valA` = ratio), 61 symmetric
  about the workplane's vertical axis, 130 equal radius, 200 lock point where dragged. The names come from what we did to
  make each.
- A group whose solid cuts (difference) has `Group.meshCombine=1` (union leaves it out). One-sided extrude has
  `Group.subtype=7000`, two-sided `7001`.
- A cubic with `Request.extraPoints=N` (N > 0) is a spline through N+2 points; with none it is a plain 4-point Bezier.
- Style: `h.v` (>= 0x100 custom), name, width, color, ...
- Then the solid, when there is one: `Surface`, `SCtrl`, `TrimBy`, `AddSurface`, `Curve`, `CCtrl`, `CurvePt`,
  `AddCurve` lines (and `Triangle` lines when it is a mesh).
- An import group stores the part's path (`C:\ss\extrude10.slvs` here) and also copies of its entities and surfaces.

Reader: `tools/slvs.py [-v] FILE...` (-v lists point coordinates).

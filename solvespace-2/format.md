# SolveSpace 2.0 .slvs

Text, one `Object.field=value` per line, after the bytes `B1 B2 B3` + `SolveSpaceREVa` on the first line. Fields of one
object are followed by `AddGroup`, `AddParam`, `AddRequest`, `AddEntity`, `AddConstraint` or `AddStyle`. Fields that are
zero or empty are left out. Handles (`h.v`) are hex; other numbers decimal; floats with 20 decimals. Units are mm.

- Group: type 5000 sketch in 3d (#references), 5001 sketch in workplane, 5100 extrude, 5101 lathe, 5200 step rotating,
  5201 step translating, 5300 import (`impFile`, `impFileRel`, `scale`). `remap={` ... `}` is a multi-line block.
- Request (what the user drew): type 100 workplane, 101 datum point, 200 line, 300 cubic, 400 circle, 500 arc, 600 TTF
  text (`str`, `font`); `construction`, `style`, `workplane.v`, `group.v`. Requests 1-3 are the XY, YZ, ZX planes.
  (301 = closed spline, see below.)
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
  Type 301 is a closed (periodic) spline: confirmed, made by clicking the first point again (4 points, `extraPoints=4`).
- Style: `h.v` (>= 0x100 custom), name, width, color, ...
- Then the solid, when there is one: `Surface`, `SCtrl`, `TrimBy`, `AddSurface`, `Curve`, `CCtrl`, `CurvePt`,
  `AddCurve` lines (and `Triangle` lines when it is a mesh).
- An import group stores the part's path (`C:\ss\extrude10.slvs` here) and also copies of its entities and surfaces.

Reader: `tools/slvs.py [-v] FILE...` (-v lists point coordinates).

## From the fine set (testdata/fine, 1 January 2027)

- Strings (`str`, `comment`) are Windows-1252 bytes, not UTF-8, and hold at most 63 characters (longer is cut without a
  word). An empty `str` is left out; such a text is drawn as a box.
- More constraint types: 32 point-line distance, 34 distance along a line (both `valA` signed), 54 equal angle, 55 line
  length = arc length, 62 symmetric top-bottom, 63 symmetric about a line. `other=1` on 120: the supplementary angle.
  `reference=1`: reference. `disp.offset.x/y`: a label dragged away.
- A group's own unknowns are the Params with `h.v` = 0x80000000 | group << 16 | n. Extrude: the vector in n = 0..2 is
  HALF the depth of a one-sided solid (far face = 2 x vector; two-sided runs from -vector to +vector). Step translating:
  copy k (0 = the original) is at 2k x vector; two-sided at (2k - (copies-1)) x vector. Step rotating: n = 3 is an angle,
  copy k is turned by 4k x that angle, about the axis in n = 4..6. `valA` = number of copies. Import: n = 0..2 position,
  n = 3..6 quaternion w, x, y, z (key 9 gives w = z = 0.707); `Group.scale` (negative mirrors).
- `Group.meshCombine`: left out union, 1 difference, 2 assemble. `suppress=1`, `visible=0`, `relaxConstraints=1`,
  `color`. `forceToMesh=1` adds `Triangle face colour x y z x y z x y z` lines.
- Style: `color` and `fillColor` are 00BBGGRR; `widthAs=1` = mm (else pixels); `textHeight`; `textAngle`; `textOrigin`
  bits 1 left, 2 right, 4 bottom, 8 top (left out = centred); `visible=0` also shows as `Entity.actVisible=0`;
  `exportable=0`.
- View > Dimensions in Inches is not stored: the same drawing saves byte for byte the same.
- Deleted objects leave nothing in the file.

## More, from files made by a program and opened in 2.0

- Only the Groups, Params, Requests, Constraints and Styles matter when a file is opened: the entities, curves and
  surfaces are worked out again. They have to be there for other readers, and for importing into another drawing.
- It saves a file made like this byte for byte if: numbers have 17 figures and then zeros up to 20 decimals
  (`76.19999999999998900000`), `Group.scale=1.0...` is in every group, records are in the order of their handles (so what a
  group makes, 0x8..., comes last), and `actVisible` is 0 for the workplane of every group but the active one.
- A filled style only fills if nothing else in its group is in the way of its contour. Two lines in the same place, in
  different styles, stop it, with a red message. In a group of its own it fills.
- Lines without a style are white in the last group and brown in the others.
- 150 loose lines in 3D in one group (900 unknowns) still solve; more than that wasn't tried. The comment's `disp.style` and a style's `textOrigin` are hex.
- A curve through points (`extraPoints`) is the smooth one: with the on-curve points P and the first and last slopes
  3(C1-P0) and 3(Pn-C2), the slopes S between satisfy S[i-1]+4S[i]+S[i+1] = 3(P[i+1]-P[i-1]), and each piece has its control
  points a third of the slope from its ends. Within 0.002 mm of the SVG export.
- A hidden last group still shows its solid.

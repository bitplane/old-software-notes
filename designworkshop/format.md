# DesignWorkshop `.dw`: additions

Additions to what is known from the drawings in `programs/designworkshop/testdata` (notes in `../../format.md`, reader
`../../notes/tools/dwread.py`). Written for DesignWorkshop Lite 1.8 for Windows.

## What had no drawing before this round (written before drawing)

Open questions of the format:
1. Character set: no drawing has a letter outside ASCII.
2. `UVW:` only seen for turning round the upright axis. South and east planes?
3. Saved views: no axonometric or cut view. `ScriptView:` not understood.
4. `Polyhedron:` never produced. A block cut twice, in two directions?
5. `SectionPoint:` never moved.
6. `faces:` of an opening: only south/north walls and a slab. East/west walls?

Kinds of object missing: a flat shape in a vertical plane and the solid pulled out of it sideways, a new or renamed phase.

Settings missing: circle faceting other than 16, feet-and-inches and other units, ground hidden, grid, snap, latitude, a pure colour.
No line types: the program has none that we saw.

## Settled by the drawings in `../testdata`

Read with `tools/dwread.py` (the earlier reader with one fix, below); all 26 `.dw` files read to the last line. The 3D
DXF files agree: inches, y negated. The positions below are lines inside the text; a `.dw` has no byte offsets worth giving.

### Character set: Mac Roman, also from Windows (`name.dw`, the `Name:` line of the object)
Lines end with CR LF, but é is byte `8E`, ü `9F` and ° `A1`, as in Mac Roman, not cp1252. ½, which Mac Roman hasn't
got, is byte `DA` (in Mac Roman that's `⁄`), and the program shows ½ again after reopening. So it has its own table,
which differs from Mac Roman at least there. Only these four were tried. The old `dwread.py` read CR LF files as
cp1252, which was wrong; the copy here uses `mac_roman`.

### `UVW:` (after `numOpenings:`, nine numbers = three directions U, V, W)
With x', y', z' for where the object's own east, south and up edges now point:

| Turned in | U | V | W (the axis) | 30 degrees gives | File |
|---|---|---|---|---|---|
| plan | x' | y' | z' | `0.866025 0.5 0  -0.5 0.866025 0  0 0 1` | earlier `06-cuts` |
| facing south | z' | x' | y' | `0.5 0 0.866025  0.866025 0 -0.5  0 1 0` | `rot-s` |
| facing east | y' | z' | x' | `0 0.866025 0.5  0 -0.5 0.866025  1 0 0` | `rot-e` |

The order is cyclic and the third is always the axis turned about. A positive angle is a right-handed turn about +x, +y
or +z in the file's numbers. With a typed angle, the block turned about its edge through the first corner (the
north-west bottom one stayed). Two turns in different planes on one object weren't tried.

### `Cube:` doesn't promise eight corners, and `Polyhedron:` exists
- A cut piece with three sides in plan is written `Cube:` with `numVerts: 6`, `numEdges: 9`, `numFaces: 5` (`corner`).
- A piece with five sides in plan is `Polyhedron:` with 10, 15 and 7 (`corner`). Its lines are laid out as a `Cube:`'s.
- A sloping cut through that piece gave two `Polyhedron:` of 10 corners each (`poly`).
- Pieces with eight corners that aren't rectangular stay `Cube:` (`trim2`).
- After a cut, the corners aren't in a new block's order. Use the face lists.

### Openings: `faces: a b`
Numbers of faces, counted from 0, in a drawn block's order: 0 bottom, 1 west, 2 south, 3 east, 4 north, 5 top. `a` is
the face drawn on. The first half of the opening's corners lie in `a`, the second half in `b`. `open-e` has `faces: 3 1`
(the earlier south windows have `2 4`).

### Upright shapes (`vrect`, `vpull`)
A rectangle drawn facing east is a `Polyline:` with all x equal. Pulled sideways it's an `Extrusion:`: corners 1 to n are
the drawn face and n+1 to 2n the pulled one, here 10 further east. An extrusion needn't go up.

### Header lines
- `LengthUnits:` and what the numbers are in:

| Written | Numbers in | 10 feet is |
|---|---|---|
| `Feet.3` | feet | `10` |
| `Feet Inches.2`, `Feet Inches/32` | **decimal feet** | `10` |
| `Inches.2`, `Inches/32` | inches | `120` |
| `Miles.3` | miles | `0.00189394` |
| `Kilometers.3` | km | `0.003048` |
| `Meters.3` | m | `3.048` |
| `Centimeters.1` | cm | `304.8` |
| `Millimeters.0` | mm | `3048` |

  `.N` is decimals shown, `/N` the smallest fraction of an inch. The unit name can contain a space. Small values come
  in exponent form, such as `SnapGridSpacing: 9.4696969697e-005` (`mile`).
- A change of unit also converts `BackgroundGridSizeAndSpacing`, `SectionPoint`, `SnapGridSpacing`,
  `SnapToHandleDistance`, `WallifyThickness` and `ViewMoveFactor`.
- `SectionPoint:` is where the three cut planes cross (`section`).
- `CircleFaceting:` 8 gives a circle of 8 corners (`facet8`).
- `ObjectColor:` is the current colour. It stayed into new drawings made later in the same session. The usual pale one
  was `65535 64000 56000` here; the earlier drawings have `65535 64250 56026`. We don't know why they differ.

### Phases and views
- A new phase is added at the end: `numPhases: 23`, then `Phase: Untitled` and `23  1  1` (`newphase`).
- `ViewType: Axonometric` (`views`). Its eye and look points are the same as the perspective view's, and `ScriptView:`
  is 1 in both. The view saved with the cut switched on has no line about it, but the cut planes didn't go through the
  block, so that isn't settled.

## Still open
Version 2 and Macintosh files, other non-ASCII letters, `ScriptView:`, whether a view stores the cut, two turns on one
object, openings in a `Polyhedron:`, working orientations, sun studies, backgrounds.

Settings on the list above that still have no drawing: the ground hidden, latitude and sun, grid and snap spacing changed
on their own, renaming a phase.

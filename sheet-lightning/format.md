# Sheet Lightning designs (RevCAD, 1990 to 2000)

Sheet Lightning 3.60 by RevCAD of Nottinghamshire is a DOS program for sheet metal. Pipes, cones, ducts and adapters are placed in a room in 3D and joined, and the program unfolds each into a flat pattern. This describes its designs (`.GRD`), its groups (`.GRP`) and lists of sizes (`.PAR`), the rules for turning a design into a shape and a pattern, and what it writes as DXF, HP-GL and text.

**A design is a recipe.** It has the axis, the diameters and the seam of each piece, and says which piece is joined to which. The cut between two pieces and the flat patterns are never stored. The program works them out when asked, and so must a reader.

Everything here comes from our own designs, the way they changed, and what the program exported. The program wasn't taken apart. Each statement is marked:

- **checked (FILES)**: two or more of our files differ in just this, or the program's export shows the same value
- **seen**: always so in our files and in the maker's samples, but not varied
- **guess**

`tools/sheetlightning.py` reads all our designs and the maker's 94 samples, of versions 1.10 to 3.54, to the last line, and complains about anything it doesn't expect. Our files are in `drawings/`, and `drawings/list.md` says what each contains.

We opened all 37 of our designs again after a restart and saved each under a new name. Nothing changed in them but the state of cut pieces. The wires that the reader draws were compared with the program's screen, dot by dot: 99.2 to 100% of the program's red dots are there, within one dot. The reader draws a few more, since the program leaves out the lines on the far side.

## Where the program comes from

| File | sha256 |
|---|---|
| [sheet360.zip](https://discmaster.textfiles.com/browse/10267/CICA%2032%20For%20Windows%20CD-ROM%20%28Walnut%20Creek%29%20%28August%202000%29%20%28Disc%204%29.iso/disc4/cad/sheet360.zip) | `77fd21ce2eb2052c07f9e5e06bd6bea24d5264ef4e6372e8b4c5d7c9e531ca90` |

## The basics

- **Text file.** One value to a line, and lines end with CR LF. *checked (all)*
- **Numbers.** Real numbers look like ` 1.50000000000000E+0002`, whole numbers like `12`. A line with only `*` is an unused place. An empty line is an empty name, an unused place or the end of a piece. *seen*
- **Lengths** have no unit. The number typed is the number stored. The DXF has the same numbers, and in HP-GL one is 40 steps, so 1 mm. *checked (TEE1 with its DXF and HP-GL)*
- **Positions** are x, y, z in the room, z up. A design may stick out of the room. *checked (PIPEZ, PIPEY)*
- **Angles** are in radians. *checked (SEAM40)*
- **Sheet thickness, seams and allowances** aren't there. The manual only says that the root radius of a rectangle helps with folds in thicker sheet. Sizes are those of a sheet without thickness.
- **Order of drawing** is the order of the pieces. *seen*

**Recognising it.** The first line is `GRD`, also in a `.GRP`. The second is the version, such as ` 3.60000000000000E+0000`.

## The file

| Lines | Meaning | |
|---|---|---|
| 1 | `GRD` | seen |
| 1 | version of the program that saved it | seen |
| 3 | size of the room in x, y, z | checked (CAN, a room of 220 x 300 x 160) |
| 1 | number of pieces, n | checked (EMPTY, PIPEZ, TEE1, LOBST) |
| | n pieces, see below | |
| 5 for each piece | its state, and four `*` | |
| 8 | `*` | seen |
| 1 | number of things on the sheet | checked (SHEET1, SHEET2) |
| 20 for each | see "The sheet" | |

The file ends there.

State of a piece: 1 only a construction line *checked (CONSTR)*, 2 shown as an outline, 3 not known, in samples only, 4 cut or worked out *checked (TEE1 against TEE1C)*. After a design is opened and saved again, 4 has become 2. A reader only needs the 1.

## A piece

| Lines | Meaning | |
|---|---|---|
| 1 | number of the piece. Joints refer to it | checked (TEE1) |
| 1 | name, or empty | checked (NAMES) |
| 1 | kind, see below | checked |
| 2 | diameter at end 1 and at end 2 | checked (PIPEZ, CONE1) |
| 1 | sides: 0 for round, the number of sides for a regular one, 8 for pieces with four corners | checked (REG6, REGT, RECT1) |
| 1 | angle of the seam | checked (SEAM40) |
| 3 | P1, the centre of end 1 | checked (PIPEZ) |
| 3 | P2, the end of the axis | checked (PIPEZ, OBL1) |
| 3 | P3, the centre of end 2. The same as P2 unless the piece is oblique | checked (OBL0 to OBL2) |
| 1 | three numbers with spaces: 0, two pi, and the step round the curve, normally pi/12 or 15 degrees | checked (INC5) |
| 3 | colours. The first goes 4, 3, 2, 14, 15 from piece to piece. The second is 1 or 0. The third is 4 | seen, not varied |
| 1 | 1 if the piece has corners, see below | checked (RECT1) |
| 1 | 0. 1 in a few samples | not known |
| 1 | 1 if it's oblique | checked (OBL1) |
| 8 | `*` | seen |
| 26 | corners, only if the first of those three was 1 | |
| 7 | matching, only from version 2.30 on | |
| | three lists of joints | |
| 1 | empty | seen |

| Kind | Piece | |
|---|---|---|
| 1 | pipe or cone, round | checked (PIPEZ, CONE1) |
| 2 | cone. Only in the maker's samples, and read in the same way. Our cones have 1 | seen |
| 3 | regular, with any number of sides | checked (REG6, REGT) |
| 5 | rectangular | checked (RECT1, RECT2) |
| 6 | adapter, such as square to round, or a rectangle with round corners | checked (SQRD, ADAP2) |
| 8 | oval | checked (OVAL1, OV2) |
| 9 | rectangular with a root radius, for folding | checked (ROOT1) |

4 and 7 never turned up. The kind doesn't change how the shape is worked out. Diameters, sides and corners do that.

**Oblique.** P1 to P2 is the perpendicular, and the ends are at right angles to it. End 2 is shifted sideways, to P3. P2 to P3 is always at right angles to P1 to P2. *checked (OBL1, OBL2)*

### Corners

Pieces with four corners are described by circles. The diameter D of an end is the size over the corners.

| Lines | Meaning | |
|---|---|---|
| 1 | `4` | seen |
| 2 | empty. In versions 1.x a radius for each end, and then the next two lines are `*` | seen in samples |
| 2 | roundness of end 1 and end 2: diameter of the corner divided by D | checked (RECT1 0, ADAP2, OV2, SQRD) |
| 2 | `*` | seen |
| 5 x 8 | for the corners -1, 1, 2, 3 and 4: angle at end 1, angle at end 2, 1, 1, four `*` | checked (RECT1, RECT2) |

For an end that is w wide and h high between the centres of its corners, with corners of diameter d:

- D = √(w² + h²) + d
- roundness = d / D
- a = atan(w / h), and the five angles are -a, a, π - a, π + a, 2π - a

So the whole size is w + d by h + d. The other way round, the centres are (D - d)/2 from the axis at these angles. A round end has roundness 1, and all its angles are 0. A sharp rectangle has roundness 0. An oval of 280 by 100 has D 280, roundness 0.357 and angles of 90 degrees. *checked (RECT1, RECT2, OVAL1, OV2, ADAP2, SQRD, ROOT1)*

### Matching

| Number | Meaning | |
|---|---|---|
| 1, 2 | the piece that end 1 and end 2 were matched to in size, or 0 | checked (MATCHT, TEE1C) |
| 3 | 0 | seen |
| 4 | 1 when it grew, so both diameters were changed. Otherwise 2, also for a taper, where only one was | checked (MATCHG against MATCHT) |
| 5 to 7 | 0, 1, 1 | seen |

The new diameter is already in the piece, so a reader can skip this. A pipe that is matched to the end of a cone at a bend gets the diameter of the sphere that both touch: the cone's diameter times the cosine of half its opening angle. The cone from 150 to 100 over 600 gives 100 · cos(atan(25/600)) = 99.9133. *checked (MATCHT, and MATCHG with 99.8104)*

### Joints

Three lists: first joints on the side of the piece, then at end 1, then at end 2. Each has a line with the number of joints, and 9 lines for each joint:

| Lines | Meaning | |
|---|---|---|
| 1 | kind: 2 two pieces cross each other, 3 end to end, 4 this end stands on the side of the other, 5 the other one stands on the side of this one | 3 to 5 checked (BEND1, TEE1), 2 only seen in samples |
| 1 | number of the other piece | checked (TEE1, LOBST) |
| 1 | where on the other: 0 side, 1 or 2 its end | checked (TEE1, BEND1) |
| 1 | how far along this piece, from 0 at P1 to 1 at P2 | checked (TEE1 0.6667) |
| 1 | 0 | seen |
| 4 | `*` | seen |

Each joint is in both pieces. An angle or an offset isn't written down as a number, only the positions of the axes are: in `TEEOFF` the axes pass each other at a distance of 20. *checked (TEE60, BND45, TEEOFF)*

Don't use the distance along the piece for anything. After a size was changed among the parameters it kept its old value, while P1 to P3 were right. *checked (TEE1P)*

A bend made of segments is stored as ordinary pipes joined end to end. Nothing says that they belong together or which radius they had. *checked (LOBST)*

## The sheet

The patterns themselves aren't stored, only where they were put:

| Number | Meaning | |
|---|---|---|
| 1 | piece, or 0 for a view of the whole design | checked (SHEET2) |
| 2 | 1, or 2 in a few samples. Probably a part, for patterns that come in more than one | guess |
| 3, 4 | x, y of the upper left corner of the pattern, from the upper left corner of the sheet, y down | checked (SHEET2 with its DXF) |
| 5 | turn round that corner, anticlockwise | checked (SHEET2) |
| 6 | 1 a pattern, 2 a view of the wires | checked (SHEET2) |
| 7 | 3, 4 or 5 for a pattern and 0 for a view | not known |
| 8, 9 | leftovers, such as 2.1E-279 | seen |
| 10 | scale. 1 for patterns | seen |
| 11, 12 | leftovers | seen |

Eight `*` follow each.

## From the design to the shape

This gives the points of the program's own 3D DXF to within 0.0005, which is its rounding. *checked (PIPEZ, PIPEUP, CONE1, SEAM40, REG6, REGT, RECT1, RECT2, OVAL1, ADAP2, ROOT1, SQRD: all points and all lines)*

**Directions.** a is the direction from P1 to P2. *up* is z, made perpendicular to a. An upright piece counts as leaning a little towards +x, so its *up* is -x if it points up and +x if it points down. *side* = up × a, which is on the left when looking along a.

A point of an end at angle t and radius r is at: centre + r · cos t · up + r · sin t · side. The centre is P1 or P3.

**Round.** Rulings are at t = seam, seam + step, seam + 2 · step and so on, at r = D/2. The step makes real corners: with 15 degrees a pipe has 24 sides in the 3D export.

**Regular.** D is the size over the corners, and a flat side is on top. Its middle is at t = seam. Each side is divided by angle, every step from its first corner.

**With corners.** Starting from the middle of the top, a quarter of the outline is:

1. half the flat, divided at tan(j · step) of its half length
2. the corner, divided into equal angles of one step
3. half the next flat, divided in the same way from its middle

Point n of end 1 belongs to point n of end 2. At a sharp corner all points of the arc are the same. At a round end all points of a flat are the same, so half the surface from square to round is flat triangles, and the other half is parts of cones. Only the seam and the lines at corners are drawn.

**Joints.** Each piece is cut by the whole surface of the other, along its rulings:

- **End to end:** the ruling is cut where it meets the other surface. For pipes of one diameter that's the plane that halves the angle. For cones, take the crossing that is nearest to that plane.
- **On the side:** the ruling of the branch is cut where it meets the main one, on the near side. The main one gets a hole wherever its rulings pass through the branch.
- After `Cut_Wire_Model` or `Cut_3D_Model` the program also adds the points of the branch to the hole and the other way round. Before that it uses only the rulings of the piece itself, and a hole for a thinner branch comes out with its two ends chopped off.

*checked (TEE1, TEE60, TEE90, TEEOFF2, BEND1, BND45, MATCHT, CAN, all through their patterns)*

## The flat pattern

Seen from outside, end 1 at the top, seam at both sides, with angles running to the right. x is right and y is up, and the first pattern starts at 0,0 and goes down. With `In/OutSide` on In it is the mirror image. *checked (TEEOFF2 both ways)*

**Pipe:** a point at angle t from the seam and distance s along the pipe goes to

- x = D/2 · t
- y = -s

The width is π · D of the true circle, not the 24 chords. A pipe of 150 is 471.239 wide. *checked (TEE1, TEE60, TEE90, TEEOFF2, BEND1, BND45: every corner agrees to 0.00001)*

Pipe of radius r, seam and angles as above:

- **cut at an angle** (a bend that turns by δ): the edge moves by r · tan(δ/2) · cos(t - t₀), t₀ being the outside of the bend. For 45 degrees and radius 75 that's up to 31.066. For 135 degrees, as in `BND45`, 181.066.
- **branch** of radius r on a pipe of radius R, at angle α between the axes: from the crossing of the axes to the edge it is (√(R² - r² cos² t) + r · sin t · cos α) / sin α, where t = 0 and t = 180 are the two sides of the branch.

**Cone:** with L the length of the axis, S = √(L² + (D2/2 - D1/2)²) the length of the slope and Δ = |D2 - D1|/2:

- it's part of a ring with the radii D1/2 · S/Δ and D2/2 · S/Δ
- its angle is 2π · Δ/S

End 1 is at the top here too, and the pattern is symmetrical left and right before any cut. If the cone gets wider, the centre of the ring is above it and both arcs sag down. If it gets narrower, the centre is below.

By hand for `CONE1`, 150 to 300 over 600: S = 604.669, the radii are 604.669 and 1209.339, and the angle is 44.653 degrees. The arcs are 471.239 and 942.478, which is π · 150 and π · 300. *checked (CONE1, MATCHT, CAN: every corner to 0.0001)*

**With corners:** neighbouring rulings are laid out as triangles. A step round a corner counts as a piece of arc, not as a chord. *checked (RECT1, RECT2, OVAL1, ADAP2 to 0.0001. SQRD is off by 0.027 on 638, and we don't know why)*

**Edges that meet** are equally long. In `TEE1` the edge of the branch and that of the hole are both 572.517, in `TEE60` both 616.814. With a thinner branch they differ a little, since the points are joined by straight lines: 290.268 and 289.744 in `TEE90`, after a cut. In `CAN` they're 73.612 and 73.531.

## GRP and PAR

A **`.GRP`** has the same layout. The room is shrunk to fit the design. It opens in the designer too. *checked (TEE1 as both)*

A **`.PAR`** belongs to the group of the same name. It's text, and says which sizes are shown for changing:

    Title:Branch pipe

    Group:ELEMENT Element:2
    Field:Diameter
    Field:Length

- `Group:ELEMENT Element:n` for the sizes of a piece, `Group:RELATIVE Element:n Element:m` for those between two that are joined.
- `Field:` has only the name of the size. The values come from the `.GRP`. *checked (TEE1P, TEE2P)*
- Names in our files are Diameter, Diameter-1, Diameter-2, Length, Relation, Offset, Distance1, Distance2, Nearest C1, Nearest C2 and some for the angles and the oblique shift.

There are no formulas or links between sizes. When a size is changed the group is saved with new diameters and positions, as if it had been drawn that way. *checked (TEE1, TEE1P, TEEOFF2)*

## What it writes

| File | What is in it | Units | |
|---|---|---|---|
| 3D DXF after `Cut_Wire_Model` | `LINE` in 3D, layer L3 | as designed | checked |
| 3D DXF after `Cut_3D_Model` | `3DFACE` and `LINE`, layer L3 | as designed | checked (CAN) |
| pattern DXF | outline as `POLYLINE` on L0, holes on L1, fold and ruling lines as `LINE` on L2. One pattern below the other, with a gap of a tenth of the height of the one above | as designed | checked |
| pattern HP-GL | the same outlines | 40 steps to 1 | checked (TEE1, CAN) |
| sheet DXF | patterns on L0 and L2, views of wires on L3, y down from the top as negative numbers | as designed | checked (SHEET2) |
| sheet HP-GL | the same | 40 steps to 1 | checked (SHEET2) |
| sheet as text | the axis of each piece, points of the outline (`PLATE`), `RAD_LINE`, `SEAM_LINE` | rounded to whole numbers | seen (SHEET2) |

The free program refuses all of these for more than two pieces, or for an oblique piece. For the oblique one it left a file with nothing in it.

## Compared with others

- **MetalMan** stores the flat sheet, with its thickness, the bends and the tools. Sheet Lightning stores the finished shape in space and neither the flat sheet nor a thickness.
- **SURFCAM and Varkon** keep a recipe beside the shape that came out of it. Here the recipe is all there is. A reader that can't work out where two pipes meet can only show them running through each other, which is what the program shows too until it's told to cut.

## Not worked out

- The second and third colour, the second flag, and state 3
- Two crossing pieces (joint kind 2) and matching of pieces with corners: seen in samples, not made by us
- The seven numbers that follow the angles in a thing on the sheet, apart from the scale
- The radius in the corners of version 1.x: whether it means the same as the roundness
- The 0.027 in the pattern of `SQRD`
- Patterns of oblique pieces, since the free program doesn't export them

# Imagine object files (.iob), as far as our files show

IFF, big-endian. `FORM <len> TDDD` holding `OBJ ` chunks. Odd-length chunks are padded to even (IFF rule).
Reader: `tools/tddd.py FILE...` (lists chunks, decodes geometry). Numbers called "fix" are signed 32-bit 16.16 fixed point.

    FORM TDDD
      OBJ                 container
        DESC              container: one object
          NAME  18        name, NUL padded ("TUBE" for a tube primitive)
          SHP2  4         00 02 00 00 in all of ours (shape/lamp words; meaning not tested)
          POSI  12        3 fix: axis position
          AXIS  36        9 fix: X, Y, Z axis vectors
          SIZE  12        3 fix: axis size (50, 50, 100 for the box)
          BBOX  24        6 fix: min X,Y,Z then max X,Y,Z of the points, measured from POSI along the object's AXIS
          PNTS  2+12n     u16 count, n x 3 fix. World coordinates (they move with POSI)
          EDGE  2+4n      u16 count, n x (u16 point, u16 point)
          FACE  2+6n      u16 count, n x 3 u16 EDGE indices (not point indices)
          COLR  4         00 RR GG BB
          REFL  4         as COLR
          TRAN  4         as COLR
          SPC1  4         as COLR (specular)
          CLST  2+3f      u16 face count, f x RGB: colour per face
          RLST  2+3f      reflect per face
          TLST  2+3f      filter per face
          PRP2  8         surface settings, one byte each (below)
        TOBJ  0           ends the object

- A loose line is just two points and an edge with no face.
- `SHP2` first word: 2 = ordinary object (mesh, lone axis, path), 0 = perfect (mathematical) sphere from Object > Add > Sphere,
  5 = ground from Object > Add > Ground. The perfect sphere and the ground have no PNTS/EDGE/FACE at all.
- **Groups:** `DESC`(parent) `DESC`(child) `TOBJ` `TOBJ`, all in one `OBJ `. `TOBJ` closes the latest open `DESC`.
  Slice writes a parent `PARTS` (no geometry) with children `PART.1`, `PART.2`, ...
- **Join** gives one DESC holding both point lists (10+20=30 points, 24+54=78 edges, 16+36=52 faces), named after one of them.
- **Attributes:** `NAME` is the requester's "Obj Name"; `COLR`, `REFL` are `00 RR GG BB` (255,0,0 -> 00ff0000; 100 -> 00646464).
- Texture chunk `TXT4`: see "Finer set" below.
- `PTH2` (138 bytes in our Open Path and Closed Path, which differ inside it): holds the path's knots (100 = 00640000 appears); not decoded.
- Transformation: Rotate Z=30 changes `AXIS` to (0.866,0.5,0)(-0.5,0.866,0)(0,0,1) and the points; Scale (2,1,0.5) on a
  50,50,100 box gives `SIZE` 100,50,50; Translate moves `POSI` and the points. Points are always world coordinates.
- DXF import names the object after an entity type (`3DFACE`, or `LINE` when 2D data was taken too); its `PRP2` is 8 zero bytes (ours otherwise end 01 00).
- Not decoded: brushes, states.

## Finer set (`testdata/fine`, 50 .iob, each one change; offsets are from the start of the chunk's data)

**Order of chunks in a DESC:** NAME, SHP2, POSI, AXIS, SIZE, BBOX, [INT1], [PNTS, EDGE, EFLG, FACE, FGR3], COLR, REFL, TRAN,
SPC1, [CLST, RLST, TLST], [TXT4...], [FOGL], PRP2. Bracketed chunks appear only when needed (check the file for the exact
place of FOGL and TXT4).

- `NAME`: 18 bytes; the program keeps at most 17 characters. An emptied name is 18 zeros.
- `SHP2`: u16 shape (2 mesh, axis or path; 0 perfect sphere; 5 ground), u16 lamp (1 when Attributes > Light is ticked).
- `INT1` (12 bytes, only on a light): `00ff0000 00000000 00ff0000` with the settings as offered. Meaning of the three not tested.
- `PRP2`: +0 Brightness, +1 Hardness, +2 Roughness, +3 Shininess (all 0-255), +4 (index of refraction - 1) x 100,
  +5 draw mode (0 full, 1 Bounding Box, 2 Quick Edges), +6 Phong (1 on), +7 zero in ours.
- `FOGL` (4 bytes): fog length, fix. Absent when 0.
- `EFLG`: u16 number of edges, one byte per edge, 0x8f after Make Sharp Edges; padded to even. Absent without sharp edges.
- `FGR3` (face subgroup): u16 number of faces, name (18 bytes), that many u16 face numbers (indices into FACE), then 8 bytes
  (`00000000 000a0000` in our one example, not decoded).
- `CLST` after Randomize Face Clrs holds a different RGB for every face while `COLR` stays white.
- `TXT4`: +0 u16 0; +2 texture axis position (3 fix); +14 axis vectors (9 fix); +50 axis size (3 fix); +62 the 16 parameters
  (16 fix; Checks: size, then colour R, G, B of the second squares, ...); +126 16 bytes of per-parameter flags, then zeros;
  +178 label (18 bytes, "Checks Texture"); +196 Mix/Morph value (fix); +200 u8 length of the path; +201 the path
  (`SYS:Imagine/textures/Checks`: a full path with the volume name of the machine that saved it). With two textures there are
  two TXT4 chunks, and the one added last came first.
- **Groups:** a child is a DESC inside its parent's DESC ... TOBJ, to any depth. Adding an object to a group appends a child.
  A second object of the same name in a group is renamed `PLANE.1`.
- **One object per file unless grouped.** Saving with two ungrouped objects picked asks `Overwrite existing file ?` for the
  second; answering Yes leaves only one of them in the file.
- **Load and save again is not byte-exact:** coordinates that are a whole number can move by 1/65536 (y = 00000001 became
  00000002 in every resave of the base plane).

## DXF as written by Imagine (CR/LF text, only an ENTITIES section)
"3D Face": one 3DFACE per triangle, the fourth corner repeating the third. "PolyFace Mesh": POLYLINE (70 = 64) with VERTEX
records (70 = 192 for points, 128 for faces) and SEQEND. Layer is `0`, the object name, or the name typed; group code 62 only
if colour numbers were asked for, and it is the number typed (or counted up per object), not the object's colour.
Coordinates carry the 16.16 fraction (-49.999985 for a point at -50). The Save DXF options stay set until the program ends.

## Forms, cycles, staging, animation

IFF, big-endian, odd chunks padded.

### Forms (`*.form`)
An object file (FORM TDDD / OBJ / DESC ... TOBJ) with no PNTS/EDGE/FACE: the shape is in a `FOR2` chunk after BBOX (394 bytes for 8 points,
5 slices; 516 after one added point and one more key cross section). It starts `0008 0005 0061`: points, slices, flags (guess; 0x61 not
decoded). CLST/RLST/TLST hold one entry per face.

### Cycles (`*.cyc`)
FORM TDDD; the group is nested DESC / DESC / TOBJ / TOBJ. Every DESC has `ANID` chunks of 64 bytes, one per key cell (1 after
converting, 2 after Make Key at cell 4), then BBOX. ANID fields not decoded. A converted object keeps PNTS/EDGE/FACE.

### Staging (`project.imp/staging`)
FORM ISTG: `MAXF` (2 bytes, highest frame), `LOOP` (2 bytes, 0000 or 0001 = Looping), then one `SOBJ` per row of the Action editor, in order
CAMERA, GLOBALS, then the objects and lights. Object files are referred to by path (`Results:box.iob`).

### ANIM
Standard FORM ANIM of ILBMs, delta mode 5, one CMAP per frame.

### Chunks of staging-4frames-move
    FORM 1300 ISTG
      MAXF 2 0004
      LOOP 2 0000
      SOBJ 148
        NAME 18
        STGF 2 0000
        LYR0 2 0000
        POS2 26
        ALN2 26
        OSZ2 26
      SOBJ 440
        NAME 18
        STGF 2 0000
        LYR0 2 0000
        GLB3 352
        OSZ2 26
      SOBJ 212
        NAME 18
        STGF 2 0000
        LYR0 2 0000
        FIL3 56
        POS2 26
        ALN2 26
        OSZ2 26
      SOBJ 258
        NAME 18
        STGF 2 0000
        LYR0 2 0000
        FIL3 68
        POS2 26
        POS2 26
        ALN2 26
        OSZ2 26
      SOBJ 178
        NAME 18
        STGF 2 8000
        LYR0 2 0000
        LIT2 22
        POS2 26
        ALN2 26
        OSZ2 26

## Position, alignment and size bars in a staging (`POS2`, `ALN2`, `OSZ2`, 26 bytes)
`01 00`, u16 start frame, u16 end frame, 3 x fix (X, Y, Z), then the spline and velocity fields (not decoded; the two
velocity scalings read as 1.0). Checked: a sphere at 80,0,40 reads `0050 0000 0000 0000 0028 0000`. `OSZ2` of CAMERA and
GLOBALS holds other numbers; the leading byte is not 01 in all (GLOBALS 00, a light's LIT2 starts 11).
`specs` is not an IFF file. Reader: `tools/tddd.py` for TDDD; `tools/iff-4.py` lists the chunks of any IFF file (FORM, OBJ, DESC).

# hamaPatch 2.9 `.hmp` format

Worked out from our test drawings (`../testdata`). Reader: `tools/hmp.py`.
Binary, little-endian, an MFC `CArchive` stream: strings are one length byte
(255 = a 16-bit length follows) and then the bytes (names presumably in the
Windows code page, cp932 on Japanese Windows).

## Objects

    str   "object_info"
    u32   number of objects
    per object:
      str   name                      patch_obj_00
      u8[4] colour R G B 0            random for each new object
      u32[7]  the object's flags, 0,1,0,1,1,0,0 for a new object:
              [0] no_shadow (1 = ticked)    [1] export (1 = ticked)
              [2] not known                 [3] editable (0 = "disable edit" ticked)
              [4] show (1 = ticked)         [5], [6] not known (smooth?)
      u8    1
      u32   32
      u8    0
      u32   number of points
      per point (16 bytes): f32 x, y, z; u32 1
      u32   number of curves
      per curve:
        u32   closed (1) or open (0)
        u32   0, or a leftover value in curves made with Add Point
        u32   number of vertices
        per vertex (12 bytes): u32 flag (1 in curves of the built-in shapes,
              0 in Add Point curves); f32 weight 0.3; u32 point index
      u32   number of points again
      per point: u32 n; n times (u32 curve index, u32 position in that curve)

Points are shared: curves cross where they use the same point index. The vertex flag is 1 at a sharp (peak) point: Peak sets it on the one vertex,
and the built-in square has it on all four corners, the circle on none.
Peak sets the flag and gives the vertex weight 0.3; Round clears the flag
(weight stays). The weight is per vertex: Circle(4) is inserted with 0.385938,
Set Curve Weit changed it to 1.156 in `fine/circle-weight`.
Surfaces
are not stored; the program finds the patches from the curves. Y is up.
The text object `text_AB` is ordinary closed curves.

## After the objects

Named sections in this order, each a string tag followed by its data (not
decoded): `light_info`, `material_info`, `wnd_info` (the views),
`background_info`, `include_file`, `global_settings`, `radiosity_info`,
`megapov_info`, `post_process_info`, `aspect`, `object_cp_info` (curve
handles), `memo_camera` (the four camera memories), `material_axis`,
`polygon_info`, `material_axis_polygon`, `bg_image`, `default_mat_setting`,
then `end`. An empty scene is 1171 bytes.

## What is not in the file

Hidden points (Select > Hide Selection) and surfaces switched on in a view:
`fine/point-hidden.hmp` is byte for byte `base-square.hmp`. Translate CP
dragging changed nothing either.

## Parts of the sections seen so far

Found with the pairs in `../testdata/fine`; "after the name" counts from the
byte after the name string.

- `light_info`: u32 count; per light str name and then **140 bytes**. After the
  name: 0 f32[3] position, 12 f32[3] look-at, 24 u32 type (0 point, 1 spot,
  2 cylinder, 3 area), 28 u8[4] colour R G B 0, 32 f32 30.0, 36 f32 40.0
  (spot radius and falloff, probably), 92 u32 shadowless.
- `material_info`: u32 count; per material str name and a long record (940
  bytes for one unchanged solid-colour material). After the name: 17 u32 use
  finish, 26 u8[4] solid colour R G B 0, 30 f32 filter (0..1, typed value
  / 255), 34 f32 transmit, 451 u32 pigment type (0 solid, 1 checker,
  2 hexagon, 3 brick, 4 colour map).
- `wnd_info`: view B's camera at 36 bytes past the tag: f32[3] location,
  f32[3] look-at, f32 angle (default 0,5,-20 / 0,0,0 / 40).
- `material_axis`: u32 number of objects; **per object** str material name
  (empty if none), u8 "Use this material", 203 bytes of placing (zeros and
  1.0). This is where an object's material is stored.

## Older notes on the same sections

- Object colour: the u8[4] after the name is R, G, B, 0.
- `object_cp_info`: per object and curve, a count per vertex and 8 bytes per
  vertex, all zero in our files.

## Exports seen

A single closed curve has no surface: obj then holds only `v` lines and dxf
3DFACE entries without corners. Names are written as typed (a non-Japanese
system stored `Café übung` as Windows-1252). Typed boxes stop at +-10000.

- `.spt` sPatch: text, `sPatches`, `version 2`; coordinates as in `.hmp`.
  The files in `Clip Shapes/` (the built-in shapes) are `sPatches version 1`.
- `.obj`: coordinates are **10 times** those of `.hmp`; quads.
- `.dxf`: ENTITIES section of 3DFACE only, layer = object name.
- `.x` DirectX text `xof 0302txt 0064`; `.wrl` VRML 2.0; `.mqo` Metasequoia
  text 1.0; `.pyg` `PYG version1.0`; `.rib` RenderMan 3.03; `.pov` POV-Ray
  and MegaPov scenes; `.py` Lightflow script; `.mdl` AnimationMaster.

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
      u32[7]  0,1,0,1,1,0,0 in all our files; which is show / export /
              no_shadow / disable edit is not known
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

## Parts of the sections seen so far

- Object colour: the u8[4] after the name is R, G, B, 0.
- `light_info`: u32 count; per light str name, f32 position x y z, f32 look-at
  x y z, u8[4] colour; then further values (30.0 and 40.0 first: probably spot
  angles). Not fully decoded.
- `material_info`: holds names (`material_00`) and colour records; a new
  material colour is 3 bytes R G B (0-255). Not decoded.
- `object_cp_info`: per object and curve, a count per vertex and 8 bytes per
  vertex, all zero in our files.
- View and camera changes are in `wnd_info`.

## Exports seen

- `.spt` sPatch: text, `sPatches`, `version 2`; coordinates as in `.hmp`.
  The files in `Clip Shapes/` (the built-in shapes) are `sPatches version 1`.
- `.obj`: coordinates are **10 times** those of `.hmp`; quads.
- `.dxf`: ENTITIES section of 3DFACE only, layer = object name.
- `.x` DirectX text `xof 0302txt 0064`; `.wrl` VRML 2.0; `.mqo` Metasequoia
  text 1.0; `.pyg` `PYG version1.0`; `.rib` RenderMan 3.03; `.pov` POV-Ray
  and MegaPov scenes; `.py` Lightflow script; `.mdl` AnimationMaster.

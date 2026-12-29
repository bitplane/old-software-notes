# AD3 2.2 from Outline.exe

The bundled 2D editor can create planar and revolved surfaces in the main
program's native format. The two original [fixtures](testdata/README.md)
reopened in Active Dimensions 3 v2.2. Both start with ASCII `AD32`, as do all
six supplied sample models. The manual refers to incompatible AD3 1.0 and 2.0
formats and a registered-user converter.

## Layout verified for these single-surface files

All offsets are zero-based. Integers and IEEE single-precision coordinates
are little-endian.

| Offset | Data |
|---|---|
| `0x00` | Four-byte signature `AD32` |
| `0x04` | Total file size, `uint32` |
| `0x08–0x13` | Three floats, the same in both fixtures. Meaning unverified. |
| `0x14–0x23` | Four `uint32` words. The last three match face count, surface count and vertex count. The first is 0 in both fixtures. |
| `0x24–0x43` | Remainder of the 68-byte scene header, interpretation pending |
| `0x44–0x7f` | One 60-byte surface record. Four words at `0x50–0x5f` hold 3 for the triangle or 0 for the cylinder in the first word, followed by copies of the three scene counts. At `0x60`, the stored `uint32` is 205 for planar and 206 for revolved. Other surface fields remain to be decoded. |
| `0x80` onward | Vertex table with X, Y and Z as three floats per vertex |
| `0x80 + 12 × vertex count` | Face table with nine `uint32` words per face |

The first four words of a face are retained as raw data. They repeat the face
indices for the planar triangle and are zero for each cylinder face. Words five
through eight are the 1-based vertex indices. A zero fourth index denotes a
triangle. A nonzero fourth index gives a quad. The last word is
`0x00c0c0c0` for all faces, matching the default gray. A non-gray fixture is
needed to establish the component order.

The triangle uses three vertices at Z=0 and a single face. The cylinder uses
50 vertices, 48 triangles and 24 quads. Each of its 120 undirected edges is
incident to two faces. The generator stores a sampled mesh in this example.
The parse ends at the declared file length for both fixtures. No original
profile points or revolve parameters have been identified. Stored coordinate
units and the view and transform fields remain unverified.

## Reader

The [Python reader](read_outline_ad3.py) extracts stored vertices and faces
from one planar or revolved Outline surface. Its JSON uses zero-based vertex
indices and preserves the uninterpreted prefix and color words.

```sh
python3 read_outline_ad3.py testdata/triangle-planar.ad3
python3 read_outline_ad3.py testdata/cylinder-revolved.ad3
```

The reader checks the AD32 signature, byte counts, matching surface and
scene counts, single-surface kind and index bounds. Multi-surface scenes and
other surface categories are outside its scope. The bundled scenes show why
this matters. For example, `connect.ad3` has extra bytes beyond the fixed
tables used by these fixtures. Grouping, transforms, outline connectivity
and joint records need separate samples and checks.

## Added from eleven more controlled files

- `0x50` (surface record) is the number of profile points for a flat shape
  (3, 4, 6, 12) and 0 for a revolved one. Flat: vertices = points, faces =
  points − 2, triangles only, vertices in click order. `0x54`, `0x58`, `0x5c`
  repeat face, surface and vertex counts.
- Coordinates are Y up, Z toward the viewer. The profile is scaled so that its
  larger dimension (width or height; diameter for the revolved ones, all wider
  than tall) is 100. Flat shapes have their vertex average at x=75, y=207.5.
  Revolved ones have their axis at x=75.
- Revolution uses 24 segments. Points on the axis give one vertex, other points
  24. A point one pixel off the axis is not merged (96 vertices instead of 50
  for a cylinder).
- `0x08`: 255.5, 207.5, 1000.0 in every file. `0x2c`–`0x43`: 1.0, 0, 0, 0, 1.0,
  45.0 as floats in every file. Meanings not established.
- Color words were `0x00c0c0c0` everywhere; the demo cannot write a painted file.
- The reader now takes `--summary`, reports bounds and point count, and checks
  the flat-shape counts. It passed on all 13 files in testdata.

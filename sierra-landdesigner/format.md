# .3dl (Sierra LandDesigner 3D 7.0 design)
Worked out from `../testdata/fine/` (one change per pair). Reader: `tools/read3dl.py FILE [OTHER]`.

## Container
- Little-endian, MFC `CArchive` serialisation. No compression, no checksum seen.
- Offset 0: `u32` 0x98 (meaning unknown). Offset 4: length byte 0x12, `BTW Landscape File`.
- 0x73: lot width, lot depth, two f32 in **feet** (`lot-200x150`: 200.0, 150.0). Lengths are feet also when the display is metric.
- A class is named once: `FF FF`, u16 schema 0, u16 length, ASCII name; later objects of it start with a u16 `0x8000 | index`.
  Seen: `BTWGrobj` (root), `BTWFence`, `BTWDeck`, `BTWSimpleAreaGround`, `BTWPlant`, `BTWRectangularObject`,
  `BTWMeasurementObject` (note and tape measure), `BTWSegmentedPolyLineGrobj`, `BTWSegmentedPolygonGrobj`,
  `BTWLineSegment`, `BTWCurveSegment`, `BTWCamera`, `BTWGlyphGrobj`, `BTWCompass`.
- Short strings: length byte + ASCII (material and library paths such as `Fences/Iron Fence`, `3DLandscape/Plant/Annual/Mounded`).
- Deleted objects are not kept (`fence-deleted` is the same size as `empty`).

## Outline record (fence, wall, deck, patio, bed, note leader, tape)
Offsets from the start of the record; the record starts 87 bytes before the u32 segment count.

| offset | type | meaning |
|---|---|---|
| 0 | f32 x3 | centre: x (east, from the west edge of the lot), z (up, half the height), y (from the north/top edge, downwards) |
| 12 | f32 x3 | current size: width (x), height, depth (y) |
| 24 | f32 | rotation in radians, clockwise on screen (`patio-rotated`: 0.785398 = 45 degrees) |
| 71 | f32 x3 | size as first drawn (the segments are in this size) |
| 83 | f32 | height above ground (`fence-raised2`: 2.0) |
| 87 | u32 | number of segments, then the segments |

Segment: class tag, u32 type, then points relative to the centre: type 2 = line, 4 f32 (x1 y1 x2 y2); type 4 = cubic Bezier,
8 f32. A circle is four Beziers with control points at half the radius. A plan point is
`centre + rotate(point * current size / first size, angle)`; resizing changes only the current size (`patio-resized`). A free form
curve is drawn like this too, about 3 ft up and left of the five clicked points (`patio-freeform`): the program's own picture
has it there. Property lines' points are not centred on the record's centre either.

## Note label (`BTWMeasurementObject`)
`D8 07`, text (cp1252, CR LF between lines, zero-terminated; the whole field is absent when the text is empty, and the program then draws the object as a tape measure), u32 4,
`D9 07`, u32 show-arrowhead (0/1), u32, `EF 07`, then a Windows LOGFONT (60 bytes: lfHeight i32 -11 = 8 pt, -21 = 16 pt;
weight 400/700; italic 0/255; underline; strikeout; charset; face name at +28, zero-terminated, with leftover bytes after it),
then text COLORREF (`note-red`: ff 00 00 00), background COLORREF (yellow ff ff 00; `note-bg-green`: 00 80 00), u32
no-border (`note-noborder`: 1). A tape measure is the same class with empty text, lfHeight -10 and a white background.

## Flags seen, position only from a pair
- Lock Size & Location: one byte 0 -> 1 near the end of the last segment (0x3b2 in `fence-locked`, 2514 bytes).

## Unknown
Bytes of the root object after `BTWGrobj` differ from save to save (uninitialised memory); so do some bytes after font names
and a byte in the note's leader line (0x3be). Not decoded: plant records (only class and library path), rectangular objects,
house, slope, property lines, sprinklers, camera, compass, the colour of materials.

## Visible Layers
One byte, stored twice late in the file: 0x01 Foliage, 0x02 Slope Detail, 0x04 Utilities and Symbols, 0x08 Sprinkler
Coverage, 0x10 Plant Labels, 0x20 Your Notes. Default 0x2d (`plant-labels` 0x3d, `note-hidden` 0x0d, `mound-shown` 0x2f).

## The whole layout, in order (1 January 2027)
Every test file reads from start to end like this, with no searching.

- **Numbered settings** ("props"): u32 count, then for each u32 size, u16 key, the data.
- **Head:** u32 0x98, the magic, props, 16 bytes, lot size (2 f32), 38 bytes, two strings (3D backdrop, sound), 44 bytes, then the
  ground as an item without a class, 34 bytes, u32 count of points of the ground's profile, and that many pairs of f32
  (distance, height). Flat ground has three points with height 0; `slope` has four.
- **Items:** u16 count and that many items, then another u16 count (always 0 so far), then about 1029 bytes of window state
  (1118 once the House Wizard was used). Visible Layers is byte 582 of that, and 966.
- **Item:** class, u32 count of materials (each u32 number, string), 20 bytes, u32 count of props again, props, 12 bytes, library
  path, string `LandDesigner 3D 7.0`, 9 bytes, then its geometry as a second object with its own class.
- **Geometry:** the record above up to byte 87. An outline has its segments and 12 bytes after that, a glyph (plant, object, camera,
  compass) 14 bytes. Then 3 u32: layer bit (1 house and pipes, 2 fences and plants, 0x10 camera and compass, 0x20 notes, 0x40
  markers and sprinklers, 0x80 mounds, 0x100 paving), a category, 0.
- **After the geometry:** a plant has 3 u32. A group (`BTWGrouper`, `BTWGrouperHouse`) has props and 8 bytes: 0x7E2 ends with the u32
  number of members, and each 0x7E3 is one member as an item, with class numbers that start afresh.
- **Class numbers** are MFC's: each new class and each object takes the next one.
- The last u32 of a note's LOGFONT props being 1 draws the border. Without the text prop (0x7D8) it's a tape measure.
- A note's point is the bottom left of its box. Its font size is in dots of the screen at the zoom that fits the lot.

The program opens files made afresh this way, also with a lot of 3000 ft, and saves them again. In Wine 11 with a 16-bit
screen the tabs and the object toolbar now show after a file is opened.

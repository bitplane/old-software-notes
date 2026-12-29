# .3dl (LandDesigner 3D 7.0 design): first notes
From seven files of ours (`../testdata/`). Reader: `tools/read3dl.py FILE [OTHER]`.
- Binary, little-endian. `u32` 0x98 at offset 0 (meaning unknown), then at 4 a length byte (0x12) and `BTW Landscape File`.
- Strings are one length byte then ASCII (`tropical.jpg`, `Foot Steps`, `Materials/Exterior/Ground/Default Ground/Dirt 03`,
  class names, `LandDesigner 3D 7.0`).
- Two float32 at 0x73 and 0x77: 100.0, 100.0 = lot width and depth in feet (the default lot; not yet varied).
- Objects are named by C++ class: `BTWGrobj`, `BTWSegmentedPolyLineGrobj`, `BTWLineSegment`, `BTWCamera`, `BTWGlyphGrobj`
  (compass). A fence also stores `BTWFence` and its library path `Fences/Iron Fence`.
- Sizes: empty 2161, note 2606, patio 2655, circle 2720, plant (fence + plant) 2798, fence 2514 (same at height 6' and 4').
- Open: coordinate records, object list layout, areas, plants, note text record. The program says it uses feet/inches;
  whether coordinates are stored in feet or inches has not been checked.

## The height pair (fence1 = 6', fence1h4 = 4'), as the reader prints it
```
sizes 2514 2514
  0x0319: 40 -> 00   float ending here: 2.00002 -> 9.24857e-44
  0x0325: c0 -> 80   float ending here: -2.00002 -> -9.24857e-44
  0x0360: c0 -> 80   float ending here: -2.00002 -> -9.24857e-44
```

## Second round
- Reader limit: `tools/read3dl.py` cuts the note text short. Do not rely on it for note strings (not repaired).
- More files in `../testdata/`: `curve.3dl` (2838 bytes, closed curve), `water.3dl` (2775, polygon drawn with metric display on),
  `slope.3dl` (4119, property lines, house, slope, mound). Their records have not been decoded.
- Besides `.3dl` the program writes BMP (Export Bitmap, 3D view) and tab-separated text (Shopping List > Export Spreadsheet).

## Third round
- `tools/read3dl.py` now reads note text whole: it follows the bytes `D8 07` and ends with a zero byte (not length-prefixed).
  The font name (`Arial`) is also zero-terminated, later in the same record.
- Objects carry a library path as a length-prefixed string: `Area/Pavement/Road/Asphalt`, `Marker Line/Gas Line`,
  `Plumbing/Exterior/Irrigation/Sprinklers/360 Degree Sweep`, `Plumbing/Exterior/Irrigation/Valve`,
  `Plumbing/Exterior/Water Pipe/Three Quarter Inch`, `3DLandscape/Plant/Annual/...`, `3DLandscape/Grouper` (a group),
  `Area/Pavement/Ground Fill/Mulch 1` (a garden bed).
- `LandDesigner 3D 7.0` appears once or more per object-rich file. The reader passed on all 12 `.3dl` files.

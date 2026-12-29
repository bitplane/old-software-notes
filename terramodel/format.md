# Terramodel project (.pro), DBVersion 9.00: first notes

From four small files of ours only.
- Starts with the text `TERRAMODEL Project File, DBVersion 9.00\r\n\x1a`, then binary, little-endian. A new project with five points is about 25 kB, mostly project settings; layer names are stored as plain text (`LAYER2` once, near offset 8489).
- Point: `81 10 00 00`, three doubles east, north, elevation (the reverse of the typed N,E order), then u32 `0x08000000 | point number`, u16 name length, name, NUL. The name is followed by padding that reads `PFD-PFD-...` (apparently fill).
- Polylines, circles and arcs: not decoded.
- The previous version is kept beside the file as `.~pr`.
Reader: `tools/tmread.py`.

A point without a name starts `01 08 00 00` (not `81 10 00 00`) and has no name length or name after the number. An undefined elevation is about -9.99e+29. Sets are not decoded; a splined polyline, like a named one, has a layout the reader does not find.

## Second pass
`testdata/imported-dwg.pro` (import of shapes.dwg) and `imported-ascii.pro` (four imported points) are new pairs to compare with; both start "TERRAMODEL Project File, DBVersion 9.00". `tools/tmread.py` reads the four imported points back with their numbers, names and coordinates (26.5 comes back as 26.500000000000004). The import itself was not analysed further.

## Third pass: polylines and circles (from base.pro and its pairs)
Found by searching for the typed coordinates; `tools/tmread.py` now prints them.
- Polyline record: 2 flag bytes `xx 06` (seen `41 06`, `40 06`, `60 06`: meaning of the first byte unknown), u32 vertex count n, u8 **layer index** (order of creation: 0 = "0", 1 = LINES, 2 = CIRC), `00 00`, u8 **colour** (15), `00 00 00 00`, `43 01 00 10`, 14 zero bytes, 8 bytes `49 4d 27 dd e2 37 29 c6` (the same in every one), then n vertices of 22 bytes: double east, double north, float32 radius, u16 type (1 = plain vertex, 5 = corner rounded with that radius). No elevation seen.
- **A circle is a polyline** of 6 vertices: centre 1050,1300 radius 50 is stored as start (N1100 E1300), the four corners of the surrounding square with radius 50 and type 5, and the start again. The program's own reports call it PLINE with 6 elements.
- Re-layering changes the layer byte (CIRC 2 to LINES 1) and the first flag byte of that record.
- Layer names are plain text (`LINES` at 8489, `CIRC` at 8539 in base.pro). Files also differ in many other places after any save (view state, undo data), so compare records, not offsets.
- Not decoded: object names, set and layer tables, deleted records (the reader may print ones that are no longer in the drawing).
- A polyline given a name (Modify > Name) has a different layout: the reader prints nonsense coordinates for it (seen on a file not kept). Object Off is saved in the file (the object stays invisible after reopening); where the flag is, is not decoded.

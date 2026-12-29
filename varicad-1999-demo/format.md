# VariCAD 7.0 `.dwb`, 2D part (from our converter pairs and the nine help drawings the demo ships)

Reader: `tools/dwb.py` (`python3 -I dwb.py file.dwb`). It reads all our files and all of `lib\help\help0..8.dwb`
(3,198 records) to the end record. All little-endian.

## File
| offset | size | what |
|---|---|---|
| 0x00 | 4 | magic `32 87 01 00` |
| 0x06 | u16 | 1 when there are layers (meaning not pinned down) |
| 0x0a | u16 | number of layer table entries (0 in a converter file with only layer "0") |
| 0x0e | u16 | 1: four doubles follow at 0xd6 (help files: 620, -5, 315, -5: probably limits) |
| 0x4c.. | | floats: sheet size (430, 307.2), text and dimension settings (not mapped) |
| 0xd6 | | [4 doubles if 0x0e], then layers, 26 bytes each: name[20] (NUL-padded), u16 colour, u16 line style, u16 index |
| after layers | 0x130 | view rectangles (8 x float x1,y1,x2,y2 = the 8 saved views) and other settings |
| then | | records, ending with an all-zero 18-byte record |
| then | 0 / 1564 / 1816 | settings block in drawings saved by the program; absent in converter output |

With no layers the first record is at 0x206. Layer table order is not index order (layers2: BBB, AAA, 0).

## Record
    u16 type   low byte = kind, high byte = flags (0x48 = member of a block, 0x04 seen on a point)
    u16 colour      1 white, 2 red, 3 green, 4 blue, 5 cyan ... (the program's own numbers; 7 on layer "obrys" is yellow)
    u16 line style  1 solid, 5 dashed (from DXF DASHED), 7 dash-dot axes (layer "osa"), 2 (layer "pomoc")
    u16 layer       index into the layer table
    u16 ?           0 in everything seen (pen?)
    u16 ni, nc, nr, nf    counts
    ni x int16, nc bytes, nr reals, nf x float32

`nr` reals are float64, except float32 in types 1, 5, 7, 8 and in polylines whose second int is 1
(seen in program-made drawings). `nf` was always 0 in what we read.

| kind | record | ints | reals |
|---|---|---|---|
| 1 | point | none | x, y |
| 2 | polyline (a line is one with 2 points) | npoints, 0 or 1 (1 = float32) | x,y per point; closed = last repeats first |
| 3 | circle / arc | none | cx, cy, r, start deg, end deg (circle: 0, 360) |
| 5 | arrows / leader (help files only) | npoints, kind (3 or 4) | x,y per point, then 3, 12 (head width, length?) |
| 7 | text | 3 or 5 (?), 1, length incl. NUL, 3, -1 | x, y, height, angle deg, slant?, width factor 1, line spacing 1.7, x, y [, more when 5] |
| 8 | dimension | 3,1,4,3,1,1,1,-1 for ours (3rd = text length) | 9 text reals as above, then segments x1,y1,x2,y2: extension, extension, dimension line |
| 11 | block reference, after its members | 1,1,0,0,0,0,0,0 | insert x, y, angle, scale; chars = name padded to 4 |

Text bytes are **Kamenický** (KEYBCS2). The DXF converter takes DXF text as **cp852** and recodes it.
The `cfg\*.cz` menu files are cp1250, the manual `man.cz` is Kamenický.

## Open
Header settings, the trailing block, text int 1 (3 vs 5), dimension ints, hatching, ellipse, spline, all 3D.
Dimension arrows: none are stored as records in ours and none showed (our DXF block had none).

The converter writes layer index 1 on layer "0" files that have no table.

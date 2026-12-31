# RiscCAD 8.01 drawing file (&020)

Worked out from our own files, 29 to 31 December 2026.

Little-endian 32-bit words; lengths in micrometres on the paper, origin bottom left, y up.

| offset | what |
|---|---|
| 0 | `RCAD` |
| 4 | version, 13 |
| 0x10, 0x14 | paper width, height (420000, 297000 for A3) |
| 0x18-0xC7 | settings (not decoded) |
| 0xC8 | 32 layer records of 32 bytes: name ended by CR (24 bytes, rest is leftover), 8 bytes of attributes |
| 0x4C8 | objects, ended by a word whose low byte is &FF (seen &9FF) |

Object: `word0`, bounding box (x0,y0,x1,y1), record length (bytes, including these 24), data.
`word0`: low byte type; next byte layer (9 = Light_outlines, the default; 0-10 are the named layers in menu order: 4 = Hidden_lines and 10 = Heavy_outlines confirmed with layers,020); top 16 bits flags (0001 seen on groups and boxed text, 0C01 on a boxed text).

| type | data |
|---|---|
| 1 point | x, y, then two words of leftover |
| 2 line | second point x,y; first point x,y (stored in reverse of the order clicked) |
| 3 circle | a point on the circle; the centre |
| 4 arc | end; centre; start (arc runs anticlockwise from start to end) |
| 5 text | x, y, angle in degrees, size in 0.1 mm, string ended by CR, padded with leftover |
| &46 linear external dimension | record 80 bytes: two points, then style words (not decoded) |
| &C8 group | the member records one after another |

The leftover bytes differ from save to save and mean nothing. Reader: `tools/riscad.py`.
Plot output through the default "CalComp 5624 inkjet" driver is HPGL text (`IN;DT...;PU PA4800,9400`).

## Seen since (second round)
- Layer menu order, counted from 0: Drawing_border_light, Drawing_border_heavy, Construction_1, Construction_2, Hidden_lines, Centre_lines, Hatch_boundary, Hatching, Dimensions and notes, Light_outlines, Heavy_outlines, Layer_11 ... Layer_31. Which layer is current changes only the layer byte.
- Text flags: see the third round.
- Dimension data begins: text position x,y; first measured point x,y; second x,y; then 131072, 25, 20, 0, 13, 0, 13, 0 (not decoded).

## Third round (31 Dec): pairs that differ in one thing (files in ../testdata)
- Text record: size is in 0.1 mm (20 = 2 mm default, 50 = 5 mm, textsize), angle in degrees (30 in textangle).
- Object flags (upper half of the first word): 0x0100 italic (textital), 0x0200 underline (textunder), 0x0400 boxed (textboxed). 0x0800 is set on text whose style was changed. 0x0001 is set on objects that were selected when saved (ellmirror, slantmirror, hatch).
- The box of boxed and underlined text is larger than the plain one; italic is wider (97374 against 96499).
- Layer table (32 bytes a layer): the last of the first 8 bytes after the name (file offset 0xC8+32*n+31) is the line style: 0 solid, 1 dashed (sline, slinedash). Colour and thickness: see the last section.
- Dimension record type depends on the kind: 0x51 horizontal external (plate), 0x5b vertical external (coach), 0x46 linear external (dim).
- The Rectangle tool saves four loose lines, no group (rect, plate); Polygon saves a group (type 0xC8).
- A library symbol inserted into a drawing is stored as a group of its objects (symuse). A saved symbol or template is an ordinary drawing file.
- Header offset 136 counts minutes of editing (two saves of one drawing differed only there).
- Mirror by Ctrl-F10 swaps the x coordinates of each object about its own centre (slant/slantmirror).
- Exports: DXF lists LINE entities with the layer NUMBER as layer name (9), coordinates in mm; exploded DXF of a drawing without symbols has the same entities, smaller tables. CSV ("Point to CSV") lists point objects only. Object Lister writes "Line from x,y to x,y" in mm, CR line ends.

## Layer record attributes (31 Dec, pairs sline / slinethick / slinecolour)
In the 32-byte layer record, byte 27 is the line thickness in 0.1 mm (3 = 0.3 mm, 20 = 2.0 mm) and byte 28 the desktop colour number (5 -> 8). Byte 31 is the line style. Only those bytes and the editing-minutes counter (offset 0x88) differ between the files.
Hatching (hatch,020): the fill is a second group of plain lines, clipped to 0.141 mm inside the outline (the 0.2 mm indent at 45 degrees). The outline's group is an ordinary group.

## Short form
A symbol or clipboard saved without the drawing header (the Quickboard preference; hexref,020) starts with `QCAD`, the version (13), 0 and 100, and
the objects follow at once at offset 0x10. Positions count from the reference point, so they can be negative. It has no layer table.

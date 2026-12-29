# The drawing file (SAV / LOD)

An AMSDOS binary file, `NAME.BIN`: 128-byte header (type 2, load &0100, length &4A6A = 19050), 19200 bytes on disk. It is a memory
dump of the five cells, the same from the Mode 1 and Mode 2 sides. Saving over a file leaves `NAME.BAK`. Reader: `tools/caoread.py`.

5 cells x 3810 bytes. In each:

| Offset | Size | Content |
|---|---|---|
| 0 | 1 | number of nodes, 0-200 |
| 1 | 8 | window: x1, y1, x2, y2, 16-bit little-endian, CPC graphics units (default 4, 4, 636, 330) |
| 9 | 600 | screen x of each node (a cache: whatever view was drawn last) |
| 609 | 600 | screen y (cache) |
| 1209 | 600 | X of each node |
| 1809 | 600 | Y |
| 2409 | 600 | Z |
| 3009 | 800 | 4 link bytes per node: index (from 0) of the node linked to, &FF = free. A link is stored on one end only |
| 3809 | 1 | pen byte: 2 by default; `INK n` stores the ASCII digit, with bit 1 flipped if the code is odd (seen: INK0 = 48, INK1 = 51, INK2 = 50, INK3 = 49) |

Numbers are 3 bytes: byte 0 = sign (bit 7) and exponent (bits 0-6, two's complement), bytes 1-2 = mantissa, high byte first.
value = mantissa / 65536 x 2^exponent. 200 = `08 C8 00`, -200 = `88 C8 00`, 100 = `07 C8 00`, 1.6 = `01 CC CC`, 0 = `00 00 00`.

The editor's `E` removes a node with its links; later nodes move down one and the links are renumbered to match.
Decimals are kept (checked: 150.75, -100.25). CUBE12.BIN and CUBERED.BIN differ in the pen byte only (offset 3809 of cell 0),
apart from the name and checksum in the AMSDOS header. `W` in the editor sets the window stored at offset 1.

## Bytes that are not part of the drawing

SAV writes the whole block of five cells from &0100, used or not. Straight after the program has started, with nothing loaded,
cell 0 of that memory is not empty: the two screen-position arrays and the X array hold text and code left by this disk copy of
the program (pieces of a BASIC disc-transfer utility: `copy.bin`, `Depart sous BASIC`, `JARRY presente : M A S T E R`, ...).
Y, Z and the links of cell 0, and all of cells 1-4, are clean. A file saved from a fresh start equals that memory except where
nodes were made. None of it comes from the sample drawings. `ERA` resets only the count and the links, so clearing the cells
does not remove it; `LOD` replaces the block with the file's. After the 19050 bytes of the header's length, the last 22 bytes
on disk are a scrap of Z80 assembler source from the save buffer. Neither can be avoided from inside the program. A reader
must go by the node counts.

The original disks hold CAO, DESSIN, ELECTRON and VILLAGE in this format. `CAOCOLOR.BIN` / `HIGHCAO.BIN` are the loaders, not drawings;
the program itself lies on tracks 30-39, outside the file system.

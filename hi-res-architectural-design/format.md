# Picture file
One DOS 3.3 binary file (catalog type B, 34 sectors): load address $2000, length $2000 = 8192 bytes, written by
`BSAVE name,A8192,L8192`. It is a raw dump of Apple II hi-res page 1. No header of its own, no objects, no scale,
no text: lettering and shapes are dots.

- 280x192. Row y starts at offset `(y&7)*0x400 + ((y>>3)&7)*0x80 + (y>>6)*40`, 40 bytes, 7 dots per byte, bit 0 leftmost.
- Bit 7 of a byte shifts its colour set (violet/green -> blue/orange). Lone dots show colour by column parity; two
  neighbours show white.
- Every 128-byte block ends with 8 bytes that are not on screen ("screen holes"); zero after an erase (HCLR).

Reader: `tools/hgr2png.py [--color] FILE OUT.png`.

# Program disk
`ARCH` ($083E, 1833 bytes) is an Applesoft shape table: shapes 1-76 of the guide, 77 = the cursor. `ALPHNUM` ($19B4,
1610 bytes, 52 shapes) is the lettering. `ARCH.DESIGN` is the program (run with BASIC moved to $4001, above hi-res page 1).

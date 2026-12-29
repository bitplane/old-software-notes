# The CAD System V3.0D (C64): file formats

All drawings are one 320x200 monochrome bitmap; there are no objects. Reader: `tools/cadread.py FILE... -o DIR` (-> PNG).
Checked: `four.hr.prg`, `ddfour.prg`, `jjfour.prg`, `four.rle.seq` (one screen saved four ways) decode to identical pixels.

| Keys save/load | Name on disk | Type | Layout |
|---|---|---|---|
| C=w / C=r | `name.hr` | PRG | load address $6000, then 8192 bytes: C64 hires bitmap (8000 used). 8194 bytes, 33 blocks |
| C=s / C=l | `ddname` | PRG | $5C00, 1024 bytes screen (colour) RAM, 8192 bytes bitmap. 9218 bytes, 37 blocks |
| C=b / C=a | `jjname` | PRG | $5C00, run-length packed Doodle |
| C=f / C=e | `name.rle` | SEQ | CompuServe RLE, `ESC G H` (256x192) |
| W then F1 / f, t | `c.fig` (one character) | PRG | $9E00, list of lit pixels |

- **Bitmap:** 40x25 cells of 8x8, cells row by row, 8 bytes per cell (top row first), high bit left. Pixel (x,y): byte
  `(y//8)*320 + (x//8)*8 + y%8`, bit `7 - x%8`. These x,y are the program's own coordinates (ENQUIRE).
- **Doodle colours:** screen byte = foreground<<4 | background; here $1E (white on light blue). The last 24 bytes of the 1024
  and the 192 bytes after the bitmap are whatever was in memory (ignore).
- **Compressed Doodle:** `FE value count` = value repeated count times (0 = 256 assumed, not met); other bytes stand for
  themselves. Unpacked, our file is 9024 bytes, 192 short of the plain 9216: it ends with the last bitmap byte area
  (1024 + 8000).
- **RLE:** after `1B 47 48`, one byte per run, length = byte - 32 (0..94), alternating, **first run lit**, second unlit
  (our file starts with space `~`: 0 lit, 94 unlit). "Lit"
  means the pixel as it was drawn when saved. A standard CompuServe viewer takes the first run as background, and the program's
  own loader (C=e) likewise shows the picture **inverted** (lit background, dark lines). Bytes below 32 ($07 BEL) are skipped; ends `1B 47 4E`. The 256x192
  window can be saved from 18 screen positions (manual); ours is top left (0,0). The position is not stored.
- **Figure:** load address $9E00, then one pair (x, y) per dot: offsets from the cursor position, **sign and magnitude**
  (bit 7 = negative, so $85 = -5), ended `FF FF`, then `0D`. `a.fig` (saved with W) is 101 bytes: an 8x6 solid block,
  x -12..-5, y -10..-5. `k.fig` (saved with FIGURE DRAW) has only positive offsets; holding fire there adds the same dot many
  times, so the file has many repeated pairs. (The stand-alone program writes to drive 8.)
- No names, dates or signatures are stored in any of these.

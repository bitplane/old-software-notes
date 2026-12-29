# geoPaint document format (checked against the screen)

A GEOS VLIR file (class "Paint Image V1.1") on a 1541 disk. The page is 640 x 720 pixels = 80 x 90 cards of 8 x 8.

- Records 0..44, one per two card rows (16 pixel lines), top to bottom. An empty record = blank strip.
- Each record is compressed. Command byte: 0 end; 1..63 that many literal bytes; 64..127 the next 8 bytes repeated (cmd-64) times; 128..255 the next byte repeated (cmd-128) times.
- Unpacked, 1448 bytes: 640 bytes bitmap of card row 1 (80 cards x 8 bytes, C64 card order), 640 bytes card row 2, 8 unused bytes (zero in our files), 80 bytes colour of row 1, 80 of row 2.
- Colour byte per card: high nibble = paint (ink) colour, low nibble = canvas colour, C64 colour numbers.
- No objects, text, fonts or settings are stored: only pixels and colour.
- In a `.cvt` (GEOS Convert) export: 254 bytes directory entry + signature, 254 bytes info block, 254 bytes table of (sectors, bytes in last sector + 1) per record, then the records padded to 254.

Reader: `tools/geopaint2png.py`. Checked: its picture of `tools` equals the screen apart from the window's scroll offset (about 1.6 % of pixels differ, all from sampling the scaled screenshot).

Not read: Photo Scrap and photo album files.

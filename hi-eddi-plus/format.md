# Hi-Eddi Plus files (C64 PRG: 2-byte load address, then a memory dump; no header, no packing)

| Save letter | German | load address | payload | blocks | content |
|---|---|---|---|---|---|
| G | Grafikbild (hi-res picture) | $2000 | 8192 | 33 | C64 hi-res bitmap (8000 bytes) + 192 spare bytes |
| F | Farbbild (colour picture) | $2000 | 9216 | 37 | the same, then 1024 bytes of colour (from $4000) |
| S | Sprite | $0380 | 63 | 1 | 24×21, 3 bytes a line, bit 7 left |
| Z | Zeichensatz (character set) | $2000 | 2048 | 9 | 256 characters of 8 bytes |

- Addresses from the program's table at $0F4F (`$2000-$4000`, `$2000-$4400`, `$0380-$03BF`, `$2000-$2800`) [code]; sizes seen on disk.
- Bitmap: 40×25 cells of 8 bytes, left to right, top to bottom; byte n of a cell = line n, bit 7 = left pixel; 1 = ink.
  Byte offset of pixel (x, y): `(y//8)*320 + (x//8)*8 + y%8`, mask `0x80 >> (x%8)`.
- Colour: one byte per cell, offset 0x2000 + row*40 + column, high nibble ink, low nibble paper, C64 colour numbers 0-15.
- The 192 bytes after the bitmap ($3F40-$3FFF) are whatever was in memory; in `menue` they end the field table (below).
- Character set: the shape of screen code n is at offset n*8. SHIFT+Z and a Z load put it into the current picture, so on screen the
  codes run 40 to a row (256 codes = 6.4 rows; row 0 is @ A … Z [ £ ] ↑ ← space … '). A Z save writes the first 2048 bitmap bytes of
  the current picture and makes that picture the font [code; save seen].
- File type is recognised by load address + length; the program itself does not check anything but the "CBM80" below.

## Menu tablet (`menue`, a G picture)
$3E00 (payload offset 0x1E00): 240 pairs (flags, key), row by row, 20×12 fields of 16×16 pixels. key = C64 keyboard matrix code.
flags: 1 SHIFT, 2 C=, 4 CTRL; 64 = field does nothing; 128+4*colour+shift with key B/F = set colour then that key; for O/X/U
fields flags is the matrix code of the picture digit (0 = none). $3FE0: "CBM80" in PETSCII (C3 C2 CD 38 30). `tools/menukeys.py` decodes it.

Reader: `tools/hieddi.py FILE [OUT.png]`.

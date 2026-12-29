# Cad Master 1.9 drawing file

Found from the program's saved files compared with video memory; reader: `tools/cadmaster.py`.

- File `SCREENS` on DSK1, TI DIS/FIX 128, no header. No file names, only screen numbers 1-9.
- Screen N is 6144 bytes at offset 9216 + (N-1)*6144 (9 Forth blocks of 1 KiB, then 6 per screen). Seen for N = 1 and N = 3.
- The bytes are the VDP bitmap pattern table exactly as on screen (0 bytes of 6144 differ): thirds of 2048 bytes, 32x8 cells of 8 bytes, bit 7 leftmost. 256 x 192 dots; the status line (bottom rows) is part of the saved picture.
- No colour table, scale, pointer or pen state.
- Bytes 0-9215 are never written: they hold whatever was on the disk (0xE5 on a freshly formatted image).
- Screens skipped over hold old disk contents too. Loading past the end of the file gives 0x20 in every byte (stripes).
- Raster only: no lines, circles or text as objects.
- TI disk image (sector dump): sector 0 volume block, sector 1 file index, then descriptors (see `tools/tidisk.py`).

# FelixCAD 3.1b file formats

## What it writes
`SAVEAS` "Files of type": FLX 3.0, FLX 2.1, AutoCAD R12, R13, R14 DWG, DXF. With `FILEDIA` 0 the extension picks the format: `.FLX` = 3.0, `.DXF` = R12 ASCII (AC1009), `.DWG` = R12. Headers seen: FLX 3.0 `00 04 'FCAD 97'`; FLX 2.1 `00 02 'FCAD 2...'`; DWG `AC1009`, `AC1012`, `AC1014`.
Side files: `NAME.BAK` (previous save), `NAME.FLK` (33-byte lock file, names date and account).
Every FLX stores full paths: its own folder and name, `C:\FELIX31\FONTS\TXT.FSH`, and after a hatch `C:\FELIX31\APPLIC\FCAD.PAT`. No account name seen in the drawings.

## FLX 3.0, what has been worked out (little-endian)
From byte pairs of the files in `../testdata/`. Reader: `tools/read_flx.py`.
- Starts `00 04 'FCAD 97'`, zeros, then an offset table of u32 values (from about offset 44) that moves with the file length.
- The entity list follows the font path `...TXT.FSH` and its zero padding: u32 count, then the records. It ends before the string `GroupDic`.
- Record: u16 type, u16 flags, [u16 layer index if flag 0x01], [u16 linetype index if 0x02], u64 handle, [double thickness if 0x08], [u16 colour if 0x10], body. Points are three doubles. Bits other than these are not decoded.
- Types: 1 POINT (point); 2 LINE (from, to); 3 CIRCLE (centre, radius); 4 ARC (centre, radius, start, end; degrees); 6 2DFACE (4 corners); 7 TEXT (point, height, ... second point, u16 length + string, u16 length + style name `STANDARD`); 13 (0x0d) polyline; 17 (0x11) 3DFACE (4 corners; bytes after them not decoded).
- In files with part definitions (`part-insert.flx`, any dimension or hatch) named block records (`MARK`, `ARROW`, `*D...`) with their own entities come before the drawing's entities, so the simple reader stops there. Type 23 (0x17) is the block insert seen in them.
- The reader reads TEXT only for the string "Test ..." and stops after it.

## Open
Polyline, block, insert, dimension and hatch records; the offset table; layer and linetype tables; FLX 2.1.

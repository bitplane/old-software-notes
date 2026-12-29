# Madori Windows .MDW (1.42)

Plain text, Shift-JIS (cp932), CRLF. No magic number, no version number. Reader: `tools/readmdw.py` (run on the 38 supplied samples, outside testdata, and on all of testdata).

| Line | Content |
|---|---|
| 1 | file comment (may be Japanese) |
| 2 | `1` in every file seen (38 samples and ours) |
| 3-10 | `0` in every file seen |
| 11-109 | 99 records, one per part slot |

Record: ` slot , part , x , y ,prefix,label` (VB `Print #` spacing: numbers have a space each side). `label` is the last field.

- `slot` 1-99: also the drawing order, higher on top (help). A new part takes the lowest free number (help).
- `part`: the number of the picture `NNN_20.bmp`; `prefix` is the same as `NNN_` (20 sample records differ, not examined). Each facing is its own number: 6-mat Japanese room 2, turned with `>` 3. 8 = 6-mat Western room, 196 = inside door, 901 = window 1 ken, 267 = U stair clockwise, 999 = free text.
- `x`, `y`: top-left corner in twips (15 per pixel at 96 dpi) from the top-left of the window's client area, toolbar included; always multiples of 100 (the grid). The picture's pixel size x 15 is the part's size.
- `label`: the note shown on the part; often empty for doors and windows.

## Empty records

| Looks like | When |
|---|---|
| `n ,, 20000 , 20000 ,,` | slot never used since start |
| `n , 0 , 20000 , 20000 ,,` | part deleted in this session; or any empty slot after a file has been opened |
| `n ,, 0 , 0 ,,` | after using Undo straight after placing a part (the broken state) |
| `n , P , 10000 , 10000 ,NNN_,...` | in supplied samples (older versions): a deleted part; do not draw |

## Not stored
Note display on/off, area unit, ken length: `testdata/SETT.MDW` (notes hidden, tsubo) has the same header as `ROOM6.MDW`. No floors or layers exist.

## Open
Meaning of lines 2-10. The 20 sample records whose prefix differs from the part number. How photo parts (`PH*.BMP`) are numbered in a record (none placed).

Files saved after another file was opened (empty slots `n , 0 , 20000 , 20000 ,,`) load much more slowly (`SETT.MDW`: about 40 s under Wine). The 6-mat room gives part 2 for `▲`/`▼` and 3 for `<`/`>`.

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

The part number is what tells them apart; position 10000,10000 or 20000,20000 is never drawn.

| Record (after the slot number) | When | Seen in (testdata/fine) |
|---|---|---|
| `,, 20000 , 20000 ,,` | slot never used since the program started | nearly every file |
| ` , 0 , 20000 , 20000 ,,` | part picked up and deleted by right click; or any empty slot after a file has been opened | delete-one, resaved |
| ` , 0 , 20000 , 20000 ,NNN_,label` | deleted with the scissors (選択範囲を削除): number 0, but picture prefix and label stay, so one can tell what it was | delete-selection (delete-undone: undone, same as three-base) |
| ` , 0 , 10000 , 10000 ,,` | every empty slot after 新規作成 (New) | new-then-place |
| ` , P , 20000 , 20000 ,NNN_,label` | part chosen in the selector but never set down; it keeps its slot | held-unplaced |
| `,, 0 , 0 ,,` | all slots after Undo straight after placing a part: the plan is lost | undo-place |
| ` , P , 10000 , 10000 ,NNN_,...` | in supplied samples only: a part left over from before a New or from an older version; do not draw | - |

## Part numbers

Prefix is `NNN_` (three digits) or, for photographs, `phNNN_` with part = 1000 + NNN (`1100,...,ph100_`). 999 is free text. A catalogue file for each selector category is in testdata/fine (`cat-*`); in list order:

| Selector list | Part numbers (upright facing, as first offered) |
|---|---|
| 玄関 1,2,3畳 | 230 234 238 |
| 和室 3, 4.5, 6, 8, 10, 12畳, 床の間 | 35 1 2 4 14 5 81 |
| 洋室 3, 4.5, 4.5壁なし, 6, 6壁なし, 7.5, 8, 8壁なし | 222 7 207 8 208 227 10 210 |
| 洋室 10, 12, 12壁なし, 12.5, 14, 15, 16, 17.5 | 220 11 211 224 180 225 182 138 |
| 廊下 半間, 1間, 2間, コーナー | 92 91 99 94 |
| 階段 I, コ時計, コ反時計, L北, 東, 南, 西 | 285 267 266 280 282 281 283 |
| 窓1間, 窓半間, 出窓, ボウ, 室内ドア | 901 905 911 921 196 |
| 収納1間, 半間, クローゼット, WIC 2, 3, 4畳 | 173 174 143 144 147 16 |
| 洋式トイレ, buttons ▼ ▲ > < | 50 51 52 53 |
| LDK12 A, B, LDK16 A, B, キッチン3, 4畳 | 120 126 246 250 153 157 |
| 浴室1, 1.5坪, 洗面所1, 1.5坪, 浴室洗面 縦, 横 | 40 44 60 65 164 166 |
| コンクリートA, B, インターロックA, B, カーポート | 100 102 112 110 130 (コンクリートA: ▲ 100, > 101) |
| テラス半間, 1間, 吹抜 1x1, 1x1.5, 1x2, 1.5x1.5, 1.5x2, 2x2, 解説文 | 194 192 300 301 308 303 304 306 999 |
| 写真 (26, list order) | 1100 1101 1200-1204 1300 1400-1403 1500-1502 1600-1605 1700 1702 1703 1701 1704 |

## Text and numbers

- The label is everything after the fifth comma. It is written unquoted and unescaped. A comma in a label makes a file that the program itself cannot open (note-comma: 型が一致しません, then it closes); quotes are harmless (note-quote). So the program reads records with BASIC's comma splitting; a reader should take everything after the fifth comma. Commas and quotes in the comment (line 1) are harmless (comment-comma). An emptied note is an empty field (note-none). 98 characters are stored whole (note-long).
- cp932 characters whose second byte is 0x5C (表, 能, ソ, 予) and NEC ① are stored as ordinary cp932 (note-sjis, comment-jp).
- Positions snap to multiples of 100: a click meant for y=1650 is stored as 1600 (parts-99).
- 99 slots and no more: a 100th part can be set down and is counted in the floor area, but the saved file holds only the first 99 (seen once).
- Draw order is slot order, whatever order the positions are in (overlap-jpn-top against overlap-west-top).

## Open
Meaning of lines 2-10 (unchanged by anything tried). The 20 sample records whose prefix differs from the part number (in every file of ours they agree).

Files saved after another file was opened (empty slots `n , 0 , 20000 , 20000 ,,`) load much more slowly (`SETT.MDW`: about 40 s under Wine). The 6-mat room gives part 2 for `▲`/`▼` and 3 for `<`/`>`.

`tools/readmdw.py` also lists deleted records that still carry a prefix or label.

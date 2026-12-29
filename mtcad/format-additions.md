# MTcad `.dra` / `.par`: additions from finer test drawings

## Gap list (made before drawing)

Open questions of `notes/format.md`:
1. Does an overlay ever scale? (all overlays so far were between 1:100 drawings)
2. What does a part placed with a scale look like?
3. Text sizes "as printed" (a setting): not tried.
4. No version 4 file (can 2.22 write one?).
5. A link with a typed scale together with 縮尺調整, or with another base point; base points other than left bottom, left top, middle.
6. A linked file from another folder (full path in the record?).
7. 全角=半角幅: no field found, no pair.
8. Colours 8-15 set by the user ("not in the drawing"): no drawing made with one changed.

Kinds of object with no drawing: text along an arc, double door, sliding door, triple hatch, tile hatch,
the extra commands (many lines, tangent circles, sine, spiral, isometric view), windows/other patterns.

Settings with no drawing: paper A0, A1, A2; dimension settings (header 166-180); current colour / line type /
layer in the header as a pair; overlays' table (header 181-412) with more than one entry.

## Additions (2026-12-29)

From `new/testdata/`, MTcad 2.22, version byte 5. Offsets are from the start of the file (header) or of a 27-byte record.
`notes/tools/mtdump.py` read all 24 new drawings, `wedge.par`, `s100.dra` and `s50.dra` without failing, with the numbers that were typed.

### Overlay table (header, 181 to 412): 8 entries of 29 bytes
Entry n (1 to 8) starts at 181 + 29 (n - 1):

| Offset in entry | What |
|---|---|
| 0, 19 bytes | name, without folder or ending for a drawing in the same folder (`s100`) |
| 19 | shown, 1 |
| 20 | snap on, 1 |
| 21, int32 | x offset |
| 25, int32 | y offset |

`ovtwo`: entry 2 at 210 is `s50`, 1, 1, 10000, 4000. Only entries 1 and 2 were used; 0 for off wasn't tried.
**Overlays are not scaled.** `s50` (1:50) over a 1:100 drawing (`ovs50`) is the same size on screen as `s100` (`ovsame`).
The offset is added to the coordinates (`ovoff`). The DXF holds the overlaid shapes as if they were its own.

### Parts
A placed part is plain lines and circles in one new group. Name, scale and angle are not kept.
The part's 0,0 lands on the chosen point. Scale multiplies distances and radii, the angle turns anticlockwise about
that point, 左右反転 mirrors x about it, and 色 gives the current colour instead of the part's own.
縮尺調整 multiplies by (scale of the drawing) / (scale of the part): 1:100 part into 1:50 drawing = half size (`partfit`),
and without the tick the real size is kept (`part50`). The scale box took one number; with `2,0.5` OK did nothing.

### Text size "as printed": not recorded in the file
System setting 文字寸法入力方法 = 印刷ｻｲｽﾞ(1/100mm). The text box then shows mm on paper with two decimals, and the
record's width and height (offsets 9 and 13 of the first record) are **hundredths of a mm on paper**: 3 x 4.5 typed
gave 300, 450. **Nothing in the header or records says which it is.** `txreal` (300 x 450 typed as real size) and
`txprint` have the same header and records; only the preview picture differs. The program reads the numbers by its current
setting: with 印刷ｻｲｽﾞ on, both drawings (1:50) show the letters half as large (`screen/txprint-print-mode.png`).
A reader can't know. Real size is what this copy showed after a restart. Gap, dimension text and other
units or precisions weren't tried in this mode.

### 全角=半角幅: not recorded either
`wide1` (on) and `wide0` (off) have the same header and records; only the preview picture differs. After a restart it is on,
and both look the same.

### Text along an arc
文字配置 → 線･弧上 → pick the arc (with a snap that picks lines). Each letter becomes its own text: base point 3
(middle bottom), on the arc, turned to the tangent, all in one group. Nothing links them to the arc. In `txarc` radius 5000,
'A' at 15263,12993, angle 356.984803 degrees. Ticking 弧に沿う and placing at a typed point gave one straight text.

### Links
- **Another folder: the full path, without `.dra`**, even for a folder below the drawing's: `c:\d\sub\s100` (13 codes).
  `c:\d\sub\longer\s100` (20 codes) runs on into a second text record.
- A typed scale is in the name (`s50,1.5`, `s100,2,0.5`; the box takes "sx,sy or s").
- With 縮尺調整 (f = parent scale / linked scale, else 1): the two numbers (first record 9, 13) are
  lowest point × f, **not** × the typed scale. Width and height of the whole object (second record 10, 14) are
  box × typed scale × f. `lkfit`: 2000,1000 and 10200,9000. `lknofit` (tick off): 1000,500 and 5100,4500.
- After a restart the tick is on again: `lknofit` then shows its shapes at the same size as `lkfit`, but still takes off
  its stored 1000,500, so it sits 1000,500 further right and up.
- Base point (second record, offset 7, low 4 bits): same numbering as for texts, 0 to 8. With 0 done before and
  1, 3, 5, 6, 7, 8 now (`lkbase6`), all but 2 and 4, which earlier drawings cover.
  A point p of the linked drawing lands at (x,y) - numbers - R(angle) b + R(angle) S p, with b the base point's place
  in the box of stored width and height, and S = typed × fitted scale. `lkrtsc` (2 x 0.5, right top) and `lkrtfit`
  (1.5, fitted × 2, right top, 30 degrees) agree with the screen to about a pixel (83 units).

### Colours 8 to 15
色定義 changed colour 8 to 128,255,255. The drawing holds only the number 8. After the program was killed and started
again it was cyan. Whether a normal exit keeps the definition wasn't tried.

### Version 4
2.22 has no way to save an old version. It only has ﾌｧｲﾙ → その他 → ﾌｧｲﾙ変換(旧→新), which wasn't run.

### Still without a drawing
Double and sliding door; triple and tile hatch; the 17 option commands and other extras; paper A0, A1, A2; pairs for the
dimension settings (header 166 to 180); regular polygon.

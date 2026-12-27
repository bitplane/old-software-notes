# Screen steps for MTcad 2.22

Follow the time bands in [the narration](script.txt). Coordinates below are drawing coordinates in millimeters unless marked **screen**. Screen coordinates are measured from the top left of the 1100 × 800 capture before cropping. The menu names are the Japanese labels the operator will see.

For a typed point, move the pointer into the black drawing area, press `*` (asterisk), type `x,y` in the coordinate box, and press Enter. If the box opens with an old value, select it first with Home, Shift+End. Leave the box on screen long enough to read each pair in the early shots. For a right-click menu's options, right-click the black area while the first prompt is showing. End a run of double lines with a right-click after the last point.

## 00:00–00:52 · Show the result and start blank

Show the finished drawing at Home for the first lines, then cut to an empty sheet. Before the drawing take, start a new file with **ﾌｧｲﾙ → 図面 → 新規作成**. The `試用` button continues past the occasional trial reminder.

Open **その他 → 単位等設定**. Choose unit `mm` and precision `1`. Open **その他 → 図面枠** and set `1 / 20`, `A4`, and `横` (landscape). Click the left bottom `OK` button to keep the canvas clear of frame lines. Set color 7 (white) from the colored box on the toolbar and line type 1 (solid) in the adjacent box. Select `F`, the first snap button.

## 00:52–01:40 · Draw the outside walls

1. Open **線 → 二重線.**. Right-click at the `始点` prompt. Set `両端指示` (two endpoints), `中心` (centered), `連続` (continuous), `幅` (width) `150`, and `偏心距離` (offset) `0`. Leave `包絡` (joint cleanup) and `ｸﾞﾙｰﾌﾟ化` (grouping) clear. Click `OK`.
2. Type `600,700` → `4800,700` → `4800,3700` → `600,3700` → `600,700`. Right-click to end. Press Home (`全` on the toolbar) to fit the walls. Keep the first corner in view so the two loose ends are clear.

## 01:40–02:23 · Close the corner and join the partition

1. Open **線 → 包絡.** (last item) and right-click. Select `Ｌ字` (L), tick `対角指示` (two opposite corners) and keep the four matching boxes ticked. Click `OK`. Type `800,900` inside the lower-left corner, then `490,590` outside it. Both outlines should now close. A close crop on the corner works well.
2. Return to **線 → 二重線.**, right-click, and tick `包絡`. Keep the centered 150 mm width. On the same Home view, click the second snap button (line snap) at **screen (34,61)**, then the lower inside wall at **(468,737)**. The start is `2300,775`. Select the seventh snap from the left (perpendicular) at **(149,61)** and click the upper inside wall at **(468,152)**. The far point is `2300,3625`. The partition ends join the existing wall faces. The two points need those wall snaps for the cleanup to work.

## 02:23–03:14 · Cut the door openings

1. Select `F` and open **その他 → ドア.**, directly below the units item. Right-click at `基準点` (base point). Set `片開` (single), `反対` in the hinge column, `中心` (the point is the center of the opening), `する` under `包絡` (cut the wall), and `ｶﾚﾝﾄ値` (current color/layer). Put `900` in `幅`, `0` in `偏心距離`. Click `OK`.
2. Type the entry center `600,2100`. Change to line snap. When it asks `壁面1`, click the **inside** face of the left wall at **screen (135,466)**. For `壁面2`, click its outside face at **(104,466)**. The leaf lies on the lower jamb when open and swings into the boot wash. Hold after the second click to show the cut and the swing.
3. At the next base-point prompt, select `F`, right-click, change the width to `800`, and click `OK`. Type the partition opening center `2300,2800`. Select line snap and click the **washroom** face at **(484,322)** first, then the boot-wash face at **(453,322)**. The arc and leaf should project right into the washroom. Esc leaves the command.

## 03:14–03:58 · Try the trough, then move it

1. Select `F` and color 3 (cyan). Open **多角形 → 対角指示**, the two-corner rectangle tool. Type `900,1700` and `1800,2200` for the outer edge. The command repeats. Type `950,1750` and `1750,2150` for the rim inside it. Pause on the visible intersection between the swing and the cyan outline. Use the left-hand room in the crop.
2. Open **移動 → 範囲移動.**. Right-click for `ﾉｰﾏﾙ` (normal) and `完全包含` (fully enclosed). Clear the three boxes under `限定` for attribute filtering and keep `範囲指定時ｽﾅｯﾌﾟ` clear. Click `OK`.
3. Type `850,1675` and `1850,2230` for the selection box. At `基準点`, type `900,1700`. At the destination, type `900,1050`. The rim and outer edge travel 650 mm down, with both door swings still in place. The new extent is `(900,1050)` to `(1800,1550)`. Hold on this before the dimension shot.

## 03:58–04:47 · Put the sizes on

Press Esc, select `F` and switch to color 6 (yellow). Open **測定 → 寸法線.** and right-click. Use `単発` (single), `縦横` (horizontal/vertical), `飛出有` (projecting extension lines), `丸` (dot ends), `常時水平` (horizontal numbers), and `寸法線上` (above/beside the line). Set `文字寸法` to `115,145`, `小数桁数` to `0`, and clear `ｶﾝﾏ`. Confirm with OK.

For each row, type the first measured point, the second point and then the position of the dimension line. Keep the 900 and 100 readable in a close crop of the left room. The full view can carry the other numbers. The 100 follows the direction of the wall from the top of the trough to the level of the lower entry jamb.

| Dimension | First point | Second point | Placement |
|---|---|---|---|
| Entry 900 | `525,1650` | `525,2550` | `250,2100` |
| Inner door 800 | `2225,2400` | `2225,3200` | `1940,2800` |
| Setback 100 | `1575,1650` | `1800,1550` | `2060,1600` |
| Overall width 4350 | `525,625` | `4875,625` | `2700,380` |

## 04:47–05:25 · Letter the plan and save it

Use **文字 → 配置**. For each label, enter its text and `サイズ` (width,height), set `角度` and `文字隙間` to `0`, and choose `左下` for `配置基準` (lower left). Use the first font in the list and leave the vertical and curved text boxes clear. Click `OK` and type the insertion point. Esc leaves text placement before changing the words.

| Text | Color | Size | Point |
|---|---|---|---|
| DAIRY BOOT WASH | 7 white | `155,185` | `665,3990` |
| BOOT WASH | 7 white | `100,135` | `925,3230` |
| WASHROOM | 7 white | `115,140` | `3060,2040` |
| TROUGH | 3 cyan | `95,115` | `1050,1225` |

Press Home once the labels are in. Save under **ﾌｧｲﾙ → 図面 → 縮小ｲﾒｰｼﾞ付…** as `C:\d\bootwash.dra`. Use the short name in the visible filename box if the dialog is already in `C:\d`. Close on the drawing at Home with the cursor clear of the plan. See [setup and file checks](setup.md) for reopening and exporting after the take.

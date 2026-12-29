# AI-CAD 1.13: what has been explored

## For the writer
(Updated after the "finish" stage, 29 Dec; details under "Finish stage" at the end, and in review.md.)
**Tried:** entry, edit, insert, delete, browse, zoom 2倍 and 全体, list and pages, save, load, file delete, quit, PE-CAD export, line×line, line×circle, 3-point circle (all three checked by hand).
**Only from ai.doc / program strings:** 4–32倍, print marks by clicking, radial/open/3-D traverse results, most prompts of traverse screens, X-PLAN.
**Open:** circle×circle, 垂線(1)(2), 直線上の点 to completion; all traverses; 逆計算 to a result; printing output; drive change.

**Traps**
- After Z, entry goes on to the **name** of the next point, where f-keys are blank and f.10 does nothing. ↑ returns to 点番号; then f.10 = MENU.
- In the 登録 name box the old name stays and typing is appended (TEST + SURVEY1 → `TESTSUR1`); BackSpace 8 times first. Return saves at once and returns to MENU. Esc there left the box (typed letters then changed the drive).
- The file screens open with the **drive** box active; letters typed there change the drive. A wrong drive shows ディスク異常; type `C` Return.
- Nothing is loaded at start, though the header shows the last File[name] with 座標点数 0.
- In the delete box, Return means 実行 (confirmed by accident).
- A deleted point's name label stays on the plot until it is redrawn.
- **In DOSBox-X only (probably):** the menus start other EXEs by stuffing their name into the keyboard buffer and exiting. Only the first hop from `ai.bat` ran; later ones stop at `C:\>` with the old picture still on screen and the clock stopped. Type the name yourself (list below); points survive (via xyz.dat). Don't present this as program behaviour.

## Programs behind the menus (from the code; names typed into the key buffer)
`aicad` main → `ai2` traverse, `ai3` coordinate calc, `ai4` auxiliary, `ai5` route, `aid.bat` quit message.
`ai2` → `ai21`, `ai22`, `ai24` (probably 放射, 開放, 放射三次元) or back to `aicad`; `ai3`, `ai5` → `aicad`; `ai4` → `ai43` (PE-CAD), `ai44u` (X-PLAN, inferred).
Sub-screens show "Ver1.12" or "Ver1.13" depending on the EXE.

## Screen
Header: title, 座標点数 (point count), File[name], clock. Plot: points as circles with names, the selected one red; X up, Y right; cursor coordinates at top right in point entry. Right: menu panel. Below it ← ↑ ↓ →, 中止 (cancel), 実行 (execute). Bottom: ten labels for f.1–f.10, clickable.

## Main MENU (mouse) — shots/menu-and-file-screen.png
- [x] 座標 登録・修正: register / edit points
- [x] トラバース 計算: traverse calculation (submenu)
- [x] 座標 計算: coordinate calculation (submenu)
- [x] 補助 機能: auxiliary functions (submenu)
- [x] 路線 計算: route calculation, greyed (ai.doc: 開発中, not finished)
- [x] ファイル 処理: files
- [ ] 終了: quit. ai.doc: click, then confirm with 実行. Seen: ended with the お疲れさまでした banner.

## 座標登録修正 — shots/entry-loop.png, delete-dialog-traverse-menu.png
- [x] 点番号: the lowest free number is offered; Return accepts. Typing an existing number (`2` Return) selects it (red) and shows its values.
- [x] 点名, X=, Y=, Z= (標高, height, optional): value + Return. Return alone keeps the shown value. Entered P1 `100`, `200`, `10` → shown 100.00000 / 200.00000 / 10.0000.
- [x] Edit: select by number, Return past name and X, typed `261` for Y, Return, Return → saved value 261.
- [x] ↑ at 点名: back to 点番号.
- [ ] ↑ ↓ through registered points (ai.doc); ← → in a box.
- [ ] f.1–f.5 `2倍 4倍 8倍 16倍 32倍`: magnify around the mouse pointer (ai.doc).
- [ ] f.6 `全体`: show all points (ai.doc).
- [x] f.7 `一覧`: table 座標一覧表, 10 rows: No, Name, X, Y, Z (3 decimals). Buttons 印刷 (print), 戻る (back), ↓ ↑ (pages). 戻る tried.
  - [ ] 印刷; click on a name toggles white (not printed) / black, top line toggles the page (ai.doc).
- [ ] f.8 `挿入`: insert a point before the shown one (ai.doc; the first test saw it lead into the normal entry loop).
- [x] f.9 `削除`: box 確認 / 削除します with 実行 and 中止. Confirmed with Return: count 3 → 2, later points move up (P3 became number 2).
  - [ ] its 中止 button (the panel's 中止 outside the box does nothing).
- [x] f.10 `MENU`: back to the main menu (only from 点番号).

## ファイル処理
Opens with ドライブ変更 (drive letter box), ディスク残量 (free bytes; showed 2013265920 Byte) and a pie chart.
- [ ] f.1 `ﾄﾞﾗｲﾌﾞ`: change drive (the box itself was typed into: `A` → ディスク異常, `C` back).
- [x] f.5 `登録`: save. データの登録, name up to 8 characters, existing files listed below. Writes NAME.XYZ.
- [x] f.6 `読込`: load. データの読込 lists files; arrows move, Return loads at once and returns to MENU.
- [ ] f.8 `削除`: delete a file.
- [x] f.10 `MENU`.

## トラバース計算 (ai2) — shots/traverse-and-aux-menus.png
- [ ] 放射トラバース: radial (side shots)
- [ ] 開放トラバース: open traverse
- [x] 閉合・結合トラバース: closed / link traverse, greyed
- [ ] 放射三次元トラバース: 3-D radial
- [ ] 逆計算（半径指定）: inverse calculation, by radius
- [ ] 逆計算（点指定）: inverse calculation, by points
- [ ] 後方交会法: resection
- [ ] f.10 `MENU` (exits; see the DOSBox-X trap)

## 座標計算 (ai3) — shots/coord-calc-menu.png
- [ ] 直線と直線の交点: line–line intersection
- [ ] 直線と円の交点: line–circle
- [ ] 円と円の交点: circle–circle
- [ ] 3点円の中心・半径: centre and radius of a circle through 3 points
- [ ] 垂線（1）, 垂線（2）: perpendiculars
- [ ] 直線上の点: point on a line
- [x] f.10 `MENU`

## 補助機能 (ai4) — shots/traverse-and-aux-menus.png
Greyed: 座標結線 (join points), 座標変換 (transform), 座標データ送信 (send coordinates), 観測データ受信 (receive observations), 観測手簿作成 (field book).
- [x] PE-CAD変換 (ai43) — shots/pe-cad.png: 図面中心位置 X, Y (offered 110.000, 250.000 for points P1 100,200 and P3 120,300); 図面サイズ A0 **A1** A2; 図面の縮尺 1/500; 図面の傾き 0度; 標高無. f.1–f.5 zoom, f.6 全体, f.8 `ﾌｧｲﾙ`, f.9 `標高` (heights on/off, untried), f.10 MENU.
  - [x] `ﾌｧｲﾙ`: its own screen with ﾄﾞﾗｲﾌﾞ, 登録, 削除, 戻る. 登録 + `PECAD1` Return wrote PECAD1.ATZ (861 bytes).
  - [ ] changing centre, size, scale, tilt, heights
- [ ] 座標読込（X-PLAN）: import from an 牛方 X-PLAN planimeter (needs the instrument's data)

Also in ai.doc / strings: reading a CX3000. The author offered a longer manual by FAX only (NIFTY-Serve QZB13524).

## Finish stage (29 Dec)
Points used: square P1(100,100) P2(200,100) P3(200,200) P4(100,200) (X up, Y right).
- [x] ↑↓ browse at 点番号 (shots s05). f.1 2倍 centres on the pointer, f.6 全体 restores.
- [x] f.8 挿入 (insert.png): number stays, later points move up; name box pre-filled with dashes, typing goes in front (M1 → `M1----------`, seen twice). After insert, Return accepts 点番号, then name, X, Y, Z.
- [x] f.9 削除 中止 button cancels; Return deletes.
- [x] f.7 一覧: ↓ ↑ pages. Clicking a name / top line did not visibly toggle black/white (tried twice); one header click did turn a white row black. After an insert the last row was white until reload.
- [ ] 印刷 (print-button.png): uses printer BIOS INT 1Ah (AH=12h status), which DOSBox-X PC-98 lacks; button stays down; parallel1=file writes nothing. tools/prnhook.asm (a stand-in BIOS) broke the menu clicks / quit the program; not finished.
- [x] ファイル処理 f.8 削除 (file-delete.png): arrows, Return, 確認 削除します, Return: TEST.XYZ gone; stays on the delete screen. List is in name order.
- [x] 終了 (main menu), also f.10 in the main menu; Return in the box = 実行.
- [x] 直線と直線 (line-line.png): M1-P3 × P2-P4 = 166.667, 133.333 ✓. P1-P3 × P2-P4 → 交点がありません (once).
- [x] 直線と円 (line-circle.png): P1-P4, centre P4, R 50 → (100,150), (100,250) ✓.
- [x] 3点円 (three-point-circle.png): P1 P2 P3 → (150,150), R 70.711 ✓. Registering O1 adds point 5.
- [ ] 円と円, 垂線(1), 垂線(2), 直線上の点: forms opened or prompts read (calc-forms.png); 垂線(1) of P2 onto P1-P3 → 交点がありません (once). Not completed with a result.
- [ ] 逆計算(点指定): 器械点, 後視点 filled; 視準点 not entered. Other traverse items not run.
- [ ] X-PLAN / CX3000: not possible as a file import: they read the instrument over RS-232C (ai44u/ai44), and ai.doc gives no data format. CX3000 is not in the 1.13 menu.
- Settings: drive.dat (`D:` shipped, must be `C:`), sp.dat `40` (unknown), file.dat, xyz.dat. No settings screen but ドライブ変更.

## Traverse stage
Programs: ai21 radial, ai22 open, ai24 3-D (type at C:\> after the menu click). goto: clicks on menu items sometimes land one item off; check the screen. Traverse f-keys: f.7 登録, f.8 ﾌｧｲﾙ, f.9 印刷, f.10 MENU. ﾌｧｲﾙ: f.5 save (stays on the file screen; f.10 back), f.6 load. 器械点/後視点 are prefilled after a traverse; Return keeps them, typing inserts. Details and results in guide.md and review.md.

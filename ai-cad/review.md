# AI-CAD 1.13: review notes for guide.md

## Seen in the program
Guide walkthrough (entry, save, reload, 3-point circle); edit, insert, delete, list, files, quit, PE-CAD export; line×line, line×circle, 3-point circle, 垂線(1).
Traverses to a result, checked by hand: open (closed loop, loop with 10"/0.05 error, zigzag), radial (R3, R4 read on screen; R1, R2 entered, figures not read), 3-D (V1, V2). Open traverse: register, XYZ save; TRAV.2DK reloaded after restart.
45° report: refused for 45° × 135° (square diagonals; a second pair with other numbers); accepted for 0°×90° and 45°×90°.

## Prompts seen, no result read
逆計算 (both; no figures in the form), 後方交会法, 垂線(2), 直線上の点, 円と円.

## Open, worth a retry
- Radial and 3-D registration: Return at 登録開始番号 did not register (3 times); the guide's "then 登録 (f.5)" is from the button label, not seen working. In the open traverse Return registered.
- The emulator window vanished twice (after a save then a menu click; during 円と円 entry). Cause unknown.
- f.9 印刷 and 一覧 printing: DOSBox-X has no PC-98 printer BIOS.
- The guide's pc98.conf was not run in exactly that form; setkeys.com was assembled from the printed source.
- X-PLAN / CX3000 need the instrument.

## Reader
tools/aicad_read.py reads .XYZ only; .2DH/.2DK/.3D are described in guide.md.

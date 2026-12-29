# AMX 3D Zicon v1.1: explored (29 Dec 2026)

`[x]` tried in Caprice32 (CPC 6128), `[L]` only from the BASIC listing (ZICON+.RXM, lines given), `[ ]` open.

## Disc menu (line 870)
- [x] LOAD one File - reloaded after restart
- [x] SAVE one File
- [x] LOAD two Files (550-580) - see review.md
- [x] Change Drive - Execute A, Move B
- [ ] Catalogue Disc [L 1330]
- [ ] EXIT ZICON [L 1640]
## Utilities (1450)
- [x] TubeMaker - 3x1x100, 4x2x100x100, 8x2x50x100
- [x] Sketch - open run of two segments; extrusion: see review.md
- [x] SphereMaker - fails (line 1700 `GOSUB:`); "Division by zero in 140 / Ready" after Change Drive
- [ ] Edit (2010-2500) [L]
- [ ] Mirror (2200) [x in part: Move on X gave a mirrored triangle]
- [ ] Re-Origin (2360) [L]
## Status (1060)
- [x] menu opens
- [ ] the five New Val= prompts [L 640-720]
## Output (1070)
- [x] Screen (.zsc written)
- [x] Graphics - see review.md (line 1680)
- [ ] Epson Dump, Plotter, Colours [L 2410, 2430, 1510]
## Icons
- [x] rotate Z (5th), move right, bin (Move clears, seen), magnify X 200
- [ ] other rotate/move/distance icons [L 360-460]
- [ ] disc, auto centre, lasso, 1, 2 [L 470-540, 980, 1200-1300]
- [ ] Zicon logo / copyright box [L 780]

## Second pass (guide walk-through, 29 Dec), supersedes the marks above
[x] tried: catalogue, EXIT (Move resets to Ready), Sketch extrusion (Move x30, Cancel, Cancel, then "Z Value?" waits), Edit add/take/crush, Mirror X and save, Status Dist and Rot prompts, Graphics export, Epson prompt (Cancel), Plotter, Colours, auto centre, lasso, 1/2, move left, rotate 1st and 4th, copyright box.
[ ] open: Re-Origin (prompt closes, object does not move).
Screenshots: ~/work/cpc-amx-3d-zicon/pr/.

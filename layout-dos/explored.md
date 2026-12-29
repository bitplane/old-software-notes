# LayOut 4.0: what was explored (29 Dec 2026)

## For the writer
`guide.md` is written. Tried: every menu key, all prompts but those listed as open, save/restart/reopen in 4.0 and 3.0, both printers, .CSV, conversion of .LY3. Screenshot names are contact sheets in the work folder (`shots/S1`..`S29`), which may not last; the lasting pictures are in `testdata/`.
Traps found: decimal point in a size prompt (3.5 -> 305); Return at Function Menu asks to exit; no V (video) line on a just-created plan; dot-matrix names overwrite each other; .LY3 files are renamed to .LY4 by 4.0.

## Start and files
- [x] File list: number opens; `+` asks "To copy a current file, enter it's number or Return"; copy titled "COPY of Test Plan One" (S20); Return keeps the file (S27)
- [x] Folder without plans: no list, new plan made, "Select starting Sheet" (S23, seen twice)
- [x] New file name EL292105.LY4 (29th, 21:05); likewise EL292113, EL292122, EL292126
- [ ] More than 30 files, 26 sheets, full disk: manual only
- [x] Sheet selection: number; `+` asks "To copy a sheet, enter it's number or Return"; copy named "COPY of Sheet #  1"; blank "New sheet added" (S18); bad number "Number entered not valid" (S17)

## Function Menu
- [x] S F C D P L T I M, Esc "Exit LAYOUT (Y/N) ?" (S5); Return does the same (S13, S25)
- [x] Wrong key: "Key pressed not valid"

## Framework (F)
- [x] U edit, 8 characters ("centimetres" -> "centimet", S27)
- [x] R popup 1 Dble 2 Quad 3 Half 4 Qtr 0 Full (S2; Half, Quad used)
- [x] T popup Tick marks, Grid lines, not drawn
- [x] I "(max 120)" at Full
- [x] B Walls, Edges, none; doors and windows not drawn with Edges
- [x] H V: "(max 264)" at Full 640x480, "(max 66)" at Quad
- [x] D W: 1-6, "select Wall Top, Bot, Lft, Rht, or Clear entry", position, size (all 12 used, S10)
- [ ] D/W "C" clear: not tried; manual
- [ ] Other ratio maxima: manual's table

## Contents (C)
- [x] Letters A-Z; window keys N S P R I 1-6 C
- [x] N 14 characters; S, P; R popup 0, 30, 45, 60; C clears the block
- [x] 1-6: character edited in place, numeric "Enter the Inventory Item numeric value"; I steps through items (Esc skips one)
- [x] Size "3.5" -> 305, "12.5" -> 1205 (S26, S27)
- [ ] Signs and decimals in numeric items: only 125.50 tried; signs from manual

## Draw (D) and mouse mode (M)
- [x] C, F, P, M, Esc; T to grid lines (S26)
- [x] Letter at each positioned block; rotated boxes dotted at 640x200, solid at 640x480
- [x] Ins, Del, Tab, arrows, PgUp, End, PgDn; left, right, middle click; Return saves, Esc cancels (S14, S15, S26)
- [x] Del with cursor left of/above position: nothing changes
- [x] Right click before any position is set, cursor at 0,0: size read 147 x 373 (once, discarded)
- [ ] Home: sent in mouse mode but no picture of its own; manual

## Titles/Printer/Video (T)
- [x] T (30), S (20), P 1 Dot Matrix 2 Laser, V 1 640x200 2 640x480, columns: "(max 30)", "Press Character or Nuumber", title; total 66, column 6 shrinks
- [x] V line absent on a just-created plan (seen twice), there after reopening

## Output
- [x] Print sheet, dot matrix and laser; inventory print, dot matrix ("press Print or Esc")
- [ ] Inventory print on the laser setting; "printer not ready" second prompt (manual)
- [x] .CSV (testdata)

## Command line and 3.0
- [x] `LAYOUT /B` starts (beeps not checked, no sound here)
- [x] 3.0: file list, menus, framework, contents, titles, draw, new plan, save, reopen; eXit
- [x] 4.0 on a folder of .LY3: renamed to .LY4, bytes unchanged
- [ ] 3.0 printing, .CSV, mouse mode; the @.COM files on the 3.0 disk

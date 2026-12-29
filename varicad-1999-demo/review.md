# Review notes: guide.md (written 29 December 2026)

## Tried to the end
- **Flange example, steps 1-13**, in a freshly started demo: vyv, ram, zfo, ksr with typed points, rot with copies, und,
  mst (menu first, then pick), osy "Kružnic" (right click, then Esc), kdi, kho with @ (reads 70), tex, title block from
  Knihovny > Razítka, zin with lib\cfg\stand.ims. Step 14 (`pol`) was run once and picked a dimension ("Typ: kóta").
  Corrections made after running: mst order, osy confirm, where to click for kho, which preset folder holds stand.ims.
- **3D example, steps 1-7**, fresh start: 3hr, k placing, piz, zau, 3di, obj (81965.4 mm^3, centre 0,0,30), plb, e32,
  "ukončit, zůstat ve 2D", minimise/restore, kdi (⌀30). The dense title-block and 3D clicks were made at screen positions.
- `mpe` popup (button 2) and `mst` (button 3).
- Everything marked `[x]` in explored.md and listed as TRIED in explored-3d.md (earlier agents; not repeated).

## From the manual or the program's files only
Marked **[manual]** in the guide. Also: the command tables' English (translated from menu.cz, menu3.cz, commands.cz),
printing, parts list/archive beyond `zin`, assemblies, most calculations' inputs, macros, key list (fkeys.cz, ctrlk.cz),
selection letters, settings not opened. `[manual]` marks were not each checked against the manual line by line: where a
prompt is quoted beside one, it came from the screen.

## Not tried / open
`otv` (dialog filled, circle mode: second point not accepted; clicks, Enter and typed points tried; row mode was never
really selected in the finish pass), `stx`, `ztx` after its menu, `ptx` final step, `vmn`, `smn`, printing, IGES import,
sections' cut-body selection, surface development, calculations other than bearings.
The `[manual]` phrase "A symbol library is saved together with the drawing, which the demo refuses" is an inference.

## Seen only once: retry
UPG message; "3kp" unknown command; `!razkus` refused; spline, gra, mno results; `exa3` writing `lib\list1.arc`;
e32 black screen cured by minimise/restore; 3D rotate/mirror/enlarge numbers; `zrc` plain mirror.

## Sibling versions
The 1997 and 1998 installers were unpacked (InstallShield 3 archives, not run) and `lib\commands.cz` compared:
354 / 391 / 435 commands (1997 / 1998 / 1999). `otv` and the interference commands are new in 1999;
e32n, epa, kpa, rkk, rkr, rrh, rro, rrr, tpa exist in 1998 and not in 1999. The guide describes 1999 only.

## Proofread against the 1998 findings, tried in the running demo (29 December 2026)
Corrected: snap keys (the key is the point, no click; flange steps 10, 12, 13 reworded accordingly); mvr moves to the
picked item's layer, not the current one; ptx steps; ili joins into a path. Confirmed: vzd output, ulj refusal, e32
first dialog. Already right from earlier passes: Shift+F keys, ubl and "do dxf" refusals, 3kj fields z,x,y,x1,y1,x2,y2
(differs from 1997/98), end of e32.
Open: whether zin writes `name.inf` and reads it back in 7.0 (1997 and 1998 do); the guide's sentence is [manual].

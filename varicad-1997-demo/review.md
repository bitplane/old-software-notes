# Review: guide.md (5.1), proofread in the running demo (release 5.1-2.1), claude-sonnet

The guide is now hand-edited: do **not** run tools/mkguide.py again, it would overwrite it with 1999 text.

## Checked by script
Every command name against lib/commands.cz and the menus; quoted messages against the program files; the appendix
tables against menu.cz and menu3.cz (all rows match, no menu command missing).

## Seen
All 2D and 3D top-level menus; flange steps incl. mst, osy, kho, tex, Razítka, zin up to the reference point; box, 3di
dialog, obj, plb, e32 to its last menu; dialogs of 3va 3ku 3kj 3tr 3kt 3ko; 3kp refused; mno, ekv, vlo, nvs, _info,
mvk, asr first prompt, pol and 3di "not found"; save and quit refusals; dxfin by hand and three of its DWB reopened.

## Found wrong (all from the 1999 text)
3di and every basic-body field list; 3D parts libraries and the .arc parts list (not in 5.1); assemblies (manual: not
supported); e32 steps; layer "text" missing; empty click may start a selection window; placing and selection keys.

## Open
zin: one attempt left the title-block cells empty. No hole was confirmed by volume (tool placement in 3di). ep3, rp3,
spt, rte, fillets and placing are from the manual only, as are most 2D editing steps. obj at default precision gave
100195 mm3 for a 96000 mm3 box. Inside submenus compared by file, not on screen.

## Second proofread (against the 1998 findings), tried in the running demo
Corrected: snap keys (the key is the point, no click); Shift+1..10 is Shift+F1..F10 (Shift+1 types "!"); mvr moves to the
picked item's layer, not the current one; ptx steps; ili joins into a path; added refusals of ulj, ubl and hks "do dxf",
vzd output; `.inf` IS written by zin (vykresy\name.inf) and read back after a restart (the guide said none).
Not re-checked this time: 3kj fields and the end of e32 (guide already agrees with 1998, seen by the first proofread).
The zin reference-point step (texts drawn in the block) is still [manual].
Driving: stand.ims and Ano move with the mouse (dialogs centre on it): zin at 450,350, cfg 262,171, stand.ims 511,389,
Ano 379,385, NÁZEV 268,250, OK 395,510. A dialog missed by a click hides behind the main window and the program seems hung.

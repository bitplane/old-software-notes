# Driving GFA-DRAFT plus 3.13 for test drawings

Work folder `~/work/gfa-draft`: `st/` is drive C: (the disk's `GFADRAFT` folder in it, drawings in `st/T`), `scripts/` a copy of `tools/`. In `st/GFADRAFT/GFADRAFT.INF` the image and symbol directories point to `C:\T\`. Hatari with the EmuTOS 1.3 1024k image, display :518, all inside `tools/box` from the workshop root.

- `tools/make.py NAME...` draws the recipes of `tools/recipes.py` (later definitions of a name win; `WMOVE` came from `WMOVE3`, `SYMMOVE` from the last `SYMROT`). `tools/reopen.py NAME...` restarts, reads each and pictures it with the selector's file name.
- Menus: click the title, move along the bar a little, then to the item, press. While a selection window is active a click on a title ends the window: slide over the title instead (Window drops; for Symbols come from Window).
- Screen to mm at the start view: x = (px - 71) / 2, y = (397 - py) / 2.
- A window operation: drag the window, click the icon in the right-hand column, drag the floating result where wanted, left click once, right click. A right click in EDIT brings the last function back.
- Allow about 30 s a drawing; one `make.py` run of more than 10 is likely to pass a 10 minute limit.

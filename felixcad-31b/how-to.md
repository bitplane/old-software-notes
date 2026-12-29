# Running FelixCAD 3.1b (Wine, in the box)

Everything runs through `tools/box`; the program itself through `tools/sandbox` (no network). Work folder `~/work/felixcad-31b`.

## Set up
1. Copy the installed, never-started prefix `wineprefix_fresh` to `wp` in the work folder (`cp -a`, 1.5 GB). No Z: drive.
2. **Add the missing profile folders** or file dialogs are empty and OK does nothing: `Desktop Documents Downloads Music Pictures Videos Favorites Contacts Links "Saved Games" Searches` under `wp/drive_c/users/ACCOUNT` (the account name the prefix was made under; pass the same name as `PREFIXUSER`).
3. `mkdir wp/drive_c/T` for drawings.
4. Copy `notes/tools/*` to `s/` in the work folder, and make `sh/` for screenshots.

## Start, drive, stop
    tools/box bash W/s/start.sh 14          # Xvfb :104, openbox, FelixCAD (no Wine desktop)
    tools/box W/s/x "c 513 427" "w 7"       # OK on the evaluation box
    tools/box bash W/s/max.sh               # move and size the window to 1022x735 at 0,0
    tools/box bash W/s/hist.sh              # after TSCREEN: put the history window at the right
    tools/box W/s/x "n LINE" "n 1,1" "n 5,3" "n" "k Escape" "s 01"
    tools/box bash W/s/stop.sh
`x` operations: `c X Y` click, `d` double click, `r` right click, `k KEYS`, `t text`, `n text` (then Return), `w SEC`, `s NAME`.

## What works and what doesn't
- **Pull-down menu items are greyed** once a drawing is open (all of Draw; in File: Save, Save As, Save All, Print, Close). Same with and without a Wine desktop, child window maximised or not, and in Windows 98 mode (set in `wp/user.reg`, left on). Type commands, or use the toolbar.
- **TSCREEN** opens the Command History window: all prompts, verbatim. Read results there.
- Type `(setvar "FILEDIA" 0)` to make NEW, OPEN, SAVEAS ask for names at the command line (`C:/T/name`; the extension picks the format). Set 1 again for the dialog with the format list.
- **AutoLISP works**: `(load "C:/T/gen.lsp")`, `(command "LINE" "1,1" "5,3" "")`. `tools/gen.lsp` holds the functions that made most of the test drawings (run g2/g3 style functions; delete existing files first or it asks to overwrite). TEXT, HATCH, LAYER, INSERT, PARTDEF, LINETYPE open dialogs even from Lisp; `txt.sh`, `hat.sh` click through them (coordinates for 1024x768).
- In the TEXT dialog, typed X/Y were ignored (text went to 0,0): leave Interactive on and give the point at the command line.
- Text fields: Ctrl+A does not select; use `End`, `shift+Home`.
- `reopen.sh FILES...` opens each file, screenshots it, closes it. `dx.sh` exports DXF. `exp.sh NAME N` saves in the Nth format of the list.
- A stale `.FLK` lock stops a file opening ("File ... locked on ... by NAME!") after a hard stop: delete that one `.FLK`.
- Evaluation: 30 days, first start 29 December 2026 in the original prefix; clock not touched.

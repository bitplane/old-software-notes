# Richpeace Garment CAD V8.0 Free Edition: how to run it here

Work folder `W=~/work/richpeace-garment-cad` (Wine 11 prefix in `$W/wine`, program in `C:\Richpeace CAD V8`).
Scripts are in `notes/tools/`; copies live in `$W/scripts/`. Display :112.

    tools/box bash $W/scripts/display.sh          # Xvfb :112 + openbox
    tools/box bash $W/scripts/run.sh              # RP-DGS.exe (design + grading); run.sh rp-gms.exe for the marker program
    tools/box bash $W/scripts/x.sh click X Y shot NAME     # drive; also rclick, move, key, type, wait, wins
    tools/box bash $W/scripts/stop.sh             # stop the program
    tools/box bash $W/scripts/stop-display.sh     # stop all

First install: `install.sh` (InstallShield: Next, Yes, path `C:\Richpeace CAD V8`, plotter "Other", Finish); unpack the rar with `unar`, not 7z.

## Traps
- **Black canvas:** in the box Wine 11 picks EGL and the DGS canvas stays black. Apply once per prefix:
  `wine regedit egl.reg` (notes/tools/egl.reg sets X11 Driver UseEGL=N). `run.sh` takes PFX=name for another prefix.
- Run in a Wine virtual desktop (run.sh does). As a plain window the canvas stays black/stale.
- The canvas starts black until a right-click on it; dialogs leave black patches until the next redraw.
- Just after a start the first File click may be lost.

## Help and resources as text
    python3 -I notes/tools/hlp.py "RP-DGS.HLP" gbk > dgs-help.txt    # Chinese; topic titles are lines starting ##
    python3 -I notes/tools/lan.py DGS_En.LAN > dgs-res.txt           # English menus, tooltips/prompts, dialog texts
The made files are in `$W/txt/` (dgs-help.txt, gms-help.txt, dgs-res.txt, dgsexe-res.txt).
`RP-DGS.HLP` is the maker's manual in Chinese; nothing in the program opens it (Help menu has only About).

## Driving (learned while exploring)
- Screen 1280x960 in the virtual desktop. At the default view 10 px = 1 cm. Canvas about x 84-1214, y 83-940.
- Keys: Ctrl+N new, Ctrl+O open, Ctrl+A Save As, Ctrl+S save, Ctrl+E size table, F intelligent pen, S rectangle, W scissors.
- `save.sh NAME` saves as `C:\t\NAME`; `reopen.sh NAME...` opens `C:\t\NAME.dgs`, screenshots, and exports ASTM for 02-06.
  `tips.sh PREFIX x y ...` makes a sheet of tooltips.
- File name fields: click in the field, End, Shift+Home, then type (they are prefilled and typing inserts).
  Overwriting asks "File already exists. Do you want to replace it?".
- Toolbar flyouts (small triangle): hold the button 1.5 s, release, click the item.
- Colour / line-type drop-downs paint black: choose with arrow keys and Enter.

The copies in notes/tools need SHOP (the workshop folder) set, e.g. `tools/box env SHOP="$PWD" bash $W/scripts/run.sh` from the workshop.

More scripts (second agent): `open.sh FILE` (opens C:\t\FILE in RP-DGS), `box.sh x1 y1 x2 y2` (rubber-band drag), `shot.sh NAME [geometry]`.
- A tool drag needs: click the point, move, click. A free line: click, click, right-click, Enter (after right-click toggled to free mode).
- The Z key did not switch away from the Eraser: click the toolbar icons.

- Send function keys to xdotool by keycode (F1-F10 = 67-76, F11 = 95, F12 = 96): by name they arrive with Alt, so
  "F4" closes the program. After stopping one program wait a few seconds before starting the other, or the screen stays black.
- Marker: Limit rotation / Limit flip (left column, 16,225 and 16,255) start pressed and block the turn keys.
- Menu and toolbar positions, a batch harness (load, shot, sheet): p2/lib.sh in the work folder.

## Found while making the second test set
- **Chinese (code page 936) in Wine:** in the box `localedef -i zh_CN -f UTF-8 $W/loc/zh_CN.utf8`, then inside the sandbox
  `export LOCPATH=$W/loc LANG=zh_CN.UTF-8 LC_ALL=zh_CN.UTF-8` before `wine`. Typed Chinese then arrives; dialogs move a few px.
- Rectangle (S): click, move the pointer the way it should grow, type width, Enter, height, Enter.
- Typed line: free mode, click, click, right-click opens "Length and angle". Straight polyline: hold Shift while clicking.
- Opening by typed path: File > Open, clear the name, type `C:\t\NAME.dgs`, Enter; check the title bar.
- Scripts of that run: `~/work/richpeace-garment-cad/scripts/` (lib.sh has new/load/sav/rect/txt).

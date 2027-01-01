# GFA Draft 2.0 (French, Atari ST): how to start, drive, stop

Hatari, mono ST monitor (640x400), 4 MB, EmuTOS 1.4 (US), C: is a folder filled from the disk image with `mcopy -s -m -i image.st '::*' c/`.
Everything runs in `tools/box`, the emulator inside `tools/sandbox` (no network). Scripts in `notes/tools/`:

    W=~/work/gfa-draft-20-fr        # holds c/ tools/ shots/ st/
    tools/box timeout 90 bash $W/tools/start.sh mono 'C:\GFADRAFT.PRG'   # display 224 (GFA_DISPLAY), work folder GFA_WORK
    tools/box timeout 90 python3 $W/tools/drive.py home t:NAME k:Return  # inside a script, mostly
    tools/box timeout 30 bash $W/tools/stop.sh all

Printer and serial output to files: `export EXTRA="--printer $W/st/printer.prn --rs232-out $W/st/plot.hpgl"` before start.sh.
(Without the second argument the desktop appears; start.sh takes another TOS image as third argument.)

## Driving
- After start (about 10 s) a GEM file selector asks for the drawing's name. Type it, Return. A new name starts an empty drawing.
  **Cancel drops to the desktop.** The area stays grey until the first click.
- `drive.py home` once after every start, so that the pointer position is known.
- Screen to drawing at the start view: `px = 4*x_mm + 1`, `py = 376 - 4*y_mm` (origin bottom left). `C:x,y` clicks at millimetres.
- Menus drop when the pointer reaches the title row; `u:TITLEX,ITEMY` picks an item. Positions:
  - Menu 1 titles: Fichiers 103, Lignes 176, Fenêtre 244, Symboles 319, Options 396, Image 462, Menu 511.
    Items are 16 px apart from y=28 (separator lines and grey headings count as a row).
  - Menu 2 titles: Imprimante 112, Table trac. 212, Définitions 316, Etat 392, Fin 445, Menu 487. Items from y=30.
- Right click ends a command. The word at the top right of the menu bar shows the mode (EDIT, LIGNE, ...).
- A file selector keeps the last name in its field: press Escape (GEM clears the field) before typing another.

## Helpers that worked
- Drag to draw: `g:x1,y1,x2,y2` (waits built in; a quick drag is ignored by the program). In circle/window commands hold-drag-release, then `c:` to fix, `r` to leave.
- Run `home` again after typing text (the program moves the pointer). Wait 2 s before clicking in a dialog.
- Load inside a session: `r u:103,44 w:2 c:357,233 w:2 k:Escape t:NAME k:Return w:4`.
- Delete image: `u:462,108 w:1 c:277,233`. Dialog buttons: Démarrer (OK) 275,231; Interface RS 232 368,231.
- A long script (more than 2 minutes) needs a longer `timeout` both in the box and on the call.

## Added by the second session
- The first file selector can take 25 s on a loaded machine: compare a crop of its title before typing (keys sent earlier are lost, later clicks land in the selector).
- Menu picks need waits: move to the title, wait 2 s, move to the item, wait 1 s, button down, 0.2 s, up. Check the mode word.
- Atari mouse is relative: under load the pointer drifts from where drive.py thinks it is. `home` before each important click. Pause (kill -STOP) the emulator between scripts.
- Run `tools/box timeout 175` with a call timeout of 179000 ms, or the call goes to the background.

## The finer test drawings (testdata/fine)
`tools/fine-lib.sh` holds shell functions for each menu and box (line type and width, circle, segment, arc, hatch, dimension, text, window, symbol, whole-picture moves); its positions are the ones that worked. `tools/fine-open.sh NAME...` boots once and opens each file through the program's own selector with a picture. In it the emulator's work folder is `~/work/gfa-draft-20-fr` (inside the box) with `c/` (the disk) and `tools/`.

- Image > Effacer image between drawings gives a clean file; line type, width and text settings stay.
- Propriétés ligne, Choix des couleurs and the other boxes with several buttons have to be clicked.
- With Direction préférent. on, the program moves the pointer itself and relative-mouse driving loses its place.
- Check every drawing with the reader: a click is now and then lost (a three-point outline came out as one line).

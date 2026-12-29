# ARCADE 1.2 (Atari ST): how to run and drive it

Hatari 2.6.1, EmuTOS 1.3, ST, 4 MB, mono 640x400. The program runs from a GEMDOS hard disk folder (C:), which is
fast; no floppy needed.

## Start (in the box)
    W=~/work/arcade-atari; mkdir -p $W/scripts
    cp programs/arcade-atari/new/notes/tools/{start.sh,d.sh,drive.py} $W/scripts/
    tools/box bash $W/scripts/start.sh        # settings: N (display, 128), WORK, SHOP
start.sh copies ARCADE/ out of the disk image into WORK/st once and changes `A:\ARCADE` to `C:\ARCADE` in
ARCADE.PFD (default folders) and in the sample drawings. It starts Xvfb and Hatari. Wait about 20 s.

## Drive
    tools/box bash $W/scripts/d.sh "c X Y" "c X Y 3" "m X Y" "k KEY" "t TEXT" "w SECS" "s NAME"
Screen coordinates are 1:1. Drawing area: x = 19 + 20 px per cm, y = 35 + 20 px per cm (at the start zoom).

Start-up: file selector: Cancel (326,360). Then click the drawing area (320,200) to clear the title picture.
Layer button B1 (13,388): click twice (show, then make active). Tool buttons start at x 245, every 24 px.

Stop: in the box `echo 'hatari-shortcut quit' > ~/work/arcade-atari/hatari.fifo`, then kill the Xvfb in xvfb.pid.

## Traps when driving
- Menus work, but click the entry at once (see `tools/menu.sh`, `menuq TITLEX ENTRYY`; titles: Datei 107, Auswahl 171,
  Einstellungen 267, Objekte 363, Zoom 423, Hilfe 475). Check the screenshot: a menu left painted means the click went
  into the drawing; retry. Never open a file selector over a painted menu.
- `tools/menu.sh` moves the pointer by relative motion only (`home` first), so it works with any ROM; `drive.py`
  reads pointer addresses of EmuTOS 1.3 only. Its `boot ROM MB` takes images from WORK/rom.
- Save layer: key `j` (lower case), then click the layer button, then the name, Return.
- While the text tool A is chosen, every key goes into the text, not to a command. Choose another tool first.
- A shape in progress takes every click, also one on a tool button, as its next point. Finish it first.
- Sample drawing HAUS.ZNG failed to load from the hard disk folder ("Eine Datei mit diesem Namen ist nicht vorhanden !"
  then "Beim Laden der Zeichnung ist ein Fehler aufgetreten !"), probably because of the umlaut in KüCHE.SMD.
- Keys are read when the pointer is in the drawing area.
- Right button on a selection = move mode until a left click. Keys are ignored while a shape is in progress.
- After `j` + layer button + name, click in the drawing area before the next key or button.

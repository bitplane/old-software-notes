# ARCADE 1.2 guide: review notes

## Checked against the running program (second pass, 29 December 2026)
- The first-drawing walkthrough, start to finish, with quit, restart and reopening: works. Added the step "click in the
  drawing area after saving a layer" (the save mode stays on until then).
- Both line tools (stored identically, free angles), both polygon tools (same closing, same records), right button
  dropping an unfinished polygon (seen twice), shape in progress swallowing clicks and keys.
- Select (click on outline, box drag), move (right button, then left click), copy (Insert and tool 11; 1 cm offset seen
  in a saved file), delete (Delete and tool 12, no question).
- Symbol file HAUS.SMD: load into S1, symbol screen, one symbol placed.
- x, c; tool 15 window (sheet format A4 hoch, dragging the visible part, Ok); switches 16/17 change EIN/AUS.

## Was wrong before
Tools 11/12 were called deletion functions (11 copies); tool 15 is also the sheet format window; status line also shows
the selection size.

## Third pass (29 December 2026): the menus
- Cause of the "hang": not the ROM alone and not the click length. EmuTOS 1.3 (1024k) and 1.4 (512k us) behave the
  same, ST with 1, 2 and 4 MB opens menu dialogs. Menus work when the entry is clicked at once; when the pointer rests
  below the title line, ARCADE redraws status line and crosshair over the open menu and the click goes to the drawing.
  Press-drag-release fails too. No Atari TOS and no 192k/256k image in the workshop. etos512de: same key results.
- Verified through the menus: drehen (90° ccw), horizontal and vertikal spiegeln, verbinden (one click selects both),
  Informationen, Zeichnungsformate, Objekte kopieren, Bildebene laden (load mode).
- Verified by key: up/down arrow zoom, Clr Home = sheet window, `-` + B1 hides a layer.
- Keys with no effect on a selection: `*` `(` `)` `+` (US ROM), `(` `*` `Ä` (German ROM), keypad `*` `+`.

## Open (reachable by menu, just not verified)
- Auseinanderbrechen: not tried. Nach hinten: tried twice, menu click missed both times. Verändern: taken once, no
  visible effect; try again with other object attributes set.
- Switches 16/17 (snap?): same position readout with EIN and AUS at one pointer position.
- Dragging a handle to resize; left/right arrows away from the top left corner; tool 15 size arrows and slots 0-9.
- Symbol screen editing and saving symbol files (only the placing was done, second pass); delete files; save all.
- Sample HAUS.ZNG: "Eine Datei mit diesem Namen ist nicht vorhanden !" again; cause (umlaut in KüCHE.SMD?) unproven.

## Only from the program's texts
Menus and keys not listed above, symbol screen menu, copy and print dialogs, messages.

## Seen once
Deaf file selector after a dead menu; rotate's fixed corner; digit keys switching layers; meaning of DW; symbol placing.

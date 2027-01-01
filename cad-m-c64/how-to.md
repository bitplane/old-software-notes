# CAD-M in VICE: start, drive, stop

VICE 3.9 `x64sc`, in the box, display 147. ROMs: see `info.json` and `sonnet-batch/c64.md`.

1. In `~/work/cad-m-c64`: copy `original/*.d64` to `disk.d64`, the four ROMs to `roms/`.
   For room to save, delete files CAD-M does not need from the **copy**:
   `c1541 -attach disk.d64 -delete NAME` for `presenter`, `copier`, `ps hobbies`, `ps names`, `music`, `features`.
   (Do not delete `co2r`, `co2z`, `co2p`: CAD BOOT then stops with `?FILE NOT FOUND ERROR IN 540`.)
2. `tools/box bash programs/cad-m-c64/new/notes/tools/start.sh` (autostarts `cad boot`).
3. Wait 8 s, warp on (Alt+W) for loading; at the title `1. LOAD CAD-M` press `1`; warp off after about 25 s.
4. Drive: `tools/box bash .../notes/tools/drive.sh CMD...` (list of commands at the top of the script).
5. Stop: `drive.sh quit` (Alt+Q). Never kill VICE after a save: the file stays unclosed (`*seq`).

A drawing made by script, saved and read back:

    drive.sh pt:-4000,-2000,0 pt:4000,-2000,0 pt:0,4000,0 a:enter w:3 save:tri
    drive.sh quit
    tools/box c1541 disk.d64 -read "tri,s" tri.seq

## Driving the program

- Keys must be held about 0.12 s. Joystick in port 2 on the keypad: `/` up, `*` down, `-` left, `+` right, Enter fire.
- MENU #1 is a 3x3 block around CURSOR; push toward the item and press fire (`a:NAME`). The menu cursor goes back to the middle when fire is released.
- MENU #2 is a 5-column list; the menu cursor stops at the edges, so `m2:NAME` goes to a corner and counts from there.
- Held commands (CURSOR, SLIDE, ROTATE, MAG, CLOCKWS): choose the item, keep fire down, push (`h1:cursor:down:0.6`).
- Exact positions: `xyz:X,Y,Z` uses COORDS. The six characters of each value (sign and five digits) are typed; the field then moves to the next one by itself; RETURN ends.
- `sel:X,Y,Z` makes a polygon flash (O & + at that point, then PUT PNT). O & + starts at the BIG FLASHING POINT if one is showing, so `sel` first gives `-` (minus).
- The name field of the disk menu keeps the last name; typing a shorter name leaves the old end (`T2FACEL2`). `save:` pads with spaces.
- A new file stays `*seq` in the disk image until the drive is used again or VICE is quit.
- 29 Dec, later: `tools/drive.sh` fixed: column 3 of MENU #2 was counted one line low (colchg, face1, face2, abface), joystick
  steps and key taps are longer, and `t:` can type `"` and `:`. The CBM key is Tab in VICE's default layout (CTRL is left Ctrl).
- With the host busy, a script of several edits takes 2-3 minutes an edit; keystrokes can be lost, so look at each result.

## Scripting it without lost keys (31 Dec 2026)

- Start VICE with `-remotemonitor` and send `keybuf \xNN...` for every menu move (PETSCII 0x91 up, 0x11 down, 0x1d right,
  0x9d left, 0x0d RETURN) and for all typing (COORDS, names, notes). CAD-M reads them from the KERNAL buffer, so none is lost.
  Only "choose" has to be a real key: hold joystick fire (keypad Enter) about 0.3 s. A fresh VICE for each drawing.
- A VICE snapshot (`dump`, then `undump`) of CAD-M does **not** work: after restoring it, COORDS takes no input.
- In MENU #2 the highlight stops at the edges: from anywhere, 5 lefts and 13 ups (or downs) reach a known corner.
- NEWCOL takes a while to follow the keys; end it with fire, then RETURN twice.
- Saving 144 polygons takes over a minute on the true-drive 1541.

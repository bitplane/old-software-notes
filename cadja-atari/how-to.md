# Running and driving CADja 1.2 demo (Atari ST)

Everything in the box. Display 163 (`CADJA_DISPLAY` to change), work folder `$HOME/tmp/oc-learn-cadja-atari` as seen
in the box (`CADJA_WORK`). From the workshop folder:
```
S=programs/cadja-atari/new/notes/tools
tools/box bash $S/start.sh          # unpacks the zip to <work>/disk, starts Hatari, clicks NEU and O K  (bare: don't)
tools/box bash $S/d.sh cmd:2 p:20,100 p:80,100 w:1 cmd:80 w:2 s:pic
tools/box bash $S/stop.sh all
```
Hatari 2.6.1, mono ST, 4 MB, EmuTOS 1.4 US, C: a host folder. Screenshots in `<work>/run/shots`.

## drive.py commands (full list at its top)
- `cmd:N` returns to the menu (right click) and clicks icon N of `explored.md`; `n:N` only clicks (menu must show).
- `p:X,Y` click at sheet millimetres (A4 landscape at full view: 1.75 px/mm, origin at screen 0,400).
- `c:X,Y,3` right click at screen pixels. `t:`, `k:`, `w:`, `s:name[,x,y,w,h]`.
- `asc:NAME` empties the drawing, imports `C:\T\NAME.ASC`, redraws; pictures `NAME_load.png`, `NAME.png`.

`SPEED=1 SETTLE=.5` (environment of drive.py) on a busy host: with the defaults clicks landed icons off.
`SETTLE` (pause after a pointer move) was added for this. The walkthrough in guide.md ran cleanly that way.

## Import test files
`python3 -I $S/mkasc.py OUTDIR`, copy the `.ASC` to `<work>/disk/T/`. After each start open the selector once and go
into folder `T` by hand (`cmd:151`, click the folder, Cancel or load): `asc:` expects the selector to stand in `C:\T`.

## Traps
- Give each click and command time (`w:`): clicks sent right after a move or a menu change are lost. `p:` already waits.
- If a file selector is left open or an alert is up, `menu` / `cmd:` fail: take a picture and click the button.
- The selector remembers its folder; Escape empties the name field.

- Undo key: `k:Undo`. Number fields: cursor is before the default, so `k:Delete` (once per digit) before `t:`;
  Escape there is an error. Dialog boxes: `k:Return` for the heavy button, else `c:X,Y`.
- A typed file name sometimes arrives wrong on a busy machine (`Datei existiert nicht`): `k:Return`, then
  `cmd:151 w:3 k:Escape w:1 t:NAME.ASC w:1.5 k:Return w:5`.
- `mkedit.py OUTFILE` writes `EDIT.ASC`, a starting drawing for trying edit commands.
- To see what the program does with files, add `--trace gemdos --trace-file <work>/run/gemdos.log` to Hatari.

`cadja_asc.py FILE.ASC` reads the ASCII format.

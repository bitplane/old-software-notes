# Running Technobox Drafter light 2.0 (Atari ST demo)

Hatari, mono ST, 4 MB, EmuTOS 1.4 US, C: a host folder, hidden display :141, all inside `tools/box`. Run from the workshop folder.

```
tools/box bash programs/technobox-drafter-atari/new/notes/tools/start.sh        # "desk" as argument: GEM desktop only
tools/box bash programs/technobox-drafter-atari/new/notes/tools/d.sh CMD...     # commands listed at the top of drive.py
tools/box bash programs/technobox-drafter-atari/new/notes/tools/stop.sh all
```
Work folder `~/work/technobox-drafter-atari` (`c/` = the Atari's C:, shots in `run/shots`). `TBD_WORK` changes it, `OLDCAD` the workshop path. The program is `C:\TBDRAFT\TBDRAFT.PRG`, started by `--auto`.

## Driving it
- Positions are pixels of the 640x400 screen. Send `m:200,200 w:0.3 home` now and then: the pointer position drifts and clicks then miss (seen: a sheet-size click landed on the neighbouring button).
- **Menus drop on hover:** `m:75,60 m:75,8 w:2 c:75,8` opens `Datei`; click the entry. With no drawing only `Neu`, `Laden`, `Ende` are active.
- **Keys:** `k:Control_L+n` new, `+l` load, `+s` sichern, `+q` end. `Überschreiben?` after Sichern: `Ja` 278,248 (asked even for a new drawing, because `Neu` already makes the file).
- **Typed points:** choose a tool, wait 1 s, then `t:x w:0.8 t:=20,y=30 k:Return`. A field `Befehl:` opens on the first key; typing too soon after the click loses it. A bare `20,30` gives no point.
- **Menu shortcuts** are Alternate or Control keys (`k:Alt_L+l` long dash, `k:Alt_L+5` pen 5). Text typed bare opens the `Befehl:` field and is for points.
- Toolbox icons: columns x = 36, 60, 84, 108, 132; rows y = 73, 97, ... 361 in steps of 24. A right click does not end a chain: choose another icon.
- `Neu` dialog: name field has the cursor; `O K` 408,281.
- Each save or load takes 2-5 s; a script of several drawings runs into minutes: run it in the background.

## More traps when scripting
- **A name that exists:** `Neu` asks `Überschreiben?` after `O K`; answer `Ja` 278,248.
- **Unsaved changes:** `Neu` first asks `ZEICHNUNG BEENDEN: Möchten Sie die Zeichnung sichern?` (`Abbruch`, `Ja`, `Nein`); an unanswered box swallows the next clicks.
- Type slowly (`drive.py` waits 0.09 s per key). Faster typing lost characters (`test` arrived as `tst`).
- Load by name: `k:Control_L+l w:2 k:Escape t:NAME.TDR k:Return`.
- Menu titles x: Datei 70, Blatt 135, Parameter 205, Linie 275, Text 340, Symbol 385, Maß 435, Schraffur 500. Open with `m:X,60 m:X+5,8 w:2`, then click the entry: first entry y 31, then 16 px per line (a separator counts as a line).
- `^` in a menu is Control, the other sign is Alternate (`k:Alt_L+l`).

## Restarting and loading
- Run one emulator only: a second `start.sh` without `stop.sh` puts a second window on the display and input goes astray.
- On a fresh display the first menu hover often fails. Do `m:75,60 m:75,8 w:2 c:75,8 w:2 c:300,300` once, make a throw-away drawing (`^N`), then load from the menu: `Datei` (70), entry y 43, `w:1 k:Escape w:1 t:NAME.TDR w:1.5 k:Return w:6`. Shorter waits lose characters and give `Datei nicht gefunden!`; dismiss that with Return.
- The pictures in `../testdata` were made this way.
- `Arbeit sichern` leaves `C:\TBDRAFT\TBDRAFT.INF`; the work copy's one was moved to `run/TBDRAFT.INF.saved`.

## Second run (busy machine)
- `start.sh run 14` gives the ST 14 MB (default 4). The drawing limit stays 24000 bytes.
- Loading by name fails when keys are lost: type one character per `t:` with `w:0.3` between.
- A dropped menu stays down until a click; keys typed meanwhile are lost. Park the pointer at `84,200` (toolbox) before a picture, or the crosshair is in it.
- Drawing area: screen x = 146.5 + mm*448/420, y = 376.5 - mm*316/297 (A3 landscape, whole sheet). Picture crop 146,62,448,316.
- `Text` menu entry y: Texthöhe 31, Textwinkel 47, Unterstreichen 95, kursiv 111, Mittig 143. `Schraffur` (x 530): Kontur kopieren 32, Schraffieren 48, Winkel 127, Abstand 143, Kreuz 159. `Symbol` (x 400): Aufrufen 32, Normal definieren 48.

## Third run
- The first key press after a start can be lost: use the menu (`m:70,60 m:75,8 w:3 c:75,43` for Laden) or look before going on.
- Without `home` after a restart the pointer can be some 14 px off and hit the wrong icon.
- Value boxes are modal and open at the pointer: answer with Return (or `k:Escape`, type, Return) before anything else.
- One script must end within about 175 s or be left to run in the background; loads take 16 s.
- Menu entry y = 31 + 16 x line number (separators count). `Dicke sichtbar` is at y 271.

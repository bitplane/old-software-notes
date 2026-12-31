# Running and driving L'Architecte / ARCOS (Atari ST)

Everything in the box. Display 398 (`ARC_DISPLAY`), work folder `$HOME/work/architecte-atari` as seen in the box
(`ARC_WORK`). From the workshop folder:
```
S=programs/architecte-atari/new/notes/tools
tools/box bash $S/start.sh          # unzips the disk, makes C: (without DESK1.ACC), starts Hatari with ARCOS.PRG, pauses it
tools/box bash $S/d.sh e:Elem,Ligne w:1 t:1 k:Return c:100,200 w:1 c:500,200 w:1 e:Elem,Fin w:2 s:pic
tools/box bash $S/stop.sh all       # "keep" as start.sh's argument keeps the saved files for a restart test
```
Mono ST, 4 MB, EmuTOS 1.4 US. `TRACE=1` writes `run/trace.log`; `NOFLOPPY=1` leaves A: empty. Pictures: `run/shots/`.
`e:Menu,Entry` picks by name (list in `drive.py`); `c:x,y` clicks on the Atari screen; `s:name` pictures it.
Put `timeout` above the sum of the `w:` waits plus 1 s per step, inside the box.

## Traps
- A fresh start's selector shows A:; plans saved there land on the floppy copy `a.st`, not in `disk/`.
- Prsp > Angle vue answered with an empty Return (or Centre abandoned) led to a hang: restart.
- **`DESK1.ACC` must not be loaded**: it hangs the start under EmuTOS (`start.sh` sets it aside).
- Questions are one-line boxes: type, then `k:Return` (= Oui). A menu pick made while one is open is lost: picture often.
- Menu titles stay black after use. It means nothing.
- File selector: first time it shows A:, so `c:390,182` picks C:. **`k:Escape` before typing**, or the
  preset name `NIEUW` is used. After Sauver wait 4 s, then `e:Vue,Redessine` to clean the screen.
- Keyboard offsets (`Mode,Clav`) keep asking after every point; `k:Return k:Return` (empty X, empty Y) ends it.
- `e:Plan,Nouv` saves the current plan as `SURE` and clears, without asking.
- Every element ends with `e:Elem,Fin` (READ.ME: otherwise it is not stored).
- To quit: `e:Plan,Quitter w:2 t:j k:Return`.

What each does and what was tried: `explored.md`.

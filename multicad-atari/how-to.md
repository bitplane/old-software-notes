# Running MultiCAD 1.30 (Atari ST) here

Hatari 2.6.1, EmuTOS 1.3 1024k, 4 MB ST, mono 640x400, display 125 (or set D). Work folder `~/work/multicad-atari` (in the box `~/work/multicad-atari`). The disk's files are drive C (`st/`). From the workshop:

    tools/box bash programs/multicad-atari/new/notes/tools/start.sh     # unpacks on first run, starts MultiCAD
    tools/box bash programs/multicad-atari/new/notes/tools/m.sh "load LINE.MDF" "s shot"
    tools/box bash programs/multicad-atari/new/notes/tools/stop.sh      # stops the two processes start.sh started

`fat.py` unpacks the disk image (its boot sector defeats mcopy). `drive.py` moves the guest mouse. `mdf.py` reads drawings, `rsc.py st/MULTICAD.RSC` prints every menu and dialog text.

## Steps of m.sh
`c X Y` click, `r X Y` right click, `m X Y` move, `D x1 y1 x2 y2` drag, `down [3]` / `up [3]` hold a button, `k KEY` (`ctrl+l`, `alt+s`, `F1`), `t TEXT`, `f v1 v2 - v4` fill dialog fields in Tab order (`-` leaves one), `clear`, `load NAME`, `save NAME`, `s NAME` screenshot, `w SEC`. No spaces inside a value.

## Traps when driving
- Menus drop on hover: `m` on the title, then `c` on the item. Titles at y=9: Desk 44, File 88, Graphics 152, Tools 220, Edit 271.
- In mouse-drawing modes, to end with the right button use `down 3`, `w 1`, `up 3`.
- Put the pointer over the drawing (`r 400 200` or `c`) before a shortcut; a dialog or mode that is still open swallows the next keys. A `save` typed into a stuck mode overwrote ELLIPSE.MDF once with an empty drawing.
- Block marking: `m` to one corner, `down`, `w 1`, `m` to the other, `up`.
- Dialog places seen: line Thin (340,97), Thick (337,117), Cart (351,141); attributes first fill = hollow (209,142), line styles x 225 y 225/241/257, arrow start (309,241), end (329,241); text Vector (215,216), Bit image (215,193), Line font (340,200), Serial (540,113); layers Draw column x 403, level 1 y 81, level 2 y 97; alert "No more" (355,247).
- File selector: Escape clears the name. Folders: DRGS, INFFILES, DXF, CADJA.
- Long repeat grids take minutes: `drive.py W :125 ctl 'hatari-option --fast-forward on'`.

## Traps found making the fine set (31 December 2026)
- A typed `-` comes out as `/`: send the keypad minus (`xdotool key KP_Subtract`).
- Mark (F1) must be dragged from the **top left** to the bottom right; a drag upwards marks nothing.
- In the Line dialog Tab does not reach the Cart end fields: click them (about 410,166 and 410,183 on the screen).
- Escape empties a field and does not close a dialog: click Cancel.
- Loading a drawing brings back its sheet size and view. Alt+W shows the whole sheet; Alt+F and a drag zooms.

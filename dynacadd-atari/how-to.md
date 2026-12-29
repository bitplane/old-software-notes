# Running and driving DynaCADD 2.04.06 (Atari ST)

Everything runs in the box. Work folder `~/work/dynacadd-atari` (inside the box also `~/work/dynacadd-atari`), display :143.

```
tools/box bash programs/dynacadd-atari/new/notes/tools/start.sh        # Hatari, mono ST 640x400, 4 MB, EmuTOS 1.4 US, C: = work/c
tools/box bash programs/dynacadd-atari/new/notes/tools/d.sh COMMANDS   # commands at the top of drive.py; shots in work/run/shots
tools/box bash programs/dynacadd-atari/new/notes/tools/open.sh PRIMS   # load a part and its sheet "sheet"
tools/box bash programs/dynacadd-atari/new/notes/tools/stop.sh all
```

## What works best: type the commands
The command line takes the program's command words, each followed by a space: `cmd:INSERT LINE`. When a position is asked for, Return opens the coordinate box; `p:4,5` (or `p:4,5,0`) does Return, type, Return. Right click (`c:400,200,3`) ends a chain or confirms a selection. `cmd:BYWIN p:1,1 p:25,10` + right click selects by window. A new typed command cancels the old one.

- Autostart box: `Auto` c:171,288, `No` c:320,288, `Exit` c:471,288.
- Set-Up > Drawing = `k:Alt_L+n`: Activate Part 175,128; Activate Drawing 175,160; OK 175,352; Inches 128,208; cm 223,240; A4 320,192; scale cm over cm 502,307 and 502,339 (wait 1 s between clicks).
- Save = `k:Alt_L+s`, then SAVE c:270,247.
- File Transfer = `k:Alt_L+x`: DEF Out 404,128; DXF 2D 404,160; DXF 3D 404,192; 3D2 404,224; then type a name, Return.
- Text editor: type, then `k:KP_Enter` (keypad Enter accepts; Return only starts a new line).

## Traps when driving
- Menus drop when the pointer merely crosses their titles, and then eat the next keys. `home` in drive.py moves up and down only at x=0.
- `p:` waits 1.6 s for the coordinate box; with 0.7 s the first character was sometimes lost. Still check what was drawn: now and then a whole line goes missing (dump the saved `.DPT` with the reader).
- Entities cannot be picked by typed coordinates: click them. On an A4 sheet in cm after F8 (scale 1 cm = 1 cm) sheet point X,Y is screen pixel x=133+15.67*X, y=376-15.67*Y.
- Transform commands: click entities, `t:;`, give positions, `t:;` again (explored.md).
- `open.sh` looks at the screen (`sig_params`, `sig_select`, `sig_warn`) and handles the "abort any changes" warning both before and after the file selector. It reopened nine parts in a row. It stops with `open_failed.png` if a box is not the expected one.
- After `stop.sh all`, the first `start.sh` on the new Xvfb can leave the window half moved (clicks miss): run `start.sh`, `stop.sh`, `start.sh`.
- Every newly activated sheet starts with the defaults (inches), so set units, size and scale **after** activating the drawing.
- The pointer drifts after dialogs: start a step with `home` if a click misses.
- A script of more than about 170 s: split it.

## Slow or busy computer (session 3)
- Keystrokes and clicks were lost at load 300: most of session 2's "failed" commands. `drive.py` now holds each key 0.15 s (`HOLD=`), waits 3 s after `cmd:`, and waits longer around the coordinate box in `p:`. Add `w:3` after clicks and `;`, and take a picture: a running command lights its pad icon and shows a prompt on the bottom line.
- `open.sh` needs `sleep 25` after a fresh `start.sh` under load.
- Never issue a second `tools/box` script while one is still running in the background: its `stop.sh` kills the first one's Hatari.
- New sheet set-up used in session 3 (`tools/box bash notes/tools/new.sh NAME`): Alt+N; 175,128; type NAME; Ok 430,272; 175,160 (twice); type sheet; cm 223,240; A4 320,192; scale 502,307 and 502,339; OK 175,352.
- Menus: move to (x,60), then (x,10): File 122, Set-Up 179, Tools 238, Images 300, GCP 351.

## Finish and write stage (Sonnet)
- At load 150 words were still lost (`INSERT LINE` arrived as `INSERT`). The Command History window (Tab) shows what arrived.
- A dimension is drawn only after a right click following the third position.
- After `INFORM MEASURE` the command stays active: a right click reopens Command History, which swallows typing. Close it with `m:149,62 w:3 down w:2 up`.
- Menus: File items at y 27 43 59 75 107 123 155 171 203 219 251 267 283 (x 150); Set-Up Color Palette 219, Paper Color 235. If a shot shows no menu, the pointer only rested on an icon.
- Atari Undo key = PC End key in this Hatari.
- Desktop programs: `start.sh desk`, `d:195,37` (disk C), double-click the folder at 60,162, full-size box at 308,107.

# Inquire Design 2.05 in the box: start, drive, stop

Work folder `~/work/inquire-design` (`~/work/inquire-design` inside the box) holds the installed Wine prefix.
Display :121. Scripts here in `tools/` are copies of the work folder's `scripts/`; copy them there, set `SHOP` to the workshop folder.

1. `SHOP/tools/box bash ~/work/inquire-design/scripts/start-x.sh` (Xvfb 1280x1024 and openbox)
2. `... box bash .../scripts/app.sh`, wait 30 s, press **Continue** on the reminder (`dismiss.sh`).
3. Drive: `x.sh "c X Y" "k ctrl+s" "t text" "w 2" "s name"` (screenshot to `shots/`).
4. Stop: Ctrl+Q (answer the save question), then kill the ids in `pids.openbox`, `pids.xvfb` inside the box.

Fresh install: `prefix.sh`; `7z x ID_v205.exe` into `drive_c/inst`, `run.sh setup.log "cd wineprefix/drive_c/inst && wine Setup.exe"`,
English, accept, any name, defaults, no README, "restart later".

Helpers: `new.sh` (new project without saving), `ex.sh INDEX NAME` (export the selection to `C:\t\NAME`),
`im.sh INDEX FILE SHOT` (new project, import a model, isometric view). Help text: `7z x` the `.chm`, then `help2txt.py DIR`.
Menus, dialogs, strings: `python3 -I peres.py "Inquire Design 2.0.exe" Gui.dll Kernel.dll`.

## Traps

- Tab over the viewer toggles hand tool and selection tool; with the hand tool a drag turns the view instead of drawing.
- `x.sh` now dismisses the reminder before every action. Screenshots named `shots/*.png` in explored.md: a few are in `notes/shots/`.
- A half-black view after Open: resize the window (xdotool windowsize, then maximise), then Isometric.
- The **Registration Reminder comes back every few minutes while running**, not only at start. Its two buttons swap places
  between appearances; the other one is "Order online" (there is no browser: "Cannot find a Web Browser!!"). Keys typed
  at that moment go to it. Run `dismiss.sh` before each step.
- The 3D view is often left unpainted (black blocks): change the view (alt+v, i = Isometric; or Ctrl+W).
- File dialogs: the name box keeps the last name and Ctrl+A doesn't select it. Use End, Shift+Home, then type a full path.
- Overwriting asks "The File: ... already exists! Overwrite it?" (Yes / No / Cancel).
- Menus work with Alt+letter; in Windows file-type lists use Home and Down.
- **Open**: a full path typed in the Open box gives "File not found." `open.sh NAME` goes to `C:\t\` first.
- `shape.sh INDEX [coarse|fine]` inserts a simple shape, `save.sh NAME` does Save As.

## Finish pass (29 Dec)
- `x.sh` coordinates (tool buttons x 20/52/85/116, y 649/683/716/750/784) need the program window moved down:
  `xdotool windowmove <id> 0 19` after start. Middle-drag in the viewer pans the view.
- `tools/chk.sh NAME` (copy to the work folder) lists a project's `.iv` and `.proj` files with times; `tools/cmp.py FILE.iv` sums up the points.
- The view often repaints only its upper half; Views > Front plus a middle-drag upwards puts a shape there for a picture.
- Clicks on the toolbox and in dialogs depend on where the window is; after some restarts they were ignored altogether
  even with a dialog drawn at the expected place (Move, Diffuse Color, OK). Not explained. Check the saved `.iv`, not the screen.

## Ignored clicks: solved (29 Dec)
Set once in the prefix, program closed: `wine reg add "HKCU\Software\Wine\X11 Driver" /v GrabPointer /d N /f`. It is set in this work folder.

## Small window (29 Dec)
`xdotool windowmove ID 0 0; xdotool windowsize ID 900 480` and the whole 3D view paints. Then: toolbox rows y 208/242/276/310/343
(x 20/52/85/116); toolbar green arrow (565,38); Smooth/Simplify slider y 76, x 185..320, green button (385,76); export type box
(545,406), name (443,376); import: menu (22,11), Import (36,99), Down, Return, type (547,447), name (445,418). Alt+P then I does not
open Import. Drag handles slowly, in steps.

## Data pass (1 Jan 2027): faster driving, scripts in tools/data/
Work folder `~/work/inquire-design`, display :460, scripts copied to its `s/`. Window 900x600: the whole 3D view
paints (no black areas in pictures). `make.py NAME` (drawings listed in `spec.py`) makes, saves and exports; `reopen.py NAME` opens
and takes the picture. Projects are kept in `C:\d`. The reminder box comes every minute or two and swallows a step, so check
each saved file with `../check_fine.py` and `../check_dxf.py`. `xdotool type` needs `--` before a negative number.
Tools > Selection has no usable letter for Group (G is "Select Group"): click the entry. Preferences OK needs a full Default Directory.

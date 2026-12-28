# Running Garment Designer in the workshop

Garment Designer is by Susan Lazear, Cochenille Design Studio (Encinitas, California).

**Main subject: the 2.1 demo** (About box: "Garment Designer Demo 2.1.2 © 1995-2005, Susan
Lazear, Cochenille Design Studio"). It runs in Wine 11. No key, patch or virtual machine.
The 2002 demo (About box: "Garment Designer 1.1b2 © 1995-2002") runs too. It is older and
smaller: no Extras menu (collars, pockets and so on), no Rotate 45 Degrees. The Mac demo
was not touched.

## Start, look, drive, stop

The scripts are in `tools/` beside this file. A working copy is in
`~/work/garment-designer/tools/`.

| Command | What it does |
|---|---|
| `tools/start` | hidden display :2500, private Wine prefix with no Z: drive and no network, pretend printer, the 2.1 demo in a 1024x768 Wine desktop. Makes what is missing. Wait about 15 s |
| `tools/start 2002` | the 2002 demo (first run `tools/start setup2002` once: Next, Yes, Next, Next, Next, close the folder window, Close) |
| `tools/restart [2002]` | ends the program and starts it again (about 15 s) |
| `tools/shot NAME [WxH+X+Y]` | screenshot to `$GD_WORK/shots/NAME.png` |
| `tools/x "c X Y" "k ctrl+o" "t text" "w 2" "s name"` | click, keys, typing, wait, screenshot. Also `r` right click, `d` double click, `m` move, `sc` shift-click, `drag X1 Y1 X2 Y2` |
| `tools/stop` | ends everything in our Wine prefix and our X server (by id). `tools/stop app` keeps the X server |

`GD_WORK` (default `~/work/garment-designer`) and `GD_DISPLAY` (default 2500) change
where it works, for example `GD_DISPLAY=2502 tools/start`.

The program lives in `$GD_WORK/wineprefix/drive_c/gd21/` (that is `C:\gd21\`), copied from
the zip only if the folder isn't there. The work folder's copy has been used: its
`Custom Sizes` has been emptied, and there are test files in `C:\gd21\t\`. For a clean one,
move `gd21` away and start again.

## Reading and setting the style boxes without pictures (stage 3)

`tools/cb.c` is a small Win32 helper that asks the running program for its combo boxes. Build it
with any 32-bit MinGW (`i686-w64-mingw32-gcc -mwindows -O2 -s -o cb.exe cb.c`; the workshop has
none installed: a copy unpacked by another session is in `/data/tmp/floorplan-3d-learn/mingw/`,
only read from), put `cb.exe` in `$GD_WORK/wineprefix/drive_c/` (already there in the work folder).

| Command | What it does |
|---|---|
| `tools/cb list` / `state` | every box of the front drawing: id, place, selection (`list`: all items, exact wording) |
| `tools/cb set ID INDEX` | choose an item as a user would. The first click afterwards only activates the window |
| `tools/cb dlg` | the texts of any message box or dialog on screen |
| `tools/cb max` | maximise the front drawing (made for this in stage 3) |

Box ids stay with the kind of box (category 0, size group 3, size 4, top group 21, top style 22-,
neck group 33, neck style 34-, darts 44, sleeve 118-134, bottoms 141-158); style lists get a
different id per group, and positions reflow. In the work folder also: `tools/sweep.py` (go through
a box's items and make a contact sheet), `tools/fresh` (new maximised drawing), `tools/sbox` (box
selection with S held), `tools/keyseq`.

## Quirks in driving it

- **Combo lists** ignore a mouse that jumps straight to an item. `x` moves to a point near it
  first. Items are 16 pixels apart.
- **Escape** once closes a menu but leaves the menu bar highlighted, and the next Ctrl key then
  does nothing. Press it twice. Escape also cancels the program's dialogs.
- **A message box can open behind the main window** (the program then seems dead): `tools/cb dlg` shows it;
  minimise the program (974,16) to reach it, or restart.
- **Menu Mode, units, Show Dimensions** and so on are per drawing: a restart is the quickest clean state.
- **A printer is needed.** Without one the program opens with "PrintDlg error 1008". `start`
  adds a PostScript printer on FILE: (`laser.reg`, `laser.ppd`, copied from the GammaCAD notes).
- **Network:** `start` uses `unshare --map-current-user --net`. `unshare -rn` doesn't work
  (Wine then wants `/tmp/.wine-0`).
- **Ctrl+W** closes the front window, also the report windows that Generate opens. Those don't
  ask anything.
- **Maximise the drawing window** (its own box button, at 773,66 in the first window) to get
  fixed places. Menu bar x positions, y = 40:

| | File | Edit | Sloper | Options | Additions | Extras | Generate | Display | Window | Help |
|---|---|---|---|---|---|---|---|---|---|---|
| not maximised | 18 | 50 | 88 | 135 | 190 | 243 | 294 | 351 | 401 | 445 |
| maximised | 34 | 66 | 104 | 151 | 206 | 259 | 310 | 366 | 416 | 461 |

- Maximised style bars: the drop-down arrows are at x = 329 (left), 667 (middle), 1005 (right);
  rows y = 62 (Category, Size Group, Size), 89, 114, 141, 166.
- Menu items are 17 pixels apart, from y = 61.
- A new window (Ctrl+N, Open, Edit New Document Defaults) is offset from the last one, so take
  a picture before clicking in it.

- **After answering a question box** (for example No after Window > Close All) the program may ignore
  keys until you click its title bar.
- **With no drawing open** the menus are all there but grey.
- **S held while selecting** takes only one side more often if the key auto-repeats as a real
  keyboard's does: send `xdotool keydown s` repeatedly around the click, and check SL in the status box.
- `tools/cb` box ids differ between the 2.1 and 2002 demos (2002: Sleeve Style 35, Bottom
  Subcategory 51); read `tools/cb list` first.

## What it saves (checked 28 December 2026)

**The demo does not save drawings.** File > Save, Save As, Page Setup, Print (and Revert to
Saved, from the program's resources) are grey, before and after a change. Ctrl+S does nothing,
and Ctrl+W closes a changed drawing without a question. The 2002 demo's File menu is grey the
same way. The maker's own list (the readme): "Printing", "Saving", "Ability to change the gauge",
"Limited Size Options".

**It does save custom slopers (body measurements)**, although Sloper > Save is grey:

1. Sloper > New Simple Fit... (or New Refined Fit...), fill in a name and the measurements, OK.
   The yellow bar says "Using Unsaved Sloper: NAME".
2. Close the drawing (Ctrl+W). It asks: 'The Unsaved Sloper "NAME" has been saved with this
   document but has not been saved in your custom sloper list. ... Do you want to save the
   sloper now?' Yes.
3. "Save Sloper As:", OK.

This writes `Cochenille Data\Custom Sizes`; it survives a restart. Confirmed many times, Simple
and Refined (`../testdata/`). Delete... writes the file too.

**Edit New Document Defaults... > Save writes nothing** (checked twice, with `find -newer` over
the whole Wine prefix). So there is no document made by the demo.

**It opens files.** File > Open offers "Garment Designer Files (*.gds)" and "Garment Styler 1.0
Files (*.gst)". A copy of `Cochenille Data\New Document Defaults` renamed to `ndd.gds` opened as
a drawing called `ndd`, with its dimensions on (`shots/open-ndd-gds.png`). So the files in
`Cochenille Data` are ordinary Garment Designer documents (or close enough to open as one).
Neither Windows demo comes with a `.gds` or `.gst` file (the Mac demo was not looked into).

**Other ways out:** Edit > Copy is grey even with a Pixel-Per-Stitch graphic selected, so nothing
goes to the clipboard from there. Nothing goes out of the
report, graphics or layout windows either (stage 5, `explored.md` J).

Pictures named `shots/...` are in `~/work/garment-designer/shots/`.

## The file format

Worked out: `format.md`, reader `tools/gdread.py`.

## Driving the sloper dialogs

- From an unmaximised first window: Sloper (88,41), New Simple Fit (128,61), name field
  (637,126; `k Home shift+End Delete` to empty it), first measurement (486,182; TAB moves
  down), OK (754,593).
- Clipboard reads with `xclip` fail ("target STRING not available"); Python's
  `tkinter.clipboard_get` on the hidden display works.

- **Never let Wine open a browser:** `tools/env.sh` has `winebrowser.exe=d` in
  `WINEDLLOVERRIDES`. Keep it (without it a Help or web link can start the real desktop browser).
- **Report windows** (Generate) ignore the wheel and PageDown: click in the scroll bar track,
  then restore and maximise the window (996,39 then 623,75) or it isn't repainted.
- **What is on the clipboard:** `tools/clip.c` (build like `cb.c`): `clip.exe clear`,
  `clip.exe dump C:\name` lists the formats and saves text / bitmap.

## Its own documentation

Extracted to `~/work/garment-designer/help-text/` (remake with the two scripts in `tools/`):

| File | What |
|---|---|
| `gdhelp-2.1.txt` | all 229 topics of `Help/GDHELP.HLP` of the 2.1 demo, 42,000 words, `=== N. Title ===` per topic. It calls itself help for "Garment Designer 2.0". **The main source for the guide** |
| `gdhelp-2002.txt` | the same for the 2002 demo (198 topics) |
| `readme-2.1-demo.txt` | `Garment Designer 2.rtf`: what the demo leaves out, features, requirements, price $165 |
| `about-demo-2002.txt` | `About GD Demo.pdf` of the 2002 demo |
| `exe-resources-2.1.txt`, `-2002.txt` | menus, dialogs, accelerators, from the program file (`python3 -I tools/peres.py EXE OUT`) |
| `strings-2.1.txt` | `strings` of the 2.1 program: messages |

`python3 -I tools/winhlp.py GDHELP.HLP OUT.txt` reads the help. Pictures in it show as
`[bitmap]` (they are the `|bm` files inside the .HLP; not extracted). Help > Garment Designer
Demo Help inside Wine opens a window that is blank at first (and Summary stays blank), but Index
lists the topics and they display, pictures included.
`Help/GDHelp.cnt` is the table of contents.

The help speaks of a printed manual with chapters and appendices (Appendix C explains the
shaping charts, E the numbered warnings). We don't have it.

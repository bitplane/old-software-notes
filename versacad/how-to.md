# VersaCAD Design 5.3 (DOS, 1988): how to run and drive it here

State after stage 1: installs, runs, draws, saves and reopens in DOSBox-X at 800x600 with a mouse. No hardware key,
serial number or password was asked for (the installer only suggests you write down the number on your disks).

Who made it: Versacad Corporation (earlier T&W Systems). The 3D start screen also credits "Leyland Watson Noble
F. S. Limited and Company (Consultant: Dr G D Mallinson, University of Auckland)".

## Get a clean copy

The installed master is `~/work/versacad/master/c` (a folder that DOSBox-X mounts as C:). Copy it, never run
it directly:

    T=~/oldcad-data/programs/versacad/new/notes/tools
    mkdir -p ~/tmp/oc-JOB && cp -a ~/work/versacad/master/c ~/tmp/oc-JOB/c
    export VCW=~/tmp/oc-JOB              # where run/ (pids, logs) and shots/ go
    $T/start.sh $VCW/c 25NN              # your own hidden display number
    $T/vk.py -d 25NN type d sleep 9      # main menu: D = 2D drafting (M = 3D, B = bill of materials)
    $T/vk.py -d 25NN capture             # once: lets DOSBox-X take the mouse; movement is ignored before this
    $T/shot.sh first 25NN                # $VCW/shots/first.png
    ...
    $T/stop.sh 25NN                      # stops only the pids start.sh wrote in $VCW/run

C:\ holds `VCAD53\` (program), `VCAD53.BAT` (`cd \vcad53`, `ega`, `vrun`) and `SAMPLES\` (disks 6-10, the
program's sample drawings; a convenience of ours, the installer doesn't put them there).

## Driving it

`tools/vk.py -d N` takes several commands in a row:

- `type TEXT`, `line TEXT` (TEXT + Enter), `key Return Escape F2 ctrl+F3 ...`
- `capture`, `goto X Y` (cursor to screen dot X,Y), `click [1|2|3]`, `move DX DY`, `home`, `sleep S`

Menus are on the left; **press one letter** (the capital in the name: `eXit` is X, `iNput` is N). Q goes back.
Example, checked on a clean copy (snap None), from the DRAFTING menu. **Finish with Q, not Escape** (Escape
removes the lines just drawn):

    $T/vk.py -d N type al sleep 1 goto 200 200 click goto 600 400 click sleep 1     # Add > Line; more clicks chain
    $T/vk.py -d N type q sleep 1 type q                                             # leave LINE, leave ADD

- Add > Rectangle / Circle: click, move, click.
- Add > Text: type the string, Enter, click to place it, then Enter on the empty `Text:` line to finish.
- Filer > Save > All, type a name, Enter: writes `C:\VCAD53\V2D\DRAW\NAME.2D`.
- Filer > Get, name, Enter: opens it. Filer > New, then y: empty workfile. Filer > What: object storage used.
- Leave: Q back to the top menu, X (eXit), Y. (K keeps the workfile.) At the main menu X then Y quits to DOS.
- 3D: X then Y from the MODELING menu. Bill of Materials is a text screen; X leaves.

**Typing coordinates** (exact, no mouse needed): F1 opens the INP MODE menu (Mouse / Absolute / Relative / Polar).
In Absolute mode a command asks for X and Y; we drew a line from (1,1) to (5,3) inches this way. While in a keyboard
mode every letter goes into the input field, so switch back (F1, M) before using menu letters.

**Snap**: F2 opens None / Increment / Grid / Object / inTersect. The status line shows it (second character:
`.` none, `I` increment). A drawing or workfile brings its own setting with it, so set what you need: `key F2 type n`.

## Mouse

Installed driver: "Microsoft Bus Mouse" (`MCROSMSE.OVT`); it uses DOSBox-X's own INT 33h, so no `mouse.exe`.
It adds up movement like a tablet (100 units an inch) instead of reading a position, which explains the rules:

- Movement is relative. `goto` first pushes to the lower left stop, then moves a computed amount. It is right to
  about 1 dot **on the 800x600 2D screen with snap None**: checked at several points. The 3D screen looks the same
  but `goto` has not been tried there.
- The cursor is invisible while it is off the screen, and only shows inside a command.
- Single big movements get clipped; `vk.py` sends them in small steps.

`tools/findcur.py SHOT.png` finds the small + cursor in a screenshot.

## Traps

- **Function keys sent by name arrive as Alt+F-key.** `vk.py` sends X keycodes instead.
- DOSBox-X's own shortcuts eat Ctrl+F keys (Ctrl+F9 closes the emulator). `tools/mapper.map` unbinds them.
- The screen driver is a TSR: without `ega` before `vrun` you get "Graphics device driver not installed".
- Escape throws away what a command has done so far (lines just drawn, typed text). Q keeps it.
- **The workfile survives**, even killing the emulator. Start from a fresh copy, or Filer > New.
- **`VPROMPT.EXE` is damaged in this copy of the disks** (57,824 bytes of noise with no MZ header, on disk 1 itself), so
  choosing a job under Output Utilities, Translators or Customization in the main menu hangs DOSBox-X (the log grows by
  about 1 GB a minute: stop it). A good copy fixes all three:
  `~/work/versacad/g10/search/v09/vprompt_dm.bin` -> your copy's `VCAD53\VPROMPT.EXE` (source and checksums in
  explored.md G11). The programs in `VCAD53\UTILS` also run directly.
- **`dlink /d` and `ilink /d` point opposite ways** (see below). `ilink /d` on a `.2d` file complains, then hangs.
- The exact cursor cannot be put on a dot while snap is on; choose None first.
- Menu entries under Switches, Units etc. change the workfile; note what you change when you make test drawings.

## More traps (G1 stage)

- **Keys F1-F8 keep their effect.** F8 confines the cursor to a quarter screen (`goto` then lands wrong): press F7.
  F6 opens UPDATE, which only Q closes (not Escape), and other function keys are ignored while it is open.
- Escape leaves a submenu but not the DRAFTING or ADD menu; to get back to DRAFTING from anywhere:
  `key Escape Escape Escape type qqq`. Filer > New: `type fn`, `type y`, `type q`.
- Typed points: `key F1 type a`, then `line X line Y` per point; switch back with `key F1 type m` before option
  letters (works in the middle of a command). Choose the method letter (Diameter, Three pts, ...) before the first point.
- Text in block mode: place the first string, choose Block there, then type the rest. Ctrl-B typed before the first
  string puts it at the cursor without asking. Enter on an empty `Text:` ends.
- Saving over a name asks `replace ?` (y).
- Each send of a few keys costs seconds; long loops (40 drawings) need a background command or a 10 min timeout.

## Formats it writes

| file | what | made by |
|---|---|---|
| `.2D` | 2D drawing (native) | Filer > Save (All, Group, dispList) |
| `.2DL` | symbol library | Library > Make, Symbol > Add (tried; `testdata/MYLIB.2DL`) |
| `.3D` | 3D scene | 3D Filer > Save (tried; `tools/read3d.py`) |
| `.3DO` | 3D object (points and surfaces) | 3D Create > Filer > Save (tried; `tools/read3do.py`) |
| `.SHD` | hidden-line / shaded view | 3D Display > Hidden or Shade (tried; `tools/readshd.py`) |
| `.2D` from 3D | the view, or a true-size X/Y/Z view | 3D Export (tried) |
| `.SPL` | plotter spool file, HPGL for the HP 7475 | 2D Output > Create spl (tried) |
| `.DXF` | DXF | `dlink` (tried) |
| `.IGS` | IGES 3.0 | `ilink` (tried) |
| `.TWG` | TWGES | `vlink` (tried) |
| `.MAC`, `.LUT`, `.LST` | macro, colour table, display list | F9 / Ctrl-F9, Output > Display > Save, Filer > Save > dispList (tried) |
| `.CMD`, `.TAB` | tablet command areas, alternate menus | shipped; need a tablet (not tried) |
| `.BMT .BCT .BDF .BLA .BSP .BRP` | BOM match, count, description, labour tables, report spec, report text | Bill of Materials (tried; `testdata/MY*`) |

Translators, from the DOS prompt in `C:\VCAD53\V2D\DRAW` (give both names **with extensions**):

    dlink /d first.2d first.dxf          dlink /v first.dxf back.2d       (DXF out / in)
    ilink /i first.2d first.igs
                                         ilink /d first.igs back.2d       (IGES out / in)
    vlink first.2d first.twg /t          vlink first.twg back.2d /d       (TWGES out / in)

All six ran (`ilink /d` and `crunch /u` also run without `loadfix`). The three files were read back
and showed the line, rectangle, circle and text. The DXF round trip came back with the rectangle yellow and at a
different view scale; not looked into. `AUTOCMD=$'cd \\vcad53\\v2d\\draw\ndir' $T/start.sh ...` runs DOS commands
instead of the menu.

Samples of each, made from one small drawing of ours, are in `notes/first/` (`reopened.png` is `FIRST.2D` opened
again after restarting the emulator).

**Plot spool**: Output > Create spl, name, then Enter at paper size (A), pen velocity (15) and plot specs. The file
appears in `C:\VCAD53\SPOOL` and stays 0 bytes until the last prompt.

## Installed configuration

VGA 640x480 was chosen in the installer, then changed to an **800x600, 16-colour entry that we added** to
`ENVIRO.CFG` (the program ships no plain VESA/S3 entry that fits; BIOS mode 6Ah, number in decimal):

    SCREEN: vga800 ega.com n y n n n 15 - - - - - 
    .TITLE: VGA BIOS mode 6A, 800x600, 15 colors, single
    .PARAMS: 7B 1 799 599 106 0
    .MONITOR: 8513
    ..TITLE: 8513 color monitor, 12"
    ..PARAMS: 1.00

(CRLF line ends, put before `SCREEN: vga1`.) Select it with `cd \vcad53`, `enviro`, keys `n n s v`, Enter five
times, `x`. It needs `machine=svga_s3` (set in `tools/dosbox.conf`). Plotter: HP 7475 on COM2. Screens beyond
800x600 in 16 colours need bank switching, which these drivers are not expected to do (not tried).
`ENVIRO.CFG` and `IODOS.CFG` list the choices of screen, mouse, digitizer and plotter; see `explored.md` G11.

## Installing again from the disks

1. `7z x` the archive in `original/` into a new empty folder, then each `disk0N.img` into its own folder.
2. Copy the contents of disks 1-5 together into one folder (call it A).
3. Make an empty C: folder with a `COMMAND.COM` in it (the install batch files call `command /c`), then
   `FLOPPY=A AUTOCMD=$'a:\ninstall c:' $T/start.sh C 25NN`.
4. Answer: mouse Microsoft Bus Mouse, plotter HP 7475 on COM2, screen VGA single; then y to 3D and y to Bill of
   Materials. Press a key at the "Insert Master Disk" prompts.
5. The installer copies only the chosen drivers. For the master, all of them were copied in afterwards
   (screen `.COM` files to `VCAD53`, 2D overlays to `V2D`, 3D overlays to `V3D`).
6. Add the 800x600 entry as above.

Steps 3-6 are written from the install that was done; this exact recipe was not replayed afterwards.

## Other material

- Help: only 2D has a help file (`V2D.HLP`, dumped to the program's own text (`v2d-help.txt`, not kept here) with `tools/helpdump.py`). In the
  program: `?` in a menu.
- the program's own text (`U*MNU.TXT`, not kept here) and `U*MES.TXT` are the menu and message files uncrunched with the program's own `crunch`.
  `tools/menutree.py` turns a menu file into one line per menu.
- `original/` also has a 1985 Tandy 2000 "Entry Level" image with a 128-page scanned manual (no text layer). It was
  **not read**. It is an older, different version; say so if you use it.

## More traps (G2 stage: Modify, Construct)

- Modify acts on the **blinking** object; a still screenshot may miss it. Take several frames and compare them.
  Change it with `,` / `.` or F (click). Ctrl-F4 off hides which one it is.
- Lines drawn or edits shown are XOR: a freshly placed copy is invisible until the cursor moves off it.
- The workfile keeps F4, Ctrl-F4 and snap across restarts; check the status line.
- The filer's "f" is Find inside Modify: go back to DRAFTING (`key Escape Escape Escape type qqq`) before Filer
  keys, or a save script silently does something else.
- Explode of a circle or arc writes well over 100 short lines; do it only in a throwaway drawing.
- Break on a circle or rectangle removes clockwise from the first click: click order matters.

## More traps (G3 stage: Group, Hatch, Inquire)

- Name prompts (Save, Get) are pre-filled with the last name and typing overwrites in place: clear the tail with
  Ctrl-End **before** Enter (`type NAME key ctrl+End Return`, not `line NAME ...`).
- Group > Copy and Image > Copy first ask `New group name`; answer it before typing coordinates (F1 keys too).
- Group > Build keeps its Add / Remove / Subset mode until Add or New. Choose needs a click and then C (Confirm).
- Hatch: run Hatch > New before picking for another area. The hatch number keeps counting after Delete.
- After a Pick or boundary step take a screenshot; a click sent right after a menu key can be lost.
- A large Calculate > Divisions (2000) takes about a minute; keys sent meanwhile are queued.

## More traps (G4 stage: Dimension, Switches, Units)

- **Escape after dimensioning erases the dimensions** (also Escape pressed later at the DRAFTING menu). Leave with
  `type qqq`, then save; do not start a save script with Escapes.
- Switches, units, grids and dimension settings stay in the workfile: Filer > New keeps them, and Filer > Get brings in
  those of the drawing. After loading a drawing with switches off (e.g. `SWOFF`), turn them on before drawing.
- Setup prompts take only Space / Backspace and Enter; typed digits are ignored.
- Dimension options X / Y / True are letters on the `LIN HGHT` menu; in Absolute mode switch back first (F1 M),
  press the letter, then F1 A again. Chain / Baseline have no True.
- In Object mode click close to the end of a line; a click far from any object gives an Enter prompt.
- Saving over a name asks `replace ?`: a script that does not answer `y` goes astray.

## Display list, output devices, more traps (G5/G6 stage)

- **Display list** (off as installed): `cd \vcad53`, `enviro`, keys `3`, `s`, Enter, Enter, at "What type of display
  list hardware..." Space steps none -> Expanded memory -> Virtual memory, Enter to the end, `x`. The G5 copy
  (`~/work/versacad/g5`) used Expanded memory; `ENVIRO.ENV.nolist` and `.ems` there are the two files. Master
  and other copies were not changed.
- LaserWriter (PostScript spool): `enviro`, `n`, `o`, step the Drafting device to Apple LaserWriter. Put it back after.
- Library > Overlay changes the Base window (restore with Filer > Get). Ctrl-F5 > Full jumps to a tiny window.
- In Add > Symbol the number option is `S`; in the Library menu `D` is Delete and `R` dRive. Help key: `type '?'`.
- Keyboard input (iNput) accepts a point with keypad `*`.
- A stray hatch set can end up over other objects: check with `read2d.py`, then Hatch > Delete (screen redraw is XOR,
  so a fresh Filer > Get is the reliable look). The std font's zeros are slashed: not a stray line.
- Importing: DXF changes the base window to the drawing's extents.

## More traps (3D: G7/G9)

- `M` from the main menu, then `sleep 8 capture`. There is no help in 3D; prompts are in the program's own text (`U3DMES.TXT`, not kept here).
- Drive with typed points: F1 `a`, then `line X line Y line Z` per point. Letters go into the fields: F1 `d` before
  any menu letter. F1 does nothing inside the CAMERA menu.
- A highlighted coordinate field is locked (Z at start). Camera Eye > X/Y/Z locks an axis: Home/Up/Prior unlock.
- The device mouse adds up movement like a tablet: `home`, then big moves. Find / viewport picks are screen
  crosshairs (`goto X Y` works; move before clicking).
- WINDOW (F7) and UPDATE (F6) close only with `q`. The first key after a slow step is sometimes lost: screenshot.
- Inquire volume/area are wrong at the default Increment of 1": set 0.1 (not 0.01, which gave no answer).

## More traps (3D object editor: G8)

- Typed points in MODELING > Create: the `Absolute X:` prompts appear only **after the 3D cursor has been shown**
  (`move 40 -30` first, then F1 `a`). Without that nothing happens. Escape does not leave Add > Points (F1 `d`, `q`).
- Surface nodes are picked by typing the point's own coordinates; finish each with F1 `d`, `j` (Join).
- Set Add > Surfaces > Type before making a face with more than 4 corners.
- Escape does not leave Rotate/Scale/Image in one step, so the next letter may go into a prompt: screenshot.
- After Delete + Filer > Crunch, Transfer can fail with `CREATE surface workfile read error occurred!`; save the
  object, Get it again, then transfer.
- TRANSFER > Objects only lists; **Merge** transfers.

## More traps (G10/G11 stage: Bill of Materials, setup, utilities)

- BOM is a text program. Entry forms: Enter accepts a field, **F1** the record; typing overwrites in place (Ctrl-End
  clears the tail). In `vk.py`, a Return after `type ...` must be written `key Return`.
- After a count with symbols missing from the match table an error screen waits for Enter; keys typed blind go astray.
- At a new table's `maximum number of entries` an empty Enter silently gives up.
- ENVIRO: view and leave with Escape (aborts all changes). After `E` from the main menu there is an extra `Press any
  key` screen.
- Translator batch files: `AUTOCMD='call c:\u.bat'` with output redirected to files is the easy way; `vlink /d` needs
  the TWGES file in the current directory or a path.
- In the object editor, Camera > Full left the imported box off screen; merging it into an empty scene (Transfer >
  Merge at 0,0,0) gave a clear picture.

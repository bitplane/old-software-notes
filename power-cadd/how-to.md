# Starting and driving Professional Power CADD 6.5.0

The DOSBox-X test ran the executable's 19 October 1992 build. STATUS identifies it as ProPower CAD version 6.5.0. The accompanying documents and PHDR help call it 6.5.0w. The developer is Professional Power Cadd, Inc., New Orleans. No registration entry or clock adjustment was needed for the save and reopen test.

## Install and start

From the workshop root, in a persistent shell dedicated to this session:

```bash
S=programs/power-cadd/new/notes/scripts
export POWER_CADD_WORK=$HOME/tmp/oc-try-power-cadd
mkdir -p "$POWER_CADD_WORK/c/DIST"
unzip -nq programs/power-cadd/original/ppcadd/ppcad650.zip -d "$POWER_CADD_WORK/c/DIST"
"$S/start.sh" 1590 'cd DIST' 'install'
sleep 1
D=1590
. "$S/drive.sh"
key Return Return
txt 'cd \CAD650'
key Return
txt 'procad'
key Return
```

The two Enters acknowledge the installer and its completion. The installed copy is already present in the job's work folder, so later sessions can use `"$S/start.sh" 1590` directly. The startup script mounts `$POWER_CADD_WORK/c` as C: and runs `PROCAD.BAT` in C:\CAD650. If `POWER_CADD_WORK` is unset, it defaults to `~/work/power-cadd`. Set it to a distinct directory before installing if you need a fresh DOS C: drive. Use only the assigned hidden display numbers 1590 through 1599. Start from the same shell where you will issue controls. In this command sandbox, background processes are torn down when the command session ends. Run an interactive Bash via a PTY and use its stdin for subsequent commands. Stop the two processes from the same shell with `"$S/stop.sh" 1590` before closing it.

The VGA window is 640 × 480 in the CAD program and 720 × 400 in DOS and PHDR. The Xvfb startup disables GLX because this host's NVIDIA EGL loader crashed Xvfb on startup. DOSBox-X's built-in DOS mouse support works. The drive script uses real button-down and button-up events with a delay. After opening a full-screen dialog, let it render for about 0.75 seconds before interacting. The file browser may list a different set of visible files after a save or directory change. Verify the intended name before selecting a row. First load resumes the supplied working session. Clear it using `new_drawing` before making a test file.

## Controls

```bash
D=1590
. "$S/drive.sh"
main_menu
new_drawing
clk 543 11
clk 112 118
clk 381 118
main_menu
clk 550 23
clk 174 192
clk 318 320
save_drawing LINEBOX.DWG
main_menu
shot linebox-before
```

`main_menu` presses Escape twice to leave a tool or dialog. On the main menu Escape alone leaves you there. In PHDR use its eXit button. At a DOS prompt reached via SHELL, type `exit` to return to CAD. The main screen has coordinate reference and the [inventory](explored.md). `clk x y` clicks in DOSBox-X window coordinates. `at x y` moves without committing a point, `key Escape` sends a named key, `txt 'example'` types text, and `shot name [directory]` saves a PNG. Source the drive script again after a DOSBox restart to pick up the new window ID.

New drawing is DWG FILES (558,311), NEW DRAWING (558,11), then Escape. NEW DRAWING clears the canvas immediately. The submenu offers RESTORE and US UNITS in the default configuration. SAVE DRAWING is (558,53) inside DWG FILES. Click FILE NAME at (45,26) then type an unused DOS 8.3 name including `.DWG` and press Enter. Then click SAVE DRAWING at (300,413). Number, revision, and description are optional. A previously opened or saved drawing can prefill these fields. Clear or replace them when making a fixture from a reused session. The file is written in the current DOS directory of the file dialog, initially C:\CAD650\DRAWINGS. An active temporary group restricts what is saved, so clear grouping if you mean to save the full drawing. The helper assumes the current file dialog directory and sort state have not been changed.

## Verified cold reopen

Stage 1 drew a horizontal line from screen (112,118) to (381,118) and a rectangle from (174,192) to (318,320) on a new drawing. It saved [START.DWG](../testdata/START.DWG), 346 bytes, with drawing number `1`, revision `A` and description `Line and rectangle`. Save dialog.

I exited CAD through EXIT (542,346), saw the DOS prompt, stopped DOSBox-X and Xvfb, and relaunched both with the same drive. CAD resumed the session. To establish the file round trip independently of that session:

1. Run `new_drawing` and verify the canvas is empty.
2. Run `get_drawing_dialog`. This goes through DWG FILES (558,311), GET DRAWING (558,28).
3. Select the row for START.DWG. In the then-current list it was at (43,249). Selected row.
4. Click GET DRAWING at (300,413), or use `get_drawing_row 249` after checking the row. Escape returns to the main menu.
5. The [reopened drawing](../testdata/start-reopened.png) contains the same line and rectangle. The display was recentered on the geometry after reopening.

Host copies of generated drawings go into `new/testdata`. Keep vendor sample files and installed state in the working DOS drive. Drawing identity fields can be inspected in the GET DRAWING list before loading.

## Program documentation

- `INSTALL.TXT` describes installation, directory layout and graphics defaults.
- `RELNOTES.TXT` includes the quick tour, precision positioning summary and feature/release differences with the registered version.
- `CADMANUL.TXT` is the ProCadd Operations Manual. Sections 5–6 describe concepts and input, 7–9 drawing and editing, 10 files, plot and drawing setup, 11 symbols, 12 standard parts. Appendices cover macros, commands and keys, DOS and parameters.
- `PARAMS.TXT` details lower-case directives in SESSION\PARAMS, units, display, line/plot parameters and device configuration.
- HELP (537,380) launches the bundled `PHDR.EXE` reader on `CADDSTAR.PHD`. From the index, Tab or Shift+Tab selects a topic and Enter opens it. Mouse double-click is also offered. I opened Basic Concepts with Enter and returned to CAD via eXit (465,328).
- `1ST_INFO.TXT` is publisher and edition information. `PROCAD.BAT` calls `CAD.EXE`, launches PHDR when CAD returns the help status, and then relaunches CAD with `-q`.

## Finishing session, 29 December

`start.sh` and `stop.sh` now accept any display except 0 and 1, and `stop.sh` identifies DOSBox-X by the work path in its command line (reading its environment was refused). `save_drawing` in `drive.sh` can leave the dialog open with nothing written: fill all fields, and check that the file exists:

```bash
clk 45 26; txt 'NAME.DWG'; key Return; txt '1'; key Return; txt 'A'; key Return; txt 'title'; key Return; clk 320 413
```


## Writer stage

Click on the menu word itself (x about 545): at x=558 short words such as TEXT, LINE and EXIT are missed. F10 leaves CAD at once; DOSBox-X closes if `exit` is then typed. The scripts also worked with POWER_CADD_WORK set to another folder and display 2742.

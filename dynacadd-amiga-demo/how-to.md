# Running the DynaCADD 2.04 demo (Amiga, Ditek, 1992)

Four demo disks as LHA archives (`original/DynaCADD_1..4.lha`, from Fred Fish 603-605). The program calls itself
`DynaCADD 2.04 DEMO` (title bar); the program file says `2.04.02 (20.1.92)`. No key or dongle message has appeared.

## Start, drive, stop (all in the box, from the workshop folder)

    T=programs/dynacadd-amiga-demo/new/notes/tools
    J=~/tmp/oldcad-box/oc-learn-dynacadd-amiga/amiga
    tools/box timeout 120 bash $PWD/$T/setup.sh $PWD        # once (written after the session from the steps used; not run as a whole)
    tools/box timeout 60 bash $J/start.sh 211
    tools/box timeout 90 python3 $J/drive.py 211 sleep:15 shot:a
    tools/box timeout 30 bash $J/stop.sh

FS-UAE, Kickstart 3.1, A1200, 8 MiB fast RAM. `zoom = full` in `amiga.fs-uae`. Startup-Sequence:
`tools/startup-sequence.txt` (stack 60000; the ReadMe asks 16384; `CD` to the program drawer; `DynaCADD`).

**Screen mode is the trap.** DynaCADD copies the Workbench screen mode. On a plain 640x256 Workbench the program
is cut in half. Use a laced mode (here `IPrefs` with a PAL hires laced `screenmode.prefs`, 640x512). The ReadMe
wants at least 640x400. Nothing in the startup may print, or IPrefs cannot reset the screen
("Intuition is attempting to reset the Workbench screen").

Disk 1 holds the 68000 program (608284 bytes, used here), disk 3 a build full of 68881 instructions (533244 bytes,
needs an FPU: `--uae_fpu_model=68882`; not tried). The supplied `InstallHD` was not run: drawers of disks 1, 2 and 4
were copied into one `DynaCADD` drawer by hand, plus empty `Figures` and `Transfer`.

## Driving
- Picture coordinates: the Amiga screen is at x 127..944, y 69..709 of the 1024x768 shot. To hit a thing seen at
  (x,y), ask for (x+7,y+2): `335,511,1`.
- Menus (right button, pointer must be in the title bar): `207,77 drag:3:292,77:292,93` is File > Save Part.
  Titles at x: DynaCADD 207, File 292, Set 359, Tools 431, Images 518, GCP 594. Items are 15 px apart.
- `amiga:x` = Right Amiga+X.
- Typed commands need no click: `'@insert line '` (each word followed by a space).
- File selector: type in the File field, `Return`, then click OK (404,559). The File field takes a bare name, not
  a path: `Results:t.hpgl` made a file literally so named in the part's drawer.

## Open a file, plot a file
- Import DXF: `amiga:x`, click `DXF 2D` (477,339), type the name (file in `DynaCADD/Transfer`), `Return`, OK
  (404,559), then `NONE` (638,404), then `'@dzall '`.
- New part: menu Set > Drawing (`359,77 down:3 359,85 359,93 up:3`), `Activate Part` (335,321), OK to the warning
  (748,393), name, `Return`, OK; `Ok` to "No Drawing" (762,396); `Activate Drawing` (335,349), name, OK; OK (335,511).
  These coordinates worked for new names; an attempt to switch to `Tutor3D.PRT` this way did not end up in it.
- Plot: `'@output plotter '`, Config (572,445) `@HP-7580.PLT` Return OK, `Disk` (572,500), `PLOT` (857,510), bare
  name, Return, OK. The file is in the part's drawer on the host: `amiga/sys/DynaCADD/Parts/<part>/NAME.PFL`.
- Help text: `python3 -I tools/help2txt.py .../Config/Help.HLP`. Plot picture: `tools/hpgl2svg.py F.PFL F.svg`.

## Round 2: things that save calls
- Activate Part: the selector closes on `Return` after the name (no OK); wait 8-10 s. Then Activate Drawing
  (335,349), name, `Return`, wait, OK (335,511).
- `tools/drive.py` steps: `cmd:words` types a command with its trailing space; `p:x,y[,z]` gives a position by the
  coordinate box; `at:x,y` clicks a sheet position (mapping fits the view after `cmd:dzall`; edit it for other views);
  `sheet:NAME:shot1,shot2` joins with `tools/sheet.sh` (copy it beside drive.py; `C=3` for 3 columns).
- Put `sleep:2` between a command and its first click. File Transfer: DEF 349,339,1; DXF 2D 484,341,1; DXF 3D 605,339,1.
- Dialogs close with `Escape`. Keep one script under 180 s (`tools/box timeout 175`).

## Round 3
- After a warning `OK` is at 741,388; the "No Drawing" `Ok` at 724,392. Wait 20 s after a part or drawing name.
- After `Quit` (360,357) a Shell is left: click it, type `MakePlot` or `FontEdit`.
- ILBM to PNG: ImageMagick needs ilbmtoppm, not in the box; a small PIL decoder was used.

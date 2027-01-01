# Start, drive, stop (Wine in the box, display :145)

`W` = `~/work/terramodel` (inside the box `~/work/terramodel`). `notes/tools/` scripts expect to be in `W/tools/` and need `WORKSHOP` set to the workshop folder: `tools/box env WORKSHOP=$PWD bash W/tools/start.sh`. The copies in `W/tools` have it filled in already and are ready to run.

## Build from scratch
See `../try.md` steps 1-4 (innoextract, wineboot, setup.sh, regsvr.sh), then **add `ln -s program C:\tm2\Terramodel`** (now the last line of `tools/setup.sh`). Without it DWG/DXF export fails. The InstallShield run is not needed. The work folder is already set up.

## Run
- `tools/box bash W/tools/start.sh 25` (starts Xvfb :145, openbox, Terramodel on a 1280x930 Wine desktop)
- `tools/box W/tools/x "c X Y" "k KEY" "t TEXT" "w SEC" "s NAME"` (shots go to `W/shots/`)
- stop: Alt+X, then `tools/box bash W/tools/stop.sh`. Check with `pgrep -af oc-try-terramodel` in the box; if the sandbox is still there kill it by id. Never start a second copy while one runs. Then `kill` the ids in `W/openbox.pid`, `W/xvfb.pid`.
- Wine log: `W/tm.log`. For more, put e.g. `err+all,+loaddll,warn+module` in `W/winedebug` (the sandbox clears the environment).

## Positions (1280x960 screenshots)
- Menus without a project: File 18,41. With a project: File 34,41; New 56,61; Open 57,78; Save project 69,95; Export/Upload 58,232 > AutoCAD 344,394, ESRI 302,462.
- Menus with no project: Open 41,78.
- Command line 300,729. Layer box 209,62 (New 246,304 in its dialog). Open dialog File name 218,875; New dialog File name 200,877.

## Scripts
`new.sh NAME` new project in C:\d, discarding the current one; `pts.sh` five points (run after command po); `dxf.sh FILE [272]` AutoCAD export of everything (272 = version 2000, for .dwg); `pick.sh` crossing-window selection; `shp.sh` + `shp2.sh` shape export of points; `shapes*.sh` the shapes drawing; `res.py custom|menu|str|dlg FILES` reads PE resources; `ents.py *.dxf` counts DXF entities; `tmread.py *.pro` lists points and layer names.

## Help text
`python3 -I programs/roadeng-early/new/notes/tools/hlp2txt.py ".../tm2/program/Locale/English (US)/Tmodwin.hlp"` output was saved as `W/tmodwin_help.txt` (1.9 MB, topics start `=== Title`). It was produced by trying several extractors in turn; if that one gives only a few hundred bytes, use `programs/richpeace-garment-cad/new/notes/tools/hlp.py` or `programs/3d-home-architect-11/new/notes/tools/winhlp.py`. Other help: `Import-Export.hlp`, `TerramodelMaster.hlp` beside it. PDF: `W/x/app/Terramodel v10.61 Release Notes.pdf`.

## Added by the second agent (maximized window, 1280x960)
- The window starts at 1024x768; click its maximize button (990,16) and all positions below hold. With a project open, menus at y=37: File 31, Edit 62, View 96, Draw 134, Draft 172, DTM 208, Reports 251, Modify 300, Settings 349, Cogo 397, Roads 437. Command line 290,925.
- File: New 45,57; Save project as 60,108; Download/Import hover 60,215 then 330,215, AutoCAD 340,373, ASCII points 340,356. New/Open file name field 200,877 (click it first). Import wizard "Import >"/Next 418-445,281/276.
- `tools/re.sh NAME.pro` stops, starts, maximizes and opens (its open step is unreliable: double-clicking the entry in the dialog, e.g. `d 58 765`, worked). `tools/imp.sh`, `tools/sweep.sh LIST OUT` (try menu items from lines `label|menux|y[|subx|suby]` and make a sheet), `tools/sweep2.sh` (also clicks a centred OK box away), `tools/typed.sh OUT cmd...` (type commands, one sheet). A centred message box survives Escape: click 640,512.
- Keep one sweep under 180 s (about 25 items), and start the program only once: two copies were started once by mistake and one crashed.

## Third agent's helpers
`tools/e3lib.sh` (source it in a script run in the box): `cl CMD` (Escape, click command line, type), `sel Window|Layer|Points|...` (right-click select mode), `ok`, `undo`, `fld X text` (command bar field), `opn NAME.pro`, `sav NAME.pro`, `newp NAME` (C:\d), `line N,E N,E ...`, `mod Y` (Modify menu), `rep Y` (Reports menu), `sh_ NAME`, `sheet OUT NAME...`. Positions assume the maximized window; check a screenshot, the maximize click once did not take. On a busy machine allow 4-8 s after a menu click before typing into a file dialog; if a dialog is still open, later typing goes into it. Open dialog: click the File name box first. File names are relative to C:\d. xclip was installed in the box, but P3Pad put nothing on the X clipboard.

## Finer test drawings (data job)
`tools/fine-lib.sh` has the drawing helpers with their screen positions. New projects were made in `C:\d`; each `newp` of a name that already exists stops at a replace question, so use new names. Reopening many files in one session stopped responding to File > Open after some exports: restart the program when the title bar does not show the file asked for, and click "Discard the AutoSave files" if the recovery box comes up.

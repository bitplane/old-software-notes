# Running RoadEng (Softree) 3.138

Three 16-bit Windows programs in one install: Survey/Map (SURVEY.EXE), Location (LOCATION.EXE), Terrain (TERRAIN.EXE).
They do not run in Wine; they run in Windows 3.1 under DOSBox-X. Display :131.

1. Install once in Wine (32-bit InstallShield) from `original/RoadEng31.exe`: name "User", company "None", blank password,
   **No key**, C:\RoadEng, Typical. Copy `drive_c/RoadEng` to `C/ROADENG` of a Windows 3.1 disk and `windows/roadeng.ini`
   to `C/WINDOWS/ROADENG.INI`.
2. Scripts in `tools/` (work folder `$W`, default `~/work/roadeng-early`, with `C/`, `out/`, `shots/`, `scripts/`;
   `SHOP` = workshop folder). All run in the box: `tools/box bash SCRIPT`.
   - `boot.sh` starts the display (`x.sh`) if it is not up, then Windows with `win SURVEY.EXE` (`dos.sh`). Checked and
     repaired in the second round; SHOP is found from the script's own place. Run it as `tools/box timeout 150 bash .../boot.sh`.
   - `m.sh NAME 'c X Y' 'k ctrl+o' 't text' 's 3'` drive and screenshot to `shots/NAME.png`
   - `stop.sh` ends DOSBox-X; `end.sh` ends everything these scripts started (ids in `out/pids`)

Driving it:
- X Y are screenshot coordinates. Keys work ('k Alt_L' 'k f' 'k a' opens Save As); menu submenus are safer by mouse.
- Allow 4 s after opening a file dialog before typing, or the text is lost. Loading a Location sample takes about 40 s.
- Dismiss message boxes by clicking their button; Return/Escape sometimes did nothing.
- Unsaved changes bring "Do you wish to save changes to current Terrain?" (or "Location Design?") when opening or clearing.
- Module menu switches program; the others stay as icons at the bottom. Terrain asks about an internet tutorial: No.
- Changing Setup > Menus to enable "Demo mode only" groups may stick; copy C/WINDOWS/ROADENG.INI and
  C/ROADENG/Bin/*.INI first. (Not done in this round.)

Resources and help as text: `tools/neres.py FILE.EXE` (menus, dialogs, strings, accelerators) and
`tools/hlp2txt.py FILE.HLP`, run with `python3 -I` on C/ROADENG/Bin. SURVEY, LOCATION, TERRAIN and CABLE .HLP decode
fully (158, 217, 345, 47 pages): the writer should extract and use them.

Third round: to start straight in Terrain (or another module) replace SURVEY.EXE in the dosbox.conf that dos.sh writes
from dosbox.conf.in. After stop.sh, run x.sh only if the display is gone.

Writer's session: `EXE=TERRAIN.EXE` (or LOCATION.EXE) before `boot.sh` starts straight in that module (dos.sh now reads
it). On a busy machine a mouse click can land short; use the button's letter (`k n` for No, `k alt+c` to close a preview).

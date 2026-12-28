# CADTERNS: how to run it here

Written by the start stage and added to by explore stage 2, 28 December 2026. `T` below is `programs/cadterns/new/notes/tools`,
`W` is the work folder `~/work/cadterns`, pictures are in `$W/shots/`.

## State of the programs

| What | Runs? | Where |
|---|---|---|
| 5.0.34 Limited Version (serial `LV`) | yes | 32-bit Wine 9 (boxed) |
| 4.0G Limited Version (`lv4_0g.exe`) | yes | Wine 9, and better: Windows 3.1 in DOSBox-X |
| AutoSketch 2 demo (comes with both) | yes, **only** in Windows 3.1 in DOSBox-X (crashes in Wine 9 and 11) | |
| 4.0G full (`ver4_0g.exe`) | no: setup asks for a Serial No. ("shown on the end of the software box"); `LV` is refused | |
| 5.0.34 Lite / Pro | same installer as LV, needs a serial we don't have | |

**Saving does not work in the Limited Version** (details below). Loading a `.ctn` does (v5).

## Start at once

Display :2540. Work folder already holds both set-ups, installed.

```sh
T=~/oldcad-data/programs/cadterns/new/notes/tools
$T/xvfb.sh                 # hidden display, pid in $W/xvfb.pid
$T/cups.sh start           # private printer; v5 needs a printer to exist
# A: version 5
$T/run.sh 'C:\Program Files\Cadterns\Cadterns.exe'; sleep 25; $T/ui.sh shot a1
# B: version 4.0G LV in Wine (needs its own folder as current directory)
$T/run.sh start '/d' 'C:\CAD4LV' 'C:\CAD4LV\cadternw.exe'
# C: Windows 3.1 (4.0G LV + AutoSketch). Don't run together with A or B.
$T/dos.sh work; sleep 3; $T/ui.sh shot a1
$T/v4sheath.sh             # from Program Manager: start 4.0G, enter the demo sheath, show preview
$T/stop.sh                 # ends Wine only
$T/stop.sh all             # ends Wine, DOSBox-X, openbox, printer, display (only ours, by id)
```

Stage 1 helper functions (mk, meas, prev, setf, setm, sete, opts): `$W/my/lib.sh`.
`ui.sh`: `shot NAME`, `click X Y`, `dclick`, `key ...`, `type TEXT` for Wine;
`pclick X Y`, `pdclick X Y`, `go X Y` for DOSBox-X (mouse is captured, so it is pushed to the
top-left and moved in small steps; `shot` then pictures just the 800x600 window, so picture
points = click points). `key` and `type` work in both. `xdotool mousemove --sync` hangs when the
pointer is already there; don't use it.

## Version 5 (Wine): driving it

- Start box "CADTERNS Custom Patternmaking Tutorial": Demo (538,433), Tutorial (538,481),
  Program (538,529), Exit (538,577).
- Menus with a maximised sloper window: File (31,37), CAD Program (84,37), Tools (145,37),
  Window (190,37), Help (234,37). With no window: File (14,37), CAD Program (69,37),
  Tools (128,37), Window (174,37), Help (219,37). Options: Tools then (169,57).
  Toolbar: New (11,59), Open (33,59), Save (56,59), Print (79,59), Delete (102,59), Help (125,59).
- Folders (tabs): Definition (50,89), Measurements (182,89), Sloper Preview (306,89).
  Zoom box (198,60). Close the sloper window (1016,36).
- Definition fields, x=648 (double-click, Home, shift+End, type, Tab): name y=166, height 214,
  bust/chest 262, waist 310, hip 358, weight 406. Apparel: women (290,165), men (290,181).
  Sloper y: 221 237 253 269 285. Wait 3-4 s after New before clicking the lists.
- Measurement rows: y = 151 + 19*(n-1); personal x=448, ease x=726.
- Warning boxes: Yes (479,420), No (548,420). Leaving a folder with a bad value opens them and the
  next clicks go to the box, so look before going on.
- **Do not tick "Group sloper pieces"**: every preview then crashes, also after a restart; put
  `GroupMode=False` back in Cadterns.ini. `Cadterns.ini.start` in $W is a good copy.
- `enter.sh TYPE_Y EASE_Y UNIT_Y NAME HEIGHT BUST WAIST HIP` fills in a womenswear definition
  (y values in its header). `demo-sheath.sh` makes the demo sheath with the tutorial's changes.
- Open: toolbar (33,59), type the file name, Return. Files are in
  `C:\users\user\Documents\Cadterns\Slopers` = `$W/box/pfx/drive_c/users/user/Documents/Cadterns/Slopers`.
- Print: toolbar (79,59); Print What boxes (661, 212/228/244); Full scale (661,292), Fit to single
  sheet (661,356); OK (931,479). One print job per folder ticked. Read the pages from the spool:
  `$W/box/cups/spool/d0000N-001` (PostScript; render with `gs`). No `print.ps` appears
  (cupsd may not write there).
- Program's own files: `$W/box/pfx/drive_c/users/user/AppData/Roaming/Cadterns/`
  (Cadterns.ini, CADRunLg.txt, CADSetLg.txt, CADErrLg.txt, CADCurSloper.ctn) and
  `.../drive_c/ProgramData/Cadterns/`.

## Version 4 and AutoSketch (Windows 3.1)

- C: is `$W/win31/C`. 4.0G LV is in `C:\CAD4LV` (with AutoSketch `sketch.exe`), settings in
  `C:\WINDOWS\CAD4LV.INI`. Setup files: `C:\IN4L` (LV), `C:\IN4F` (full).
- Program Manager: "Cadterns LV 4.0" icon (200,215). Start box buttons at x=428, y = 318, 366,
  414, 462. Menus: File (38,27 once a sloper is open, maximised).
- The tutorial (button 2, printer question `y`, then the Demo button at (709,125) over and over)
  runs to the end here, **including loading AutoSketch** with the sheath. It asks for a print file
  name once (Windows prints to FILE:; `c:\tut.ps`). At "Load AutoSketch" press its Demo button
  (709,125) when the file box appears; OK alone does nothing.
- In AutoSketch: File (19,27). Exit with Alt+F, X, then `n` to "save changes".
- After the tutorial returns from AutoSketch, Cadterns stopped responding (restart DOSBox-X).
  After CAD Program > AutoSketch > Load Sloper from **Program** mode it goes on working.
- **Never send Alt+F4**: it closes DOSBox-X itself, also with a Windows dialog on top.
- The pointer is moved in steps, so long chains of clicks can pass a 3-minute limit.

### AutoSketch on its own, and writing files with it

- Program Manager, File > Run, `c:\cad4lv\sketch.exe`. New (19,27 then 40,46) asks for a template;
  Cadterns' inch one is `cdtrnsin`. All points can be typed (`2,2` Enter).
- Shell helpers used for `testdata/` (`rec`, `play`, `newdwg`, `letter`, `printer HP|PS`,
  `printfile`): `$W/c2/lib.sh`.
- Save/Save As/Export/Part Clip are refused. Custom > Record Macro writes `NAME.MCR` into
  `C:\CAD4LV`; Custom > Play Macro runs it.
- Printing: File > Sheet Setup, Letter Tall, scale 1:1; File > Print to FILE: (name is asked).
  PostScript printer: Apple LaserWriter II NT. For HPGL add "HP 7475A [HP Plotter]" in Control
  Panel > Printers > Add (the drivers are in `C:\WINSET`), connect to FILE:. Choose the printer in
  File > Print Setup. 7475A paper size is in its Setup box, Size menu.
- `gs` could not read PostScript under `/data` here; copy to `$W` and render there.

## Saving: what was checked

Nothing the user does wrote a sloper file, in any set-up:

| Where | What happened |
|---|---|
| v5, own measurements (skirt) | File > Save As greyed (s21, s22) |
| v5, demo sheath | toolbar Save opens "Save As"; a name changes the title to `[MiniMum.ctn]`; no file is written (file trace shows only a look-up). Same in Wine 9 and 11 (s37–s42, b05) |
| v5, opened `.ctn` | the same: title changes, no file (o10, o11) |
| v4 LV, Wine | Save, Save As, Delete greyed on the demo sheath (c10) |
| v4 LV, Windows 3.1 tutorial | Save As "minimum": title `minimum.pat`, no file (k3–k5) |
| v4 LV, Windows 3.1, Program | File > Save As: no dialog, window stops responding, no file (m07–m12, n01–n04, seen twice) |
| AutoSketch demo | Save As: "This feature is not available in the AutoSketch Limited Demo version." (l06) |

The program's message "LV Limitation: Only slopers with the demo measurements can be saved or
printed from this CADTERNS Limited Version program. Please run demo again." appears on Print for
any other sloper; on OK that sloper is thrown away and the start box returns. The demo sheath
prints but doesn't save. `.dxf` files are made by Pro only. So: **CADTERNS' own `.pat`, `.ctn` and `.dxf`
need a Lite or Pro serial.** The AutoSketch demo does write macros and printouts (below), and those are
what `new/testdata/` holds.

One `.ctn` of the tutorial sample exists, `Documents/Cadterns/Slopers/TESTOPEN.ctn` (544 bytes), a
copy of `CADCurSloper.ctn`, which v5 wrote from its error handler when the
tutorial crashed (Error 70, below). It holds the tutorial's sample sheath, so it is a specimen for
the format, not a test drawing of ours. Copied into the Slopers folder, it opened after a restart
with every value, including the two changed ones (o04, o05). Making files of our own by forcing
that crash would be a way round the Limited Version's limit; not done, the owner's call.
(CADCurSloper.ctn itself has since been overwritten by the Group-option crashes; see explored.md.)

## Traps and things that failed

- v5 start box "1 Demo": "Error 53: Path or file not found in subroutine CADAutoSketch" and the
  program ends.
- v5 Open of a name that doesn't exist leaves a 0-byte file of that name.
- v5 tutorial: after the preview, the Demo button at the print step gives "Error 70: Permission
  denied - file already open in subroutine CommandDemo" and the program ends (Wine 9 and 11).
- v5 without any Windows printer: "Error 91 ... GetDefaultPrinterTrap". Hence `cups.sh`.
- v5 first run deletes the folder setup was run from. Run setup from a copy.
- v4 started from another folder: "CADTERNS cannot find file cadterns.cfg".
- Wine 11 (WoW64): AutoSketch crashes; needs `--map-user` if another user owns `/tmp/.wine-0`.
  Not needed now. Its old prefix `$W/work/wp` is left over and unused.
- 32-bit Wine 9: AutoSketch crashes (winevdm page fault); v4 tutorial did too once.
- DOSBox-X: one large relative mouse move gets lost; `ui.sh` moves in steps.

## Building it again if the work folder is gone

- Unpack: `7z x` on each of the three `.exe` in `original/` (copy first) into its own folder;
  v5 then has `Cadterns.CAB` (`7z x`/`cabextract`: program, `CADHELP.HLP`, `SKETCH.EXE`, samples).
- Help text: `python3 -I $T/hlptext.py CADHELP.HLP > out.txt`. Already in `$W/help/`
  (`v5.txt`, `v4.txt`, `sketch.txt`, `readme-v4.txt` from the 4.0G `README.WRI`).
- Wine box (`box.sh`): `$W/wine9` is a copy of `programs/cadre/setup/wine9`; `$W/lib32` is cadre's
  `setup/lib32` plus i386 CUPS libraries (`apt-get download` of libcups2t64:i386 and what it
  needs, unpacked with `dpkg -x`, nothing installed); `$W/passwd` is a two-line passwd file
  (root, and `user` with your uid and home `/home/user/box`). Prefix: 32-bit, `Z:` link removed.
- Install v5: copy the unpacked folder to `C:\install5`, `cups.sh start`, `run.sh
  'C:\install5\setup.exe'`: licence "I agree", User "Test", Serial `LV`, default folders.
  v4 LV: run its `setup.exe` likewise, default `\cad4lv`.
- Windows 3.1: six disk images (ours came from another job's folder) extracted to
  `$W/win31/C/WINSET`, `tools/win31-answers.shh` copied there as `A.SHH`, `dos.sh install`
  (unattended; ends at `C:\WINDOWS>`), then add `MouseSpeed=0` under `[windows]` in `WIN.INI`,
  `dos.sh work`, File > Run `c:\in4l\setup.exe` (Enter, Alt+A, Enter).

File formats: `format.md`; reader `python3 -I $T/cadterns.py FILE...`.

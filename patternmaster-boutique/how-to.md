# Running PatternMaster Boutique 2.2 Demo in the workshop

The download `original/pmbdemo.exe` (Wise installer, "Pattern Master: Boutique 2.0 Demo") installs
and runs under wine 11. The program calls itself "Pattern Master: Boutique v. 2.2 Demo" (About:
Version 2.2; file version 2.01.0007; written by Lisa Shanley, Ph.D. and Dianne Tatara, Ed.D.,
Wild Ginger Software). No key or dongle.

Work folder: `~/work/patternmaster-boutique` (`$W`). It already holds an installed prefix,
`$W/wine`. Displays :2560 to :2569 only. Scripts are in `notes/tools/` (here).

## Start, drive, stop

    T=~/oldcad-data/programs/patternmaster-boutique/new/notes/tools
    $T/start.sh              # Xvfb :2560 (1024x768) + the program; leaves shots/start.png
    $T/start.sh welcome      # the installed shortcut's welcome menu instead
    $T/shot.sh NAME [WxH+X+Y]      # $W/shots/NAME.png
    $T/click.sh X Y [1|3] [double]
    $T/key.sh Return Escape Delete ...
    $T/type.sh "text"
    $T/drag.sh X1 Y1 X2 Y2
    $T/sheet.sh NAME         # Print Design Sheet: keeps the DXF as $W/dxf/NAME.dxf + picture
    $T/stop.sh [all]         # wineserver -k for this prefix; "all" also stops our Xvfb
    $T/movie-frames.sh Yardage 5   # play one of the maker's movies, save frames in $W/movies/

For wine commands of your own: `. $T/env.sh`, then `nwine ...`. It runs wine inside `bwrap` with
no network, host name `pc`, user `user`, and `/home`, `/data` and `/run/cups` hidden apart
from the work folder. The prefix has no `Z:` drive. Always use `nwine`, never bare `wine`.
Don't run `wineserver -k` without `env.sh` sourced.

## Making the prefix again

    . $T/env.sh; $T/xvfb.sh
    nwine wineboot -i; rm ~/work/patternmaster-boutique/wine/dosdevices/z:
    mkdir -p $W/wine/drive_c/in; cp .../original/pmbdemo.exe $W/wine/drive_c/in/
    nwine reg add 'HKCU\Software\Wine\Explorer' /v Desktop /d Default /f
    nwine reg add 'HKCU\Software\Wine\Explorer\Desktops' /v Default /d 1024x768 /f
    nwine 'C:\in\pmbdemo.exe'

Installer: Next, Next (blank text page), Next (folder `C:\BoutiqueDemo`), Next, wait, Finish.
The wine virtual desktop matters: without it the main window is only 772 x 455.

A print-to-file printer "PSFile" was added with `$W/bin/printer.reg` and `$W/bin/psfile.ppd`
(put the PPD at `C:\windows\system32\spool\drivers\w32x86\3\psfile.ppd`, then
`nwine regedit` the .reg). **The Devices value must name wineps.drv**, or printing shows a grey
preview and "Pages: 0" (the program calls CreateDC("wineps.drv","PSFile") and wine then looks
up the driver in this key):

    nwine reg add 'HKCU\Software\Microsoft\Windows NT\CurrentVersion\Devices' /v PSFile /d 'wineps.drv,FILE:' /f

(Done in the work folder's prefix.) Don't set up a CUPS server of your own: auto mode refuses it.

## Fixed screen positions (1024x768)

- Menu bar y=38: File x=17, View x=49, Help x=83. File > Exit 38,61.
  Help: Contents 114,61; Technical Support 136,80; About 139,107.
- Toolbar y=62: Zoom All 55, Zoom Window 76, Show Full Screen 99, Show Small Screen 121,
  Show/Hide Sloper 148, Print Design Sheet 176 (the blue "i"), Help 198. Seam allowance
  list arrow 384,62.
- Measurement screen: Next 700,511; Back 645,511.
- Print window (fills the screen): scale list 58,46 (arrow 99,46); All to Black 348,33; line
  weight arrow 434,53; page setup 481,45; printer icon 524,45; X (close) 554,45. In the "Print"
  box: Yes 416,446, No 514,446, Cancel 612,446. "Print to File" box: type a name, OK 337,82.
- Measurement screen: Next 700,511; Back 645,511.
- Print window: scale list 60,97; page setup 483,96; print 527,96 (the icon marked "V2");
  close 864,63.
- Category bar (left). On the Blouses screen: Blouses y=88 (top), Coats 619, Dresses 636,
  Jackets 653, Jumpsuits 670, Pants 687, Sheaths 704, Skirts 721, Accessories 738 (x=36).
  On other screens the bottom group sits about 17 lower: **take a screenshot before clicking
  a category.** On the Accessories screen all names are at the top: 88, 105, 122, ... 224.
- Part icons under the current category (Blouses): Bodice/Torso 35,130, Sleeve 35,188,
  Collar 35,247, Pocket 35,305, Skirt or Pants 35,363. Each category header above pushes
  them down 17.
- Redraws are slow: wait 4 to 6 s after changing category or part before a screenshot.

## Traps

- **Typing is ignored on the measurement screen** (digits and letters; Delete does work).
  It is the demo: typing works in other boxes (e.g. Accessories > Around Forehead, file
  dialogs). So the chart is always "Sample Measurements".
- **These end the program** (tried): "Print Design Sheet" on the Accessories screen (no message;
  `Error.txt` in the program folder gets error 438); "Back" on the measurement screen (error 53,
  wants a `Welcome.exe` the demo lacks); an empty Accessories > Templates "Finished Width:"
  (error 13). Restart with `start.sh`.
- A measurement box emptied with Delete, then Next: "Run-time error '13': Type mismatch".
- Help > Contents and the toolbar "?" say "Cannot find 'Boutique.HLP'. Do you want to find
  this file yourself?" The demo has no help file.
- The welcome menu's two movie buttons give "Run-time error '53': File not found" under wine.
  `movie-frames.sh` runs the player directly, which works.

## Saving, printing, export (the demo's limits)

- File menu holds **only Exit**. No New, Open, Save, Save As, Print or Export anywhere, and
  no message about it: the commands are simply absent. No Pattern Editor or Yardage
  Calculator (only movies of them).
- The only file the user can get: opening **Print Design Sheet** (blue "i" on the toolbar)
  writes `C:\BoutiqueDemo\DesignFile.dxf` (AutoCAD R11/R12 DXF, `AC1009`), overwriting the
  last one. It holds the **design sheet only**: the front sketch of the garment as blocks, and
  about 30 lines of text (chart name, date, garment type, style settings). Not the pattern
  pieces. No file dialog and no message.
- The Print Design Sheet window **prints that sheet** (1 page, Full / Half / Quarter / Fit to
  Paper) to the Windows printer; here to a PostScript file. Details in explored.md, section B.
  The pattern pieces cannot be printed.
- **Nothing persists.** After Exit and a restart the choices are back to defaults.
  `DesignFile.dxf` is still on disk, byte for byte (checked with a V-Neck blouse), but the
  demo cannot open any file. Opening it again must be done elsewhere (our `dxfpng.py`, a
  DXF reader, or a CAD program such as the Visual CADD job's setup: not tried).

## The program's own files

- `Drawings\*.vcd`: the sketch symbols, "2.0.4.Visual CADD Drawing V..." files, i.e.
  Visual CADD drawings. `programs/visual-cadd/new/notes/format.md` and
  `read-visual-cadd.py` are about this format. The drawing engine is `CADEngine.ocx`.
- `DesignFile.dxf`: see above. Lines carry `WILDGINGER` extended data (1001 group).
- `Movies\*.scm`: Lotus ScreenCam movies, played by `Scplayer.exe` there.
- `INSTALL.LOG`, `PMOpening.wav`, `UNWISE.EXE`, `BACKUP\`.

## Help and text for later stages (in `$W/help/`)

There is no help file, manual or readme. What there is, as plain text:

- `measurement-help.txt`: how to take each measurement (shown on the measurement screen).
- `forms-compact.txt`: every form's frames, options and labels, taken from the exe with
  `tools/vbforms.py` (full list with control names in `forms.txt`). Order is not screen order.
- `pattern-editor-strings.txt`: the full version's Pattern Editor command names, two-letter
  codes and prompts, from the exe's string table.
- `exe-utf16.txt`, `exe-ascii.txt`: all strings (includes the design sheet's text lines and
  part names such as "Skirt Front", "Cut Two on Fold").
- `$W/movies/NAME/`: frames from the maker's movies (PatternEditorProject, Yardage,
  PrintStyle), with their on-screen captions. They show the **full version**, so anything
  taken from them must be marked so.

What is known about the full program, from the movies, the strings and the maker's archived site,
is in `full-version.md`.

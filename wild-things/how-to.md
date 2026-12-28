# Running Wild Things! in the workshop

It runs in wine 11.0 (a 32-bit VB6 program). No key, dongle, patch or time limit: it calls
itself freeware and fully functioning. The maker's setup installs version 1.0 (About box:
"Copyright (c) 1998-2003, Wild Ginger Software, Inc. / Software Written and Developed by: Lisa
Shanley, Ph.D. / www.wildginger.com").

Scripts are in `notes/tools/`. Defaults: `WORK=~/work/wild-things`, `DISP=2570`
(set both to use another folder or display; this job's displays are :2570 to :2579).

```sh
T=programs/wild-things/new/notes/tools     # from the workshop root
$T/xvfb.sh            # hidden display
$T/install.sh         # only if $WORK/work/wp does not exist: prefix, setup, runtime DLLs (~1 min)
$T/start.sh           # private printer + program, on to the main screen, screenshot shots/main.png
$T/ui.sh shot NAME    # also: click X Y, dclick, drag X1 Y1 X2 Y2, key, type
$T/procs.sh           # our processes, by WINEPREFIX
$T/stop.sh            # end the program (this prefix only); "stop.sh all" also stops our Xvfb
$T/cups.sh get FILE   # copy the PostScript of the last print job
$T/cups.sh stop       # stop our print server
```

The prefix made in the first stage is already in `~/work/wild-things/work/wp`, so just
`xvfb.sh` and `start.sh`. `install.sh` was run once from scratch in a second folder and worked.

## What the setup lacks

The setup is a Wise installer and installs into `C:\WGWildThings` (clicks: Next four times,
Finish). It does not bring the Visual Basic 6 runtime (`MSVBVM60.DLL`) or `MFC42.DLL`, which
its CAD control `CADEngine3.ocx` needs. Without them nothing opens (black screen, "Library
MSVBVM60.DLL ... not found" in `run.log` with `WINEDEBUG=err+all`). `install.sh` copies both
from `programs/arcon/setup/x/arcon/out/DLLs/` (read only) into `syswow64` and registers them
and the program's OCX files with the 32-bit `regsvr32` (the setup's own registration of
`CADEngine3.ocx` fails without MFC42). On a real Windows 98/XP PC these DLLs are normally there.

## Traps

- **Help, Sewing Inst. and the web buttons start the computer's real browser** through wine's
  `winebrowser`. The scripts
  switch `winebrowser` off (registry and DLL override) and give wine an empty HOME, so those
  items do nothing. Keep it that way. Read the two PDFs instead (see below).
- **A right click ends the program** in the sketch window (lower right of the main screen) and on
  the Embroidery drawing. No message. The window stays painted but the process is dead
  (`<defunct>`), so check with `ps`, not by screenshot; `stop.sh` and `start.sh` again.
- Printing needs a printer. `start.sh` starts a private CUPS server whose one printer, `Paper`,
  goes to /dev/null and keeps the job files; `cups.sh get` fetches the PostScript. A printer
  with `file:` output into the work folder failed ("could not open the output file").
- Print first shows the Windows "Print Setup" box (OK or Cancel: both go on), then the Print
  screen; the print icon there asks "Are you ready to print?" (Yes).
- `Patterns.las`, `pocket.las` and `StyleSheet.dxf` in `C:\WGWildThings` are overwritten without
  asking. Copy them out straight after.
- Dragging (Print screen Piece Select, Embroidery) needs a press, several small moves and a
  release; `ui.sh drag` jumps and often moves nothing. Click the thing first, then:
  `xdotool mousemove X1 Y1 mousedown 1`, about 20 `mousemove` steps with short sleeps, `mouseup 1`.

## The program's files, and opening one again

The program has no Save and no Open for patterns (its help: "does not provide for saving
patterns and embroidery designs"). But the Print screen writes its own working files and reads
them back:

| File | Written | Shown on |
|---|---|---|
| `Patterns.las` | the moment Print is clicked; on entering Embroidery and by its Print Pattern | PATTERNS tab |
| `pocket.las` | when a pocket style is chosen, and by Print (the exe also spells it `Pocket.las`) | POCKET tab |
| `StyleSheet.dxf` (AutoCAD R12) | the moment Print is clicked | STYLESHEET tab |

To open a saved one again after a restart: stop the program, copy the file into
`C:\WGWildThings` under that name, `chmod 444` it, start the program, choose **different**
settings (so you can tell them apart), and click Print. The program cannot overwrite the file
and shows the old one. With a read-only `StyleSheet.dxf` a box "CADE~CBR: Can't open file"
appears first: OK, then Print Setup OK. With only `Patterns.las` read-only there was no message.
`chmod 644` afterwards. This was done for all the files in `testdata/`.

## Screen points (1024 x 768)

- Welcome: Create Wild Things! (510,223), Wild Ginger on the Web (510,280), More Fun Stuff
  (512,334), Exit (509,394).
- Main menu, x=170: Print y=103, Embroidery 149, Sewing Inst. 195, Help 217, Units 263,
  About 286, Exit 309.
- Hats, radio x=245: Sun Hat y=93 then every 15: Beret, Baseball Hat, Visor, Ear Muffs, Ear
  Warmers, Ski Hat, Rain Hat, Newsboy Cap (213). Drop-down arrows x=322: Around Head 244,
  Brim Depth 271, Band Height 298, Diameter 325.
- Wraps, x=245: Evening Wrap y=384 then every 15: Tunic, Poncho, Apron, Shawl, Cape (459).
  Arrows x=324: Finished Length 490, Finished Width 517.
- Bags, x=359: Tote y=91 then every 18: Gym, Yoga Mat, Waist Wallet, Back Pack, Evening,
  Shoulder, Travel Tote, Drawstring, Carrying Case, Ergo, Clutch, Tie Bag (307). Arrows x=436:
  Height 343, Width 364, Depth 385, Diameter 406.
- Footwear, x=479: Slippers 96, Booties 114, Thongs 133. Arrows x=538: Length 169, Width 199.
- Pocket, x=473: No Pocket y=270 then every 15: Patch, Pleated, Chevron, Bellows, Pouch,
  Tulip, Round, Slant, Tucked, Accordian, Square Cargo (435). Flap box (479,462). Arrows x=538:
  Height 496, Width 517.
- Print Setup: OK (596,518), Cancel (678,518).
- Print screen: scale list (100,45), Page Select (128,37), Piece Select (128,54), Rotate
  (231,45), Flip (268,45) and (297,45), All to Black (336,32), line width (424,52), printer
  properties (468,45), Print (514,45), Close (567,45). Tabs y=78: PATTERNS x=55; STYLESHEET
  x=150, or with a pocket POCKET x=150 and STYLESHEET x=248.
- "Are you ready to print?": Yes (415,446), No (514,446), Cancel (610,446).
- Units box: Inches (458,259), Centimeters (458,289), Save (508,357). About: Close (508,545).
- Embroidery screen, x=180: Back y=99, Open Image 145, Scale 168, Rotate 191, Copy 214, Flip
  Horz. 237, Flip Vertical 260, Zoom All 283, Zoom Win 306, Zoom In 329, Zoom Out 352, Group
  398, Ungroup 421, Print Pattern 467, Help 490, Exit Program 513. "Return to previous
  screen?": Yes (478,414).

## Help and other sources

In `~/work/wild-things/help/` (remake with `pdftotext -layout` from `C:\WGWildThings`):

- `WildThingsHelp.txt`: the 14-page help, as text; `helppage-01.png` to `-14.png` its pages.
- `WildThingsSewingHelp.txt`: 26 pages of sewing instructions, yardage and pattern pieces for
  each style.
- `WildThings-exe-strings-utf16.txt`: the program's own wording (piece names, style sheet
  fields, messages).

The help is older than the program in places: it and the sewing instructions have a "Wrap
Vest", which the program does not list, and nothing on Tunic, Poncho or Cape; the help says
"Tile Select" where the screen says "Page Select".

Also installed: `WildThingsSymbols.pat` (DXF text, despite the name), `Booties.vcd` (a Visual
CADD 2.0.4 drawing, the maker's booties pattern), an empty `Embroidery Images` folder,
`ReadMe.txt`.

## Added in stage 2

- The files are written as soon as Print is clicked; no print job is needed.
- `notes/tools/save.sh NAME`: saves what is chosen now to `$HOME/tmp/oc-try-wild-things/saved/all/`
  (`NAME.LAS`, `NAME-STYLE.DXF`, `NAME-POCKET.LAS`) and closes the Print screen.
- `notes/tools/setv.sh X Y N`: sets the drop-down whose arrow is at X,Y to list entry N (0 =
  first). Needed because typing is ignored and the first arrow key counts from a stale position.
- `python3 -I notes/tools/reopen.py [NAME ...]`: swaps files from `testdata/` into the program
  and photographs them (start the program first).
- `python3 -I notes/tools/las_read.py [--svg OUT.svg] FILE.LAS ...`: reader for the format
  (`format.md`).
- A read-only `StyleSheet.dxf` box "Can't open file": OK is at (513,417).
- Screen points: Pocket radios x=473, No Pocket y=270 then every 15; Flap (479,462).

## Added in stage 3

- Embroidery screen: enter with menu Embroidery (170,149); **Back is at (165,99)**, then Yes
  (478,414). Open Image (180,145): its box starts in `C:\WGWildThings\Embroidery Images`
  every time, so put test pictures there (the path is stored in the `.las`, and that one holds
  nothing of ours). File rows x=450, y=275, 288, 301; Open (777,526).
- Scale box: horizontal percent field (724,178), Apply (722,280), close (762,141). Rotate box:
  90 degrees radio (687,262), Apply (720,449).
- Units box: Inches (458,259), Centimeters (458,289), Save (508,357).
- Print Setup: paper size drop-down (531,435), Portrait (638,434), Landscape (638,467).
- To save an embroidery drawing: Print Pattern (180,467), OK in Print Setup; `Patterns.las` is
  then on disk.

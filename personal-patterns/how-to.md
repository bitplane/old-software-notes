# Running the Personal Patterns demos in the workshop

Water Fountain Software, Inc. (New York). Four installers in `original/`, all working.

| Installer | What it installs | Runs in | Main exe (date) | Demo limit (the program's own words) |
|---|---|---|---|---|
| `PP4DelDemo.exe` | **Personal Patterns 4 Deluxe Demo** (About: "Copyright 1999 ... R3 112599"), **the main subject** | Wine 11.0 | `PP4 Deluxe Demo.exe`, 32-bit (Feb 2001) | "only the semi-fitted blouse front, basic pant front, and basic sloper front bodice will print". Also seen: the drawing window's "File menu" and "Print" buttons are greyed |
| `PP4Demo.exe` | Personal Patterns 4 Demo (no Design/Draw, women's sizes only) | Wine 11.0 | `Personal Patterns 4 Demo.exe`, 32-bit | same printing limit |
| `Jktdemo.exe` | Personal Patterns Designer Jackets and Suits (window title "Personal Patterns Jackets") | **Windows 3.1 in DOSBox-X** | `JACKETW.EXE`, 16-bit (Nov 1998) | "functional in all ways except that printing is disabled" |
| `Chlddemo.exe` | Personal Patterns for Children 2.0 Demo | **Windows 3.1 in DOSBox-X** | `CHILDWIN.EXE`, 16-bit | "completely functional except you can only print a front bodice" |

Wine does not do the 16-bit pair: both installers exit silently, and the installed
`JACKETW.EXE` crashes (`CHILDWIN.EXE` was not tried in Wine).

## What saves (checked in this stage)

| Program | File | Opened again after a restart? |
|---|---|---|
| PP4 Deluxe | `.mes` measurements (text) | yes, the changed value showed |
| PP4 Deluxe | `.ptn` drawing (text), saved by answering **Yes** when closing a changed Drawing window | **no way found in the demo**: "File menu" (Open) is greyed; a command-line argument is ignored |
| Jackets | `.wfs` measurement group (binary), File > Save measurements > To new group | yes, values identical |
| Jackets | `.txt` measurements report, File > Save as Text file | plain text, not for reopening |
| Children | `.chl` measurements (text), Save with a different name | yes, values identical |
| all four | print-out of patterns (PostScript via a Wine printer on FILE:) | tried only in Deluxe (sloper front bodice: 4 Letter pages at 100%) |

DXF: the Deluxe has "Export as CAD file" in the greyed drawing File menu and needs
`PP3DXF.exe`, which the demo does not ship. Jackets has "Make DXF Files" / "Export to DXF
file" in its print dialogs, but the demo hides the print/DXF buttons (seen in the jacket
pieces dialog; the skirts/pants print dialog is still to look at). Do not force greyed or
hidden controls.

## Work folder and scripts

Everything is in `~/work/personal-patterns` (keep it: it holds both installs).

| Place | Holds |
|---|---|
| `wine/` | private WINEPREFIX, no Z: drive, PostScript printer "PSFile" on FILE:, our files in `drive_c/PP/` |
| `win31/` | a Windows 3.1 C: drive (`C/`), `jkt.conf`, `chl.conf` |
| `scripts/` | copies of `tools/` here |
| `shots/` | screenshots |
| `unpack/` | decompiled help (with its bitmaps of how to measure), extracted resources |

```sh
cd ~/work/personal-patterns/scripts
sh display.sh start              # hidden Xvfb :2530 + openbox
sh del.sh                        # Deluxe demo, start messages clicked away
python3 pp.py shot NAME          # also: click X Y, dclick, type TEXT, key K..., wins
python3 pp.py run "Program Files (x86)/Water Fountain Software Inc/Personal Patterns 4 Demo" "Personal Patterns 4 Demo.exe"
sh w31.sh start jkt              # or chl; wait about 25 s. Only one emulator at a time
sh w31.sh stop
sh display.sh stop
```

To stop Wine: exit the program, or `bash -c '. ./env.sh; wineserver -k'` (only kills this
prefix's server). Stop it before starting DOSBox-X. `pp.py run` starts Wine under
`unshare --net` (offline). Keep `CUPS_SERVER=/nonexistent` so nothing reaches a real
printer. Keep `winebrowser.exe=d` in `WINEDLLOVERRIDES` (and in the prefix's DllOverrides):
without it a web link in a program opens the real browser.

## Driving the Deluxe (screen coordinates, 1024x768)

Menus open with a click, not with Alt+letter. A click while a menu or message is open may
only close it, so look after each step.

- Start: two messages, OK at 514,458 then 513,413 (`del.sh` does this).
- Menu bar y=222: File 297, Measurements 355, Print 420, Options 464, Help 507.
- Picture buttons y=278: Blouses 350, Shirts 430, Slopers 510, Pants 590, Design/Draw 675.
  Each pattern window first says "Click the Draw button..." (OK 514,407).
- Left buttons x=391: Begin new 367, Load saved 400, Standard size 432, Save 465, Save as 497.
- Right buttons x=611: front 367, back 400, sleeve 432, pant/skirt 465, Interactive 497.
- Closing the main window (730,200) shows "Ordering info" (OK 514,452), then it exits.
- Drawing: "Drawing instructions" OK 464,440. Tool column x=306: Select 180, Draw 202,
  Line 224, Delete 247, Pan 269, Add Node 293, Separate 316, Rotate 337, Measure 365,
  Undo 404, File menu 497, Print 521, Options 545, Close 571, Help 594; - 291,467,
  + 321,467. Canvas about 354..748 x 183..608. To draw, `xdotool mousedown`, move in
  steps, `mouseup` (DISPLAY=:2530).
- Save and open boxes: the name field has the focus, type `C:\PP\name.ext`, button at 655,421.
- Print: pick a printable style, Print, then Print in "Pattern Printing", then Wine asks
  "Output File Name:" (type `C:\PP\x.ps`, OK 724,367). Look at it with
  `gs -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -r40 -o page-%d.png x.ps`.

## Driving Windows 3.1 (jackets, children)

DOSBox-X 2026.01.02, `machine=svga_s3`, 32 MB, 800x600, settings in `tools/win31-jkt.conf`
(the children's conf differs only in the last two lines: `cd
\PROGRAMF\WATERFOU\PERSONAL`, `win childwin.exe`). Window at screen 0,0, guest picture
from 1,21, so guest = screen minus (1,21).

- `python3 pp.py wclick X Y` clicks a screen point (captures the mouse on first use, pushes
  the guest pointer to the corner and moves from there; `MouseSpeed=0` is set in WIN.INI).
- Keys go through: Alt+letter opens menus, Return presses default buttons. `pp.py click`
  is for Wine only.
- **Never Alt+Space or Alt+F4**: the hidden window manager takes them and DOSBox-X closes.
- "Borland" picture buttons (green tick OK) are often not the default: use `wclick`.
- Jackets start: Return on the thank-you box, type `standard.wfs`, Return; in "Select a
  record" press Down, Up, Return (Return alone says "Record not found"). Then OK on
  "loaded successfully". The first Jackets view shows "Wow, it's so easy" first. Close the
  Jacket Design box with `wclick 292 530`.
- Children start: `wclick 425 469`, wait, `wclick 420 400`. Main buttons: Load 280,361,
  Standard size 280,392, Save 280,423, Save as 498,331, Top 498,361, Bottom 498,392,
  Sleeve 498,423.

## Helpers and traps found in Explore 1

- `sh restart.sh`: closes the Deluxe (says Yes to "Quit anyway?") and starts it again.
  `python3 mk.py front=v1,v2,... back=... sleeve=... pants=...` types a whole record into
  the boxes (order in `explored.md`, B; `-` skips a field). `bash shoot.sh NAME` restarts,
  loads `testdata/NAME.mes` and makes `testdata/screen/NAME.png`. All are in the work
  folder's `scripts/` (copies in `tools/`).
- Escape closes a measurement box. Alt + the underlined letter presses a main-window button.
- The program uses the **current folder**, which each file box moves: after loading or saving
  in `C:\PP`, Help is not found, Preferences reads and writes `C:\PP\pp4.cfg` (delete it,
  one file, before testing settings), and the plain demo's Blouses fails on `names.txt`.
  Restart to get back to the program folder.
- "Load saved measurements" turns a tick on for non-zero armhole levels and it stays on;
  restart for a clean state.
- The session scratchpad under `/tmp` is shared between agents: keep montages in the work
  folder (`e1/`).

## Helpers and traps found in Explore 2 (copies in `tools/`, originals in the work folder's `e2/`)

- `sweep.py OUT label=x,y ...` clicks through choices and makes a contact sheet of previews.
- `pr.py NAME X Y` presses Print at X Y, answers Wine's "Print to File" box (which can hide
  behind the pattern window) with `C:\PS\NAME.ps`, and renders the pages. `pf.sh`:
  `pantbox` opens the pants print box, `field X Y VALUE` retypes a number.
- `load.sh FILE` restarts and loads `C:\TD\FILE`. `restart.sh` fails while a pattern window is
  open: close it first (Pants 640,560; Slopers 663,556; Blouses 544,563; Shirts 708,547).
- `. ./ptn.sh` (source it in `e2/`): `tool NAME`, `dr drag x1 y1 x2 y2`, `dr crop NAME`,
  `fresh` (restart, empty Drawing window), `save NAME` (Close, Yes, `C:\PT\NAME.ptn`).
- An unchanged pattern piece closes without asking to save: Add Node on a straight line and
  Delete it again. The click must be on the line; a miss means `save` writes nothing.
- The first drag straight after a popup or tool change can be swallowed: pause first.
- Drawing Help fails ("Cannot find 'drawing.hlp'") once a file box has left the program folder.
- `gs -dSAFER` could not read files under the workshop ("Permission denied"): render from
  copies in the work folder.
- ImageMagick drew `ptnread.py`'s SVG blank here; use its `--png` (Pillow).

## Traps found in Explore 3 (jackets, children)

- Children: Alt+O presses "Load Measurements"; open the Options menu with the mouse.
- Children: a new record always asks "already exists ... overwrite?", even for a new name.
- Children: Print Bias Binding > Yes freezes the program; restart DOSBox-X.
- Children bottom box: Tab goes Inside Leg > Waist > Waist To Knee. Jackets Skirt/Pants box:
  Tab after Crotch Depth skips Outseam (click it).
- The PostScript printer on FILE: is already installed in this Windows copy; type a name like
  `c:\td\name.ps` (folder made). Render with `gs -dSAFER` on a copy outside the workshop.
- Jackets: for a record without hidden values, type it into a freshly started program.

## How it was installed (only if the work folder is lost)

1. Wine pair: `sh display.sh start`, then `bash setup.sh`, then for each of `dl/pp4`
   and `dl/del`: `python3 pp.py run dl/del PP4DelDemo.exe`, **Yes**, wait 1 to 2 minutes for
   the 16-bit InstallShield wizard, **Next** four times (607,543). PP4 ends by opening a
   folder window (close it) then **Finish**; Deluxe asks to restart: choose "No", Finish.
   They land in `C:\Program Files (x86)\PersonalPatterns\Personal Patterns 4 Deluxe Demo`
   and `C:\Program Files (x86)\Water Fountain Software Inc\Personal Patterns 4 Demo`.
2. Windows 3.1: make a C: drive as in `programs/easycad/new/notes/how-to.md` (we copied a
   fresh one from the Quilt-Pro job's work folder, `hd_fresh_C`; its registered user is
   "Quilter"). Put the installers in `C:\DL\JKT` and `C:\DL\CHL` and run them with
   `win jktdemo.exe` / `win chlddemo.exe`, accepting the defaults (`C:\JACKETW`,
   `C:\PROGRAMF\WATERFOU\PERSONAL`).
3. The children's program also needs `CTL3DV2.DLL` in `WINDOWS\SYSTEM` (copied from another
   job's Windows 3.1; `BWCC.DLL` came with the jackets install).

## Help and other text

- The help files (PP4.hlp, DRAWING.HLP, JKTWIN.HLP, CHILDWIN.HLP) turn into text with helpdeco and
  `tools/rtf2txt.py`. The menus, dialogs and strings of each exe come out with `tools/res.py` (32-bit)
  and `tools/neres.py` (16-bit). Neither text is kept here.
- Installed data beside the programs: `*.std` standard sizes (text), `NAMES.TXT` (PP4 demo),
  `pp4.cfg`, `STANDARD.WFS`, `Pics/*.WMF`.
- `info.json`'s manuals.plus link was too big for the fetch tool (over 10 MB); not read.

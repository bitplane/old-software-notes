# Running the PCQuilt for Windows demo in the workshop

`original/pcqwin.exe` is a 16-bit InstallShield installer of **PCQuilt for Windows Demo** by
Nina Antze (Sebastopol, California). The splash screen says "updated July 1997", About says
"version 1.0", "Copyright 1987-1996". The program is `PCQWDEMO.EXE`, 16-bit Visual Basic 3.

It runs in DOSBox-X (2026.01.02) with Windows 3.1, 800 x 600, 16 colours.

## Does it save? No

This demo writes nothing. All the Save commands are greyed, and Ctrl+S does nothing. After
drawing, editing a palette with "Save Edit" and leaving by File > Exit, no file of the program or
of Windows had changed. After a restart the program is blank. So there are no test
drawings to be had from it. It does **open** files (see below).

Nothing is printed either: File > Print Quilt > Draft Mode and the printer button lead to a
preview and the message "This is a preview of the printed quilt. The demo version of PCQuilt
will not print the quilt". (Draft Mode tried; the printer button not.)

## Demo limits, in its own words

- Splash: "Welcome to your 30 day trial version of PCQuilt. You will be able to use the program
  for the next 30 days after which the program will no longer open ..." and "You will not be
  able to print any designs or templates, save your own work, estimate yardage or copy and paste
  into other programs."
- Selection tool: "The copy tool is not available in the demo version of PCQuilt'" (sic)
- Yardage: "The demo version of PCQuilt for Windows does not show yardage estimations."
- In the EXE, not seen: "You cannot copy the block to the clipboard in the demo version of
  PCQuilt"; "The time limit on this  Demo version of PCQuilt for Windows has expired."
- **The time limit did not bite**: with the date in DOSBox-X set to 15 March 2028, fifteen
  months after the first run, it still started (seen once). How it counts is unknown; no file
  we could find records a first run.

## What it needs that the installer doesn't bring

- **`THREED.VBX`** (Visual Basic 3's 3-D controls). Without it: "File not found: 'THREED.VBX'"
  and no start. We put a copy in `C:\WINDOWS\SYSTEM`, expanded with `7z x` from
  `programs/cadre/original/cadre/x/THREED.VB_` (64,432 bytes, SHA-256
  825fccdc01f2119c9584378eed46825791d5fd416d366b390122e508b85f65c4).
- **`pcqhelp.hlp` is missing too.** The package has only `pcqhelp.GID` (Windows' index of a
  help file). F1 and the Help buttons can't show help: Help > Contents gives "Cannot open Help
  file.", a dialog's Help button "Where is the help file for PCQHELP?" and then "Unable to find
  the specified help file."

## Setting up

The work folder `~/work/pc-quilt` already has it installed (`hd/C`; `hd.clean` is a
spare copy made after the first session). To do it again:

1. Make `hd/C` from a Windows 3.1 folder as in `programs/quilt-pro/new/notes/how-to.md` (we
   copied `WINDOWS`, `AUTOEXEC.BAT` and `CONFIG.SYS` from that job's fresh install and took its
   program group out of `PROGMAN.INI`).
2. Copy the installer to `hd/C/DL/PCQWIN.EXE`, then `tools/start.sh 'C:\DL\PCQWIN.EXE'`.
3. "Yes", then "Next >" four times (readme, folder `C:\ProgramF\PCQuilt\PCQuiltD`, group
   "PCQuilt Demo", start copying). Setup closes without a last message.
4. Add `THREED.VBX` as above.

Wine 11 was tried first: the self-extracting installer's 16-bit stub exited without a window.
The installed program was not tried under Wine.

## Driving it

Scripts in `tools/`; `W` is the work folder (default `~/work/pc-quilt`) and `N` the X
display (default 2520).

    tools/start.sh                      # Xvfb + DOSBox-X + Windows + the program (about 15 s)
    tools/ui.py click 657 500           # splash: Start Program
    tools/ui.py click 630 13            # maximise (do this; the points below assume it)
    tools/ui.py shot NAME               # -> $W/shots/NAME.png, 800 x 600
    tools/ui.py click 19 27 : sleep .5 : click 40 68    # File > Open
    tools/stop.sh all                   # by pid; DOSBox-X first, then Xvfb

`DOSDATE=MM/DD/YYYY tools/start.sh` sets the date inside DOSBox-X. `tools/start.sh pm` starts
only Program Manager. Never press Alt+F4 (the hidden display closes DOSBox-X). Kill-and-restart
is harmless here, as the program writes nothing.

`ui.py` pushes the pointer to the top left before each move; this is reliable. A screenshot
taken straight after a dialog opens may be early: add `: sleep 2`.

### Points, maximised window

- Menus, y = 27: File 19, Edit 60, Blocks 110, Borders 174, Color 233, Quilts 285, Window 346,
  Help 403. Click each menu; arrow keys run into submenus.
- Toolbar, y = 54: pointer 21, grid 47, line 72, drunkard's path 98, paint can 123, mirror 148,
  quilt of block 1 173, of blocks 1+2 198, of block 2 223, border 248, hand 273, pattern fills
  297, selection 322, printer 346, triangle 370, square 396, yardage 421, eyedropper 446,
  Help 485.
- Colour bar y = 80 (arrows 490 and 508), palette list arrow 628,80. Pattern bar y = 105.
  Current colour box 530,105. Block name box 590,105.
- Block #1: grid from 51,145 to 243,337 (3 x 3 cells of 64). Block #2: 82,354 to 191,463.
  Quilt area 274,133 to 611,470; the 5 x 5 quilt inside it 323,182 to 563,422.
- File menu, x = 40: New 50, Open 68, Preferences 233, Exit 257.

The screen has 16 colours, so many of the 64 are dithered, and the print preview and yardage
screens show red (192,0,0) as a maroon. A 256-colour Windows driver was not tried.

Traps when scripting: the Grid Tool asks "Block Exists" (Enter = Yes) when a block is drawn,
and its number box keeps the old number if you double-click it before typing.
`~/work/pc-quilt/scripts/h.py grid N` handles both. A screenshot taken while a tool holds
the pointer may show the pointer elsewhere.

**Function keys: send keycodes, not names.** `xdotool key F4` reaches the guest as Alt+F4 (the
X layout has VT-switch symbols on those keys). Use `ui.py key 67` ... `75` for F1 ... F9, with
keypad `86` (grey +) and `82` (grey -). `xdotool keydown 67; sleep .3; xdotool keyup 67` also
works.

## Where the documentation is (in the work folder)

- `manual/pcqdemo.txt` and `manual/PCQDEMO.pdf` (with its pictures; `pdftoppm` to see them):
  the maker's "Users Guide, Demo Disk", about 15 pages, from the installed `PCQDEMO.DOC`.
- `help/gid-strings.txt`: the topic keywords of the missing help file.
- `help/exe-strings.txt`: strings from the program: messages, menu captions, form names.
- `hd/C/PROGRAMF/PCQUILT/PCQUILTD/README.TXT`.

## Files it came with, and opens

In `C:\ProgramF\PCQuilt\PCQuiltD`: blocks `*.PC3`, `*.PC4` (the number is the grid), quilts
`*.QLT`, borders `*.BDR`, library `34MIX.LBR`, palettes `*.PAL`, fabric patterns `*.FBQ`
(these are BMP files by their header). Untrusted, and the maker's: don't publish them.

A later demo, "PCQuilt Ver.2" (`Setupdem2.exe`, 5 MB), is in the Wayback Machine
(`www.pcquilt.com/download%20files/Setupdem2.exe`, captures 2002 to 2004; the page
`download_demo.htm` also named a ver. 1.2 `setupdem.exe` and a Mac demo, no capture found for
1.2). Not fetched. It is a different version from this one.

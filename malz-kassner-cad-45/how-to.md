# Running Malz++Kassner CAD 4.5 Economy

Version shown: 4.52d, 1997-Nov-24, Copyright 1997 Malz++Kassner. German, 32-bit. Wine in the box, **openbox, no Wine desktop** (with a Wine desktop the toolbars and status bar drop behind the window; with openbox they stay).

## Start, drive, stop
    T=~/oldcad-data/programs/malz-kassner-cad-45/new/notes/tools
    tools/box bash $T/start                      # Xvfb :100, openbox, program in tools/sandbox (no network)
    tools/box bash $T/x "c 380 356" "s boot"     # click, screenshot to $W/shots/boot.png
    tools/box bash $T/stop            # or "stop app" (keeps the display)
Settings: `tools/env.sh` (W work folder, D display, PREFIX). `$W/local.sh` can set `WINUSER=` when the prefix was made under another account name. The work prefix is `$W/wp`, a copy of `$W/prefix-fresh` (installed, never started).

**Needed once in the prefix** (stop first): append to `$W/wp/user.reg`

    [Software\\Wine\\X11 Driver]
    "GrabPointer"="N"

Without it Wine keeps an invisible input window over the screen after a while and menu clicks stop working.

## After start (1024x768; positions on screen)
1. `c 380 356` the "WICHTIGER HINWEIS" box (OK), `w 3`
2. `c 627 449` about box (OK) (on the very first start also a "30 days" box: Escape)
3. `c 733 16` maximise
4. Welcome box "Willkommen zu CAD 4.5!": `c 450 150` then `k Escape`. Unticking "Zeige diesen Dialog beim Programmstart" stops it, if settings get saved.

## Install again
Extract `MALZ_CAD.exe` with 7z, put all files of `_disk01_` to `_disk05_` into `C:\setup`, run `install.exe`: Komplett-Installation, Weiter, Ja, Überspringen (unlock disk), Überspringen (shortcut). **A German locale is needed** (LANG=de_DE.UTF-8; `start` builds it) or setup stops with "Fehler MKUNZIP (28)".

## Driving it
- Menus open with a mouse click; submenu letters shown at the right of a menu are also program hotkeys (L line, G tangent, P polygon, K circle, O arc, R hatching, X text, M dimension, Z zoom).
- Left toolbar (x=22): y=66 Linie, 113 Rechteck, 159 Kreis, 205 Kreisbogen, 251 Text.
- Top bar (y=55): 74 Neu, 92 Öffnen, 110 Speichern; line widths 0 .13 .18 .25 .35 .5 .7 at x=231, 258, 284, 310, 337, 361, 388; line styles/pens x=413..646; colours x=763.. (black 763, green 780, red 798, blue 816).
- Screen to drawing at the start zoom, maximised: drawing origin at (312,726), about 2.12 px per mm. Read exact values from the saved file.
- **Save:** `k ctrl+s`, then `k End` `k shift+Home` `t C:\ours\name.t4g` `k Return`, then the drawing-details box (Titel, Thema, Autor, Kommentar): OK at `c 625 553`. Autor is empty by default.
- **Do not press F4** (documented as grid snap on/off): here it closed the program without asking, or with shift asked "Speichern?".
- F8 then Return opens coordinate entry in the status line (or click the x= field). Only the x field takes typing: Tab does not get to y here, so typed points land at y=0. Use mouse clicks instead.
- Right click: cancels the running command; with none running it opens the icon menu (close it with its X, not Escape).

## More
- Open: `k ctrl+o`, `k End` `k shift+Home`, type the path, Return. Export: `k ctrl+e`, then 1 T4G, 2 EMF, 3 WMF; click on an object's outline, then the file dialog. The export command stays active afterwards: restart or cancel it before typing.
- In dialogs the first mouse click may only give focus; use the Alt letter (`k alt+o` for OK).
- After a right click that opens the icon menu, the program often stops taking clicks: restart. Avoid right clicks when no command is running.
- Help text: `python3 -I tools/winhlp.py $W/wp/drive_c/mkcad4/release4.hlp help.txt` (1489 topics; also already at `$W/res/help.txt`).
- Menu command strings are not in the exe file; they were read from the running program's memory into `$W/res/strings.txt` (menus there are in reverse order; `$W/res/rev.txt` is turned round).

## Added by the second explore stage
- `x` also takes `kd ctrl` / `ku ctrl` (hold a key while clicking: multiple selection, copy).
- Umsch+Q (`k shift+q`) selects all.
- Submenu popups from hotkeys (R, Z) open at the mouse: park it first (`m 700 450`, `k r`), then 1 is at (644,396), 2 (644,413), 3 (644,439).
- WMF export: `k ctrl+e`, `k 3`, `k shift+q`, path, Return, then the header question (Ja at 442,423; Nein at 512,423).

## Added by the finish / write stage
- Text box: OK gave "Kein Eintrag selektiert" with the preselected Arial; choose an entry in the Schrift list (click 583,448, pick a font), then click OK (598,599). Do not use alt+o there.
- Layer list: Konfiguration (149,37) > Ebenen (148,83) > Liste (355,83); Shift+F12 does nothing.
- Submenu hotkeys work from the script: "k p" "k 4" (rectangle), "k k" "k 1" (circle), "k r" "k 2", "k m" "k 1", "k x" "k 1", "k w" "k 1".
- Umsch+Q from xdotool is unreliable as "k shift+q"; "kd shift" "k q" "ku shift" worked.

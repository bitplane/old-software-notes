# Running Malz++Kassner CAD 4.7 Professional (test version)

German, 32-bit, 1999. Wine in the box, openbox, no Wine desktop. Display :570. Work folder `~/work/malz-kassner-cad-47` (`W`), prefix `$W/wp`, program `C:\mkcad4\mkcad4.exe`.

    T=$PWD/programs/malz-kassner-cad-47/new/notes/tools
    # from the workshop's root
    tools/box bash $T/start                  # Xvfb, openbox, program in tools/sandbox (no network); wait ~25 s
    tools/box bash $T/x "c 380 361" "s a"    # click; screenshot to $W/shots/a.png
    tools/box bash $T/stop                   # or "stop app" (keeps the display)

The start script returns at once; `x` sets DISPLAY itself (a plain `import` in the same shell does not have it).

## Install (once)
`tools/box bash $T/install`, then with `x`: Komplett-Installation `c 520 245` `k alt+k`, `k alt+w` (Weiter), `k Return`, wait 40 s, Überspringen (unlock disk) `c 670 518`, Überspringen (shortcut) `c 557 455`, then `stop app`. Without the German locale inside the sandbox (install sets it) setup stops with "Fehler MKUNZIP (28)".

## After start (1024x768)
1. `c 380 361` "WICHTIGER HINWEIS!" (Weiter)
2. `c 380 400` "ACHTUNG!" expiry notice (Weiter)
3. `c 531 411` "Bestellen & Freischalten" (Abbruch: nothing is ever entered there)
4. `c 516 404` welcome box (Weiter)
5. `c 734 15` maximise

## Driving it
- Menus by click, y=37: Datei 18, Bearbeiten 72, Konfiguration 149, Gestalten 223, Zeichnen 285, Geometrie 351, Trimmen 414, Beschriften 478, Bibliothek 547, Extra 600, Hilfe 637.
- Hotkeys (l k o p z r t f m x ...) pop the submenu up at the mouse.
- Open: `k ctrl+o`, `c 420 507` (Dateiname), `k End` `k shift+Home`, `t C:\ours\x.t4g`, `k Return`. Same box for Import/Export.
- Select all: `kd shift` `k q` `ku shift`. Check that the status line left "Objekte wählen" before typing a path: otherwise the letters run as hotkeys.
- Screen to drawing at the start zoom, maximised, empty drawing: x = 291 + 2.2 mm, y = 745 - 2.2 mm.
- F8 by name may not arrive: send it by keycode, `k 74`. Coordinates: `c 60 757` (x=), type, `c 175 757` (y=), type, `k Return`.
- EMF export: after the file name, Weiter `c 474 424`. DXF import: Datei `c 18 37`, Import `c 36 150`, `k a`.
- Help text: `python3 -I tools/winhlp.py $W/wp/drive_c/mkcad4/mkcad4.hlp $W/res/mkcad4.txt` (one topic per command and dialog; also mkdxf1.hlp, mkhpgl1.hlp, mkdraw1.hlp and the other plug-ins).

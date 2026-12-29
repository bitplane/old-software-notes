# VariCAD Demo 7.0-1.6 (1999): how to start, drive and stop it here

Scripts are in `notes/tools/`. All of them run inside the box, with a timeout inside it:

    cd <the workshop folder>
    T=programs/varicad-1999-demo/new/notes/tools
    tools/box timeout 90 bash $T/display.sh      # Xvfb + openbox on :179 (D=N for another display)
    tools/box timeout 90 bash $T/start.sh 20     # start, wait 20 s, screenshot $J/a.png
    tools/box timeout 90 bash $T/x.sh "c 459 400" "s b"    # OK on the demo notice
    tools/box timeout 90 bash $T/x.sh "y ksr" "s b"        # type a command and Enter
    tools/box timeout 90 bash $T/stop.sh         # stops only what these scripts started

`env.sh` holds J (work folder, default `$HOME/tmp/oc-learn-varicad-1999-demo`), D and SHOP.

## Install (done once; the work folder already has it)
`original/` -> `init-prefix.sh`; the 16-bit InstallShield stub `varicad.exe` exits silently in Wine, so unpack it with
`python3 -I unzipall.py varicad.exe $WINEPREFIX/drive_c/i/s`, then `run.sh setup .../drive_c/i/s/setup.exe`
(Next, Next, Next, Next, README: No, OK).

## Where things are (inside the Wine prefix)
- Program: `C:\Program Files (x86)\VariCAD\bin\varicad.exe`, `lib\` (commands.cz, help\man.cz = full Czech manual).
- User folder `C:\VariCAD` (the working folder): `cfg\` (menu.cz, menu3.cz, imenu.cz, ctrlk.cz, fkeys.cz, system.con), `draw\`.
- Encodings: `cfg\*.cz` are Windows-1250; `lib\help\man.cz` is Kamenický (KEYBCS2).

## Screen (1024x768) - after start.sh has resized the window and moved it to 0,0
Without the resize only one prompt line showed (number fields and snap help invisible); with it there are three
(y 680..737). The window hung off the screen when first placed. The pictures in `testdata/pics` and `try/` are older
(y is 20 lower, x 4 more). Menu bar y=18: Soubor 37, Menu 100, Pohled 163, Snap 226, Výběr 288, Knihovny 361,
Nastavení 456, Undo 532, Redo 586, Internet 657, Help 730, 3D 981. Drawing area about 2..884 x 36..677.
On a new A3 drawing at start zoom (measured, step mode off): screen x = 2 + 2.053*X, screen y = 671 - 2.053*Y.
`tools/drive-lib.sh` has shell functions for this (click or pick at mm, commands, prompt-line snapshots, dialogs
opened with the mouse at 450,350: they are centred on the mouse).

## Driving traps (second explore pass)
- Set the aperture to 14 (`ape`, function APE) before picking items; at 8 px picks often missed.
- A click in empty space at an item prompt starts a selection window; after "položka nenalezena" the next click is eaten.
- Typed coordinates (`k`) stay in number mode, where the mouse is ignored; xdotool F3 does not end it, only Esc (which
  drops an unconfirmed polyline). So draw with clicks and use typed values for radii, distances and counts.
- Step mode (`ste`) reads the pointer about 8 px off under Wine; leave it off when driving by clicks.
- Never send ctrl+a (it is "union solids" and blanked the 2D view until restart).

## Driving
- Type a command (2 to 8 letters, `lib\commands.cz`) and Enter. At the empty prompt Enter or a right click repeats the last
  command (shown in [brackets]). Anything typed without Enter stays in the line and spoils the next command.
- Left button = point / pick; right button = confirm; middle button = one step back; Esc leaves the command and
  **throws away what was not confirmed**.
- Older note on step mode: `y ste` (step dialog, default 1 x 1; OK is at mouse+47,71 because dialogs open centred on the mouse),
  or during a point prompt press `k` and type `x,y` (comma; a space loses y) + Enter. F3 should end number entry, but
  xdotool's F3 had no effect: use clicks, or Esc.
- New drawing: `y vyv`, type a name that does not exist, Enter, Enter (accepts the attributes dialog: mm, A3, 1:1).
- The Open dialog's name field takes no path ("Název souboru nesmí obsahovat oddělovač adresáře"): click the `draw\`
  button once, then type bare names. `openall.sh` does a batch of them.
- The demo never writes a drawing. The one way to a .dwb is the converter: Soubor > Export/Import (`hks`), "z dxf",
  right-click any file in the right-hand list, "Konvertuj": it converts **every** file listed; if targets exist it asks
  "Přepsat / Přepsat vše / Přeskočit / Zrušit konverzi / Ven".
- If a click does nothing: Wine registry `HKCU\Software\Wine\X11 Driver`, GrabPointer=N (not needed so far).

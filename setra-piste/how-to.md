# Running and driving Sétra Piste 5 demo

Everything runs in the box. Work folder `~/work/setra-piste` (inside also `~/work/setra-piste`).
Scripts: `notes/tools/` (W = work folder and D = display are set in `env.sh`; display 113).

    B=~/oldcad-data/tools/box; T=~/oldcad-data/programs/setra-piste/new/notes/tools
    $B bash $T/setup.sh        # Xvfb, openbox, Wine prefix if missing
    $B bash $T/assemble.sh     # only once, installer in $W/unpack (already done in this work folder)
    $B bash $T/start.sh        # starts Piste; then maximise:
    $B bash -c "DISPLAY=:113 xdotool search --name '^Piste' windowsize 1016 740 windowmove 0 0"
    $B bash $T/x.sh shot NAME | key K | click X Y | type TEXT | cmd 'POI P1 0 0' ... | wins
    $B bash $T/stop.sh

- Wine 11; the InstallShield setup crashes, so it is unpacked with 7z + unshield into C:\Piste.
- First run of a new prefix asks for the angle settings (Gisement, Grade) before Ok.
- Our files are in C:\essais (`$W/wine/drive_c/essais`).
- Manual: `C:\Piste\Piste5.pdf` (text in `$W/manual.txt`). Help `Piste.chm`; all of it as one text in
  `$W/scratch/help.txt` (made by `scratch/h2t.py`), contents in `scratch/toc.txt`. Use that: it is complete.

## Driving traps (1024x768, maximised)
- Menus are built at run time (wxWidgets): no menu resource, screenshot them.
- Click the command line (440,694) before typing; the first command typed after opening a module can be lost.
- Close a file: Fichier (22,11) > Fermer (45,68). In the main window Ctrl-O lists, top to bottom:
  Plane (.dap), Longitudinale (.dpl), Transversale (.pis), Fond de Plan TPL (.seg), Profils Type (.typ);
  Ctrl-N lists Plane, Longitudinale, TPL, Profils Type.
- Opening a .pis shows "Informations sur le fichier Piste": click Ok (705,509); Return pressed Analyse once.
- xdotool typing negative numbers needs `type -- "-4"`.
- In edit boxes of the profil type dialogs: click, End, shift+Home, BackSpace, type.
- `stop.sh`/`wineserver -k` do not reach an instance started in an earlier call (each start has its own sandbox):
  end them with the work folder's `kill.sh` (kills the sandbox process trees of display 113) before starting again.
- Piste opens in one of two places; in the second (Position 1,20) every coordinate is 4 px left and 23 px up.

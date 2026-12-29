# Running the myHouse 9.0 demo (notes for the workshop)

Everything runs in `tools/box`, display :114, work folder `~/work/myhouse` (inside the box `~/work/myhouse`). Scripts in `notes/tools/`: copy them to `$W/scripts/`. They need `SHOP=<workshop folder>` set inside the box for prefix.sh, x.sh and run.sh (for example on the first line of your step script: `export SHOP=...`).

Install (once; already done in the work folder): see `../try.md`.

Start: `tools/box timeout 100 bash $W/scripts/run.sh "wp/drive_c/Program Files (x86)/DesignSoft/myHouse v9 Demo" myhouse.exe`, wait 35 s; click Continue (572,467), wait 14 s; "Nouveau projet" (320,248), wait 12 s. E: is `$W/drawings`.

Drive: `d.sh NAME c:X,Y k:KEY t:TEXT s:SEC` (screenshot shots/NAME.png). `lib.sh`, sourced by a step script, gives `conc Y` (item of Conception), `csub PY X Y` (submenu item), `c3` and `cot` (third level), `esc`, `sheet NAME shots...`. Menu item coordinates are in the calls in `explored.md`'s screenshots; the parents' y in Conception: Mur 117, Colonne 141, Fenêtre 163, Porte 186, Dalle 210, Percée 232, Symbole 264, Photos 286, Escalier 317, Garde-corps 341, Toit 371, Primitives 403, Texte 426, Terrain rempli 456, Bitmap 488, Cotation 518 (all at x 154; items x 133-154, submenus x about 345, third level about 480-520).

Stop: `tools/box timeout 60 bash $W/scripts/stop.sh`. It kills the `tools/sandbox` scripts of this job by process id; `wineserver -k` from outside the sandbox does nothing (own /tmp). Stop before every restart, or a second copy runs on top of the first (then run `x.sh` again through run.sh).

The computer is slow when busy: wait 3 s after a click, 10 s or more after dialogs; scripts longer than 3 minutes go to the background. A menu left open swallows the next click: press Escape four times.

`mkdxf.py DIR` writes the DXF files of `../testdata` (the last version writes test1-5; test1 = line, circle, arc, text).

Second session: 3D works with the registry string UseEGL=N (HKCU\Software\Wine\X11 Driver) and Xvfb +extension GLX. Helpers closeall, g, mm, sh4 added to lib.sh; its imp() fixed (an Escape before the placing click cancelled imports). Put `timeout` around steps and keep them under 170 s.

# Running CAD 3D for the workshop

Emulator: Caprice32 from the CPC kit (see the batch notes on CPC disks), CPC 6128. Work folder `$HOME/tmp/oldcad-box/oc-JOB`, display of your own.
1. Copy the kit into the work folder. Copy `original/CAD3D.ZIP`'s `CAD3D.DSK` to `prog.dsk` (a working copy: the program saves onto it).
2. `tools/sandbox` is used by the kit's `cpc-start.sh`. `tools/common.sh` here has `boot`, drawing, treatment and save helpers: set W and D at its top.
3. `boot` = `run"dim`, a key, `2` (CARGAR PROGRAMA), about 45 s. Then `k c` (CREACION) or `h l` (CARGA).
4. Stop with `cpc_quit` (F10).

Traps when driving: hold keys 0.12 s; the projection and rectify loops need 0.5 s (`h`); typed numbers sometimes lose or double a digit, so check the screen; COPY = Alt_L; f0-f9 = KP_0-KP_9.
The program's BASIC: run it, Shift+F3, then `tools/detok.py`. The manual: CPCWiki "CAD 3D" page, Cad_3D_Manual.pdf.

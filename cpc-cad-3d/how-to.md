# Running CAD 3D for the workshop

Emulator: Caprice32 from the CPC kit (see the batch notes on CPC disks), CPC 6128. Work folder `~/work/JOB`, display of your own.
1. Copy the kit into the work folder. Copy `original/CAD3D.ZIP`'s `CAD3D.DSK` to `prog.dsk` (a working copy: the program saves onto it).
2. `tools/sandbox` is used by the kit's `cpc-start.sh`. `tools/common.sh` here has `boot`, drawing, treatment and save helpers: set W and D at its top.
3. `boot` = `run"dim`, a key, `2` (CARGAR PROGRAMA), about 45 s. Then `k c` (CREACION) or `h l` (CARGA).
4. Stop with `cpc_quit` (F10).

Traps when driving: hold keys 0.12 s; the projection and rectify loops need 0.5 s (`h`); typed numbers sometimes lose or double a digit, so check the screen; COPY = Alt_L; f0-f9 = KP_0-KP_9.
The program's BASIC: run it, Shift+F3, then `tools/detok.py`. The manual: CPCWiki "CAD 3D" page, Cad_3D_Manual.pdf.

## Faster and exact: MAME, driven by Lua (31 Dec, testdata/fine)
`tools/fine/`: `mame cpc6128 -video none -nothrottle` (roms/cpc6128/cpc6128.rom and cpcados.rom = the kit's amsdos.rom) runs about 25 times real speed and loses no keys.
`drive.lua` runs `mame/cmd.lua` as a coroutine; `lib.lua` has boot, draw, treat, rectify, save, load; the cursor is read at &B697/&B699 (minus 3, 5), so `goto_(x,y)` is exact.
MAME can't write .dsk: give it `floptool flopconvert auto mfm in.dsk out.mfm`; it writes changes on `M:exit()` (not on kill), and `mfm.py` turns the result back into a .dsk.
`spec.py lua` writes one script per drawing, `mk.sh NAME...` makes them (15 s each), `op.sh NAME...` reopens them, `cmp.py` compares files with the typed numbers.

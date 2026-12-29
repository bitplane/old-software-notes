# Running and driving Anim8or 0.9

Original: `programs/anim8or/original/anim8or.exe` is a zip (Anim8or.exe + anim8or_manual_v09.pdf). No installer.
Work folder: `~/work/anim8or` (inside the box `$HOME/work/anim8or`). Display 258 (`A8_DISPLAY`). Scripts: `tools/` here; copy them into `$W/t/`, unzip the program into `$W/prog/`.

    tools/box timeout 170 bash $W/t/prep.sh      # once: build helpers, Xvfb, sandbox, Wine prefix (UseEGL=N), C:\Anim8or
    tools/box timeout 100 bash $W/t/step.sh      # every script: . $HOME/work/anim8or/t/lib2.sh; cont; ...; freeze

- Runs as `wine explorer /desktop=cad,1024x768 Anim8or.exe` with `LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe`. Without UseEGL=N the 3D views stay black.
- The window starts 768x576; `wq max` maximises it (all coordinates in the notes assume that).
- `lib.sh`: `a8` start, `restart`, `x` (clicks, drags, keys, screenshot `s NAME`), `wm ID` send a menu command, `wq` list windows/controls,
  `dl` print the open dialog's controls, `dl ID=text` set a field, `dl ID` press a button, `saveas NAME`, `nodlg` close leftovers, `cont`/`freeze`.
  `lib2.sh`: `newcube`, `fld X Y VALUE` (type into a field: needed for colour boxes, setting the text is not enough), `openf FILE`, `export_ NAME.ext N`.
- `wins.c` + `hook.c` (built with i686-w64-mingw32-gcc, `apt-get install gcc-mingw-w64-i686`): the menus are built at run time and Wine keeps them inside the process, so a hook DLL reads them.
- `wq max` on an already running window once crashed Wine (X error 0x480, black screen): use `restart`, which maximises a fresh window.
- Stop: `wineserver -k` through `run`, then kill the sandbox and Xvfb by the ids in `$W/sandbox.pid`, `$W/xvfb.pid`.
- Traps: a double-click on an object opens its editor only when the Select tool is on; dialogs from an earlier project window can stay open and swallow later clicks (check with `dl`);
  Save As onto an existing name asks first. Dialog edges leave black rectangles over the toolbars under Xvfb until something repaints (cosmetic).

## Screen map (maximised)
View centre about (542,410), 4.75 px per unit in the Front view (with the material bar open, centre (581,410)).
Top bar y=58: undo 12, redo 36, cut 63, wire 90, flat 113, smooth 137, materials 166, arc rotate 193, grid snap 220, list 249.
Object editor left bar: modes (15,92) select, (45,92) view, (15,122) pivot, (45,122) point edit; X Y Z y=159; coordinate system y=184;
(15,219) arrow, (45,219) drag select, (15,250) move, (45,250) rotate, (15,281) stretch, (45,281) scale, (15,312) line, (45,312) curve, (15,343) UV;
(15,383) sphere, (45,383) cube, (15,414) cylinder, (45,414) solid, (15,445) N-gon, (45,445) text, (15,476) modifier.
Point edit: point/edge/face (10,30,50 ; 208), Front/Back y=233, arrow (15,268), move (15,298), extrude tool (15,402). Screenshot.

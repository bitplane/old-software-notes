# Running Dress Shop 2.0 (DOSBox-X in the box)

Work folder `~/work/dress-shop-2` (installed in `C/DRESS2`, untouched install in `C.fresh`). Display 530 (`D=` to change). Scripts: `notes/tools/` (copies of `scripts/` in the work folder), `dosbox.conf` beside them.

    tools/box timeout 90 bash ~/work/dress-shop-2/scripts/start.sh
    tools/box timeout 60 bash .../scripts/k.sh SHOT key:Return t:TEXT s:3 snap:NAME code:73
    tools/box timeout 90 bash .../scripts/type.sh SHOT 18 18 - 36      # value+Enter each, "-" = Enter only
    tools/box timeout 119 bash .../scripts/auto.sh NAME 25              # accept all defaults, y on each drawn piece
    tools/box timeout 60 bash .../scripts/stop.sh all

All scripts pause DOSBox-X at the end (tools/pause).

Install: see `../try.md`. Route: start -> title (any key) -> top menu "Measure & Draft / Print / Configure / Quit" -> Enter -> System Menu -> Enter (Main Menu) -> a Measurements or b Select Garment -> name (TEST) -> ...
- Run from DOS with `cd \dress2`, `ds2`. `SETUP.EXE` alone says "This Program Must Be Run From DS2"; `setup CC` works.
- Printer port: `parallel1=file file:PATH timeout:3000` catches LPT1. Each reopening overwrites the file, so copy it after each print.
- After "Garment Complete" press space: back at the top menu. One Esc too many there quits to DOS.
- A piece takes 10-30 s to draft at cycles=fixed 30000; an Epson page about 40 s.
- auto.sh does not answer "Press spacebar" warnings: send key:space with k.sh and run it again.
- Reading the program's own texts (kept out of new/): `rd.py` reads the DBFs (LSHELP.DBF = all help); `pat.py C/DRESS2/PATTERNS` lists screen texts; `map.py C/DRESS2/STATREAD` lists measurement labels and fields. Work-folder copies: `help.txt`, `screens.txt`, `meas-map.txt`, `strings-meas.txt`.
- Round 2 ran on display 537 (`env D=537`). Function keys by keycode: F1 code:67, F8 code:74, F10 code:76.
- auto.sh: the screenshot check for the end can miss; if it runs on after "Garment Complete" it presses Enter on the menus. Use a step count close to what is needed (about 25 for a dress or coat).
- Renderers for captured prints: `pclraster.py IN.pcl OUTPREFIX`, `escp.py IN.prn OUT.pbm`.
- The work copy's LSSYSTEM.DBF was put back to its state from before round 2.

## Drafting many garments by script (2 January 2027)
`tools/draft.py jobs.json NAME...` (run in the box, SHOP=workshop folder): restarts DOSBox-X when a recipe needs other measurements, chooses TEST and the style, presses the menu digits, answers the prompts and saves every piece; screens and files go to `out/NAME/`. It reads the text screens with `ocr.py` (build the glyph table once: start with a conf that runs `type chars.txt`, printable ASCII on two lines, then `ocr.py build shot.png`). Recipes: `tools/fine-jobs.json`. Paths in the scripts are for a work folder `~/work/dress-shop-2` on display 562, with `scripts/start.sh` (copy of tools/fine-start.sh).
- Each garment takes 20-70 s.
- A dress can end at the System Menu instead of "Garment Complete".
- USER.DBF edits only stick while the SAMPLE people are in the file (see format.md).

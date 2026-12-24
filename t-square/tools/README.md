# Tools

Scripts that ran T-Square 2.3 SS on a hidden display and read its files. `EMU_HOST` stands for the name of the machine that the program ran on, with the user if needed. The scripts work in `~/tmp/t-square-learn` on both machines. That folder must have `c/` (the C: drive with T-Square installed), `disk/` (the four unpacked discs) and `hidden-display.sh`, which checks that the hidden display is up. They also need `vga.psf`, the ordinary 8x16 VGA letters, to read text off the screen. That isn't here.

| Script | What it does |
|---|---|
| `up`, `boot.sh`, `ts.conf` | start DOSBox-X on hidden display :321 at 640x480 |
| `start.sh` | starts the PC and T-Square, and gets past the notice |
| `r` | runs a command on the other machine |
| `p`, `pp` | give Python lines to the running program. `s` is the program. `pp` also joins the pictures taken into one. Both freeze the PC afterwards |
| `studio.py`, `tsq.py` | mouse, keys, reading the screen, and T-Square's menus and option boxes. The classes in `tsq.py` were added one after another, each mending the last |
| `job.sh` | runs files from `drawing-scripts/` one after another |
| `sheet.py`, `get`, `fetch.sh` | join pictures, and fetch pictures and drawings |
| `tsqdump.py` | lists the records of `.DRW` and `.SEG` files. Run it with `python3 -I` |
| `drawing-scripts/` | what made the drawings in `../drawings`, and `prac.txt`, the practice piece. `t5` opens every drawing again, `menus` takes the picture of the menus |

`SPEED=1` gives the mouse and keys the pace of a hand. 8 to 10 was used for the test drawings.

`film/` made the film. `drive.py` does the drawing, one function for each line of `film-script.txt`. `scenes.txt` ties the words to moments in the recordings, `plan.py` works out the speeds from it, `stills.py` and `cut.py` make the film, and `check.py`, `flash.py` and `sync.py` check it. The paths in them are from the folder that they ran in.

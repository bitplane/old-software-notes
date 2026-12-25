# Tools

Scripts that ran CC-SURVeyor 4 on a hidden display and checked its sums. `EMU_HOST` stands for the name of the machine that the program ran on, with the user if needed, and `USER` for the home folder. The scripts work in `~/tmp/cc-surveyor-learn` on both machines. That folder must have `c/CC/` (the unpacked program), `c/S/` (the surveys) and `hidden-display.sh`, which checks that the hidden display is up.

| Script | What it does |
|---|---|
| `up`, `boot.sh`, `cc.conf` | start DOSBox-X on hidden display :381. The printer port goes to `lpt.txt` and the serial port to `com.txt` |
| `r` | runs a command on the other machine |
| `p`, `pp` | give Python lines to the running program. `s` is the program. `pp` also joins the pictures taken into one. Both freeze the PC afterwards |
| `hand.py`, `cc.py` | mouse and keys, reading the text on the screen, menus, answers, the printed text |
| `job.sh`, `plotjob.sh` | start CC-COGO or CC-PLOT afresh and run a file from `draw/` |
| `get`, `fetch.sh`, `sheet.py`, `sheet_remote.py` | fetch and join pictures, and fetch the surveys |
| `sums.py`, `practice_sums.py` | our own surveying sums |
| `check.py` | compares the points in the saved surveys with those sums. `python3 check.py ../drawings` needs the file names in capitals |
| `dxf.py` | lists what is in a DXF file of CC-PLOT |
| `contours.py` | writes `CONTOURS.NET` and `CONTOURS.TIC` by hand |
| `film/` | the film: `take.sh` starts `drive.txt`, which does all the work and times it by the voice, with `recorder.py` filming. `cut.py` puts the film together and `checkfilm.py` measures it |
| `draw/` | what made the surveys in `../drawings`. `practice` is the practice piece, `plots` plots and exports every survey, `reopen` opens each from its file and compares the pictures |

`SPEED=1` gives the keys the pace of a hand. 12 was used for the test surveys.

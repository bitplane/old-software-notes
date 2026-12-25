# Tools

Scripts that ran Varkon 1.15B on a hidden display. `EMU_HOST` stands for the machine it ran on, with the user if needed. They work in `~/tmp/varkon-learn` on both machines. That folder needs `varkon_1.15B/` (the package), `old/` (libc5, ldso and xlib6 from Debian 2.0, unpacked) and `work/` with a project in `work/app/test`. None of these are here.

| Script | What it does |
|---|---|
| `up`, `up8`, `hidden-display.sh`, `ob.xml` | hidden display :561 with a window manager. `up8` has 256 colours, for shading |
| `box`, `varkon.sh`, `uname5.c` | the sandbox, Varkon's variables, and neutral names for `uname` |
| `start`, `stop`, `run` | start Varkon, open a job, end it by its process number |
| `mbsc`, `lib` | compile a program, or a part for the library |
| `mk` | compile, run, take a picture, save, leave |
| `keep` | take a picture of the running job, save it and copy its files |
| `again` | open saved jobs in a fresh start, take pictures, leave without saving |
| `g`, `l`, `pic`, `ssh.sh` | mouse and keys as short words, the same from the other machine, a small picture |
| `vi-tray`, `tray.txt` | the practice tray |
| `varkon.py` | **the reader.** Reads `.RES`, `.RIT`, `.MBO` and `.JOB` to the last byte, complains with `!!` about anything unknown, prints the program again with `--full`, and draws with `--svg OUT --view 1,1,1`. Needs only Python. Run it with `python3 -I` |
| `compare.py` | lays the reader's drawing over the program's screen and counts what agrees |
| `patchtest.py` | checks the surface formulas against the curves in the files |
| `fieldtables.py` | made the tables in `format.md` from `varkon.py` |
| `names.py` | learnt the numbers of the built-in routines from small programs |
| `h2t.py` | manual pages to plain text |

# Tools

Scripts that ran IntroCAD 2.0 on a hidden display and read its files. `EMU_HOST` stands for the machine that the emulator ran on, with the user if needed. The scripts work in `~/tmp/introcad-learn` on both machines. That folder needs `disk/introcad.adf` (a copy of the disk), `sys/` (a Workbench hard drive, only for `job`), `work/` (an empty folder, drive DH1: in the Amiga) and your own Kickstart 3.1 ROM. `amiga.py` also takes the letters from the ROM, to read text off the screen. None of these are here.

| Script | What it does |
|---|---|
| `up`, `boot.sh`, `env.sh` | start fs-uae on hidden display :361. `./up 1` starts from saved memory 1. Create the file `stop` to end it |
| `r`, `push`, `pull` | run a command there, send files, fetch pictures |
| `p`, `mont` | give Python lines to the running program, where `h` is IntroCAD, and join the pictures taken. `p` freezes the emulator afterwards |
| `job` | starts the Amiga from `sys/` and runs shell commands. It made the `.txt` files |
| `amiga.py`, `icad.py` | mouse, keys, reading the screen, and IntroCAD's menus and windows |
| `plain.py`, `reopen.py` | make the plain drawings with their exports, and open them all again |
| `practice.py` | the practice piece, with the time of every step. The number is the pace, 1.2 for a hand |
| `cad.py` | lists the objects of a `.cad` or `.prt` file. Run it with `python3 -I` |
| `prn2png.py`, `jx2png.py` | draw the print files as pictures, for the Epson LQ-1000 and the colour JX-80 |
| `pp20.py` | unpacks the PowerPacker texts of the disk |
| `film/film.py`, `film/rec.py` | the film's steps, one function for each line of `film-script.txt`. `rec.py b1 i4 ..` plays and records them all. They work in `~/tmp/introcad-film` |
| `film/title.py` | starts the program from the Workbench and records its title picture |
| `film/idle.py`, `film/timeline.py`, `film/cut.py` | find the waits, fit the pictures to the words, and put the film together |
| `film/words.py`, `film/hear.py`, `film/flash.py` | check the film: a picture for each sentence, the words as a speech recogniser hears them, and the flashes in a second |
| `film/tdata.py` | makes the drawing `text`, and the exports, prints and pictures of the film's drawings |

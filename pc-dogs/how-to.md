# PC-DOGS 3.1B: running it, and working it from a script

The guide for people is `docs/pc-dogs.md` in the oldcad repo. This is what somebody needs who wants to run it again.

## Version, source and terms

- The screen says "COPYRIGHT (C) PAFEC LTD. 1988. PCDOGS LEVEL NUMBER=3.1B, Revision Number=1.01, Date created = 29 Jan 88". The plotting programs are from 25 May 1988.
- `h129a.zip` and `h129b.zip` from Libris Britannia, ten 360K disks. The sums are in `format.md`.
- The program calls itself "FREE PC DOGS". The manual, shared with the full program, opens with PAFEC's general notice: no copies to others without written permission. It also says that extra copies of the free edition cost £15 for the media.
- No key, no dongle, no time limit. The supervisor's menu opened without asking for a password.

## Setting it up

1. Copy all ten disks into `C:\PCDOGS`.
2. Unpack the squeezed files there with `unsqu *.hqp` and `unsqu pc31b*.dqc tutorial.dqc *.qqq pcmanual.3qb`.
3. Write `CONDOG` with `TER=VGA`, `MOU=2`, `DRA=C:\DRAWINGS`, and make that folder.
4. In the main menu, `Supervisor` and "Create Public Symbols File" make an empty `SSPUBL`. Move the old one away first, since it has the maker's symbols.

DOSBox-X ran with fixed 20000 cycles. That is quick, and a redraw can still be seen.

## Working it from a script

- **The mouse.** The program reads movements, not places. DOSBox-X needs `autolock=true` and `mouse_emulation=locked`. `dogs.py` finds the big cross on the screen after each move, and corrects.
- **The keyboard.** Press `K` once, and everything can be typed. That's much safer than pointing.
- **Parametric files.** Best of all. `batch.py` makes a drawing from each `NAME.PAR`, about 15 seconds each. New files must be there before DOSBox-X starts, since it reads the folder once.
- **The program's own editor** (`SY30`) writes parametric files that run at once. After 17 typed lines, and then after every 21, it wants a Return for a new page and swallows whatever comes instead. A new file is saved with `FILTXNAME.PAR`.
- **Wait for the question** before typing a name in the main menu. The first letters get lost otherwise, and it asks again.
- **After `Retrieve` the drawing doesn't show** until `VS1`, `1,0` and `FA1`.
- **Stopping.** `FA40` saves. If the emulator is killed, the drawing is marked as open and has nothing in it.
- **The plot file has the date and the initials.** For our test files, the emulator's date was set with `date 01/01/1988` (with slashes, or nothing happens), and the initials are XX. The time of day in them is the real one. Drawings have neither.
- **The plotter output** comes out of the serial port. With `serial1=file file:PATH` in DOSBox-X, `HPGL.EXE` asks for the plotter's type six times, gets no answer, and plots anyway. It runs at the speed of the line: `MANGLE`, 31 KB, takes between 25 and 75 seconds, and a file that is cut short looks fine until its last line.

In `tools/`, `EMU_HOST` stands for the machine that the emulator ran on.

| Tool | What it does |
|---|---|
| `pcdogs.py` | reads a drawing or a `.CPS`, lists it, makes a picture |
| `compare.py` | compares that picture with the program's screen, dot by dot |
| `plt.py`, `hpgl.py` | print a plot file, draw plotter output over a picture |
| `di.py` | shows the numbers in which two drawings differ |
| `pc`, `dogs.py` | start and stop DOSBox-X on a hidden display, work the program |
| `batch.py`, `run`, `putpar` | drawings from parametric files |
| `master.py`, `final.sh`, `conf` | compress, compact, plot, reopen; settings |
| `plate.sh`, `plate2.sh` | the practice piece, first and second try |
| `par/` | the parametric files of all test drawings |

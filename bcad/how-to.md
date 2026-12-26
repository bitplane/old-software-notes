# bCAD 1.00: running it, and working it from a script

The guide for people is `docs/bcad.md` in the oldcad repo. This is what somebody needs who wants to run it again.

## Version, source and terms

- The About box says bCAD 1.00, © 1991, 92, ProPro Group, Novosibirsk. `BCAD.EXE` is from 17 March 1993, 549,483 bytes. The texts beside it are from January 1993.
- `bcad100.zip` from the CD-ROM "ASME Mechanical Engineering Toolkit 1997 December". The sums are in `format.md`.
- Shareware: a trial of up to 30 days, then register for $69 or stop using it. It may be passed on as a whole. The registered copy came with a manual, fonts and a library of macros.
- **First started on 25 December 2026, so it should not be run after 23 January 2027.** Nine starts so far, on 25 and 26 December. None showed a message, a count of days or a request for a key. No clock was found.
- The program has the texts "This is unregistered copy!", "bCAD demo version" and "Can't write more then 300 objects in demo mode". None of them appeared. A drawing with 450 objects was saved whole.

## Setting it up

1. Unzip it into a folder of its own, `C:\BCAD`. It writes `BCAD.CFG` (settings), `BCAD.SES` and `UNTITLED.BDF` there.
2. Make a folder for the drawings, such as `C:\W`, before DOSBox-X starts. It reads the folders once.
3. DOSBox-X with `core=normal`, 25000 cycles, VGA, started with `-set sdl autolock=true` and `mouse_emulation` as in `tools/pc`. Click once in its window, or the pointer won't move.

The screen is 640 by 480 with 16 colors.

## Working it from a script

- **The mouse.** The program reads movements. `bc.py` finds the arrow on the screen after each move, and corrects. Inside a tool the arrow is gone and there's a cross over the whole window, so it finds that.
- **Type positions.** All tools take them, also for picking something: `100 140` and Return. That's exact, and much safer than the mouse.
- **After a restart the view is another one.** bCAD picks the scale to suit the drawing. So positions on the screen only hold for a new drawing.
- **Defaults stay in the box.** Send Backspace a few times before a number, or `4` and `9` become 49.
- **Questions** mostly have No as the default. "Fill contour?" has Yes.
- **Names of files:** End and Return in the list, then the name with its path, `c:\w\name`. If a script gets out of step in the list, it can end up at the top, where there's no line for a new name, and then nothing is saved any more. Only a restart or going down through `C:` helps. Check that the file has a new date.
- **One script at a time.** `run.sh` and `b` hold a lock, after two of them typed into the same program once.
- **A name of a layer with more than 15 letters** ends the program. `run.sh` stops when it doesn't find the arrow any more.
- **An outline for hatching that was picked and then gets a corner** can't be left again. Kill the emulator.
- Hexagons, hatchings and so on take 15 to 45 seconds each with all three files, mostly because of looking for the arrow.

In `tools/`, `EMU_HOST` stands for the machine that the emulator ran on.

| Tool | What it does |
|---|---|
| `bcad.py` | reads a drawing or macro, lists it, makes a picture |
| `pcxcheck.py` | compares that with bCAD's own picture, dot by dot |
| `dxfcheck.py` | compares it with bCAD's own DXF, number by number |
| `same.py` | compares two drawings apart from what bCAD turns around |
| `pcl.py` | makes a picture of a printout for an HP printer |
| `pc`, `bc.py`, `b`, `restart.sh` | start DOSBox-X on a hidden display, work the program, take pictures |
| `run.sh`, `drawings.txt` | make all of the test drawings |
| `again.sh` | opens each one after a restart, saves it again and compares |
| `practice.txt` | the practice piece |

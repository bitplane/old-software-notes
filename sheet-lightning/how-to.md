# Sheet Lightning 3.60: running it, and working it from a script

The guide for people is `docs/sheet-lightning.md` in the oldcad repo. This is what somebody needs who wants to run it again.

## Version, source and terms

- The title page says 3.60. The files are from 1990 to 2000, by RevCAD of Nottinghamshire, also Revelation CAD.
- `sheet360.zip` from CICA 32, August 2000, disc 4. The sum is in `format.md`.
- Shareware. Free for trying it out and for work without profit. The licence forbids changing the program or taking it apart.
- No time limit. Without a key it exports patterns and 3D models only for up to two pieces, none of them oblique: "The unlicenced program can only output designs with a maximum of two elements with no oblique offset (skew)." Saving a design has no limit. We stayed within it.
- About 90 designs of the maker come with it. They aren't in our repos.

## Setting it up

1. Unpack it into `C:\SHEET`.
2. Start `SHEET`. It runs in protected mode, with the `DPMI16BI.OVL` that comes with it. The launcher for Windows isn't needed.
3. Space for the title page, Return for the Design System.

DOSBox-X ran with a VGA card, 16 MB and fixed 60000 cycles. 20000 is enough to draw with, but cuts take several seconds.

## Working it from a script

- **The mouse** gives movements, not places. DOSBox-X needs `autolock=true` and `mouse_emulation=locked`. `sl.py` looks for the arrow in a picture of the screen and corrects until it's there.
- **The arrow is stuck in the drawing area** now and then, and doesn't come back into the menu on the left. Push it far to the left in one go. After work on the sheet not even that helped once, and only a restart did.
- **F5 for every number.** Don't point at positions. `Home` puts the cross on the last point or a piece near it, which makes the direction of the next mouse movement certain.
- **`ORTHOG` and the switches X, Y, Z stay as they are** when a new design is begun, and so do the default diameter and the size of the room. A picture before the first piece saves a lot of time.
- **For a branch at an angle** ORTHOG has to be off, and then the cross needs two movements: one away from the pipe, one to the side it leans to. The angle has to be chosen before that.
- **`Match`, `Copy Face` is On after each start.** A branch then gets the diameter of the main pipe, whatever the default is and whatever is answered. `opt:m,o` in `sl.py` switches it.
- **A Return too many** answers the next question. "Overwrite" and "Match Up Element" both swallowed one. New file names avoid the first.
- **In the list of sides** for `REG`, 8 was used although 5 was typed.
- **Pictures** are 640 by 480 in 16 colours. Red wires are easy to pick out for a comparison.

In `tools/`, `EMU_HOST` stands for the machine that the emulator ran on.

| Tool | What it does |
|---|---|
| `sheetlightning.py` | reads a `.GRD`, `.GRP` or `.PAR`, lists it (`-l`), draws it (`-p`, cut: `-c`), prints the corners of its patterns (`-f`) |
| `chk3d.py` | compares our points and lines with the program's 3D DXF |
| `chkflat.py`, `chkflat2.py`, `chkflat3.py` | compare our patterns with the program's: pipes, pieces with corners, cones |
| `fit.py` | how the screen shows a point, and how well our wires agree with a picture of it |
| `dxf.py` | reads the DXF files that it writes |
| `page.py` | makes a page in full size from the HP-GL of a pattern |
| `pc`, `dc.conf` | start and stop DOSBox-X on a hidden display |
| `sl.py` | keys, mouse and commands of the program |
| `can.sh` | the practice piece, with the seconds after each step |
| `boot`, `go`, `rb`, `batch`, `get`, `flat` | restart, do one thing, do a list of things, fetch files, print a design on one line |

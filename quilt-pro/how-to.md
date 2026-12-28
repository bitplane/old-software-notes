# Running Quilt-Pro 1.0 in the workshop

It runs in DOSBox-X (2026.01.02) with Windows 3.1. No virtual machine, key or patch.

## Setting up

1. Unpack `original/quilt-pro-1.0.zip` into a new folder. `QuiltPro.img` is the install
   floppy. Unpack the image's files into another new folder.
2. Make a Windows 3.1 hard disk folder: copy the Windows install disks into one folder and
   run `SETUP /H:` with an answer file, as in `programs/easycad/new/notes/how-to.md`. We
   chose SVGA 800 x 600, 16 colours.
3. DOSBox-X settings: `machine=svga_s3`, `memsize=32`, `core=normal`, `cputype=486`,
   `cycles=fixed 60000`, sound off, and in `[autoexec]` mount the folder as C and the floppy
   files with `mount a FOLDER -t floppy`, then `win`.
4. In Windows, File > Run `A:\INSTALL.EXE`, Full installation.
5. For printing to a file, add the PostScript driver (Apple LaserWriter II NT) on `FILE:`.

## Driving it on a hidden display

- `autolock=true`, `mouse_emulation=always`, `sensitivity=100`, and `MouseSpeed=0` in the
  `[windows]` section of `WIN.INI`. Then `xdotool mousemove_relative` moves the pointer one
  dot for one. Click once in the DOSBox window to capture it.
- To go to a point, first push the pointer into the top left corner with big negative moves.
- Press the mouse button and release it about 0.08 s apart.
- While a shape is half drawn, the program holds the pointer in the drawing area, so a move
  to a menu stops short. Finish the shape or press both buttons.
- Maximised at 800 x 600, inch 0, 0 of the drawing is at screen point (19, 75), and at 100%
  one inch is 96 dots.
- Never press Alt+F4: the window manager on the hidden display closes DOSBox-X.
- ImageMagick draws the reader's SVG wrongly here. Draw it with a browser, or with your own
  script from `quiltpro.place()` and `quiltpro.outline()`.

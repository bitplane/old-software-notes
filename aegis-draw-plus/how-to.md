# Aegis DRAW Plus 2.01 setup

The supplied ADF boots Workbench 1.2 release 33.46 on an emulated A500
with a Kickstart 3.1 ROM, 1 MiB chip RAM and 512 KiB slow RAM. Keep the
floppy read-only. Workbench displayed the drawers on the floppy but did
not display the DrawPlus icon. Two independent extractions in the archive
agree byte-for-byte on the executable.

Copy DrawPlus, DrawPlus.info, Draw.Defaults, drawing.icon, part.icon,
stroke.fnt, hires.hcol, medres.hcol and the Plotters drawer from the
extracted disk to a private directory. Create empty Drawings and Parts
drawers there. Mount this directory as the Data volume at a boot
priority below the floppy. At Workbench, open Data and double-click
DrawPlus. The program starts with an empty drawing and shows its version
in the title bar before the tool status appears.

Use a dedicated hidden display, with no emulator network and with only the
private Data directory exposed to the guest. This run used FS-UAE, a
local Xvfb display, Mesa software rendering and Linux Landlock and
seccomp to restrict the host emulator.

When scripting input, hold buttons long enough for the emulator to
sample them. A press of about 120 ms and a gap of about 150 ms worked
for double-clicks in this setup. Give Workbench time to finish filling
a drawer before selecting its icon. The application file requester
can take about a second to populate.

## Reuse the launch tools

In the private working folder, put the delivered tools in tools/.
Copy the workshop's shared/tools/hidden-display.sh there. Copy
shared/amiga/root/usr into tools/usr, shared/amiga/KICK31.ROM to
disk/kick.rom and the supplied ADF to disk/draw-plus.adf. Make the
two disk files read-only. Prepare the guest/ directory with the
program and drawers listed above. Create run/, host/ and shots/.
Keep downloaded files and programs in that private folder.

On the Linux x86-64 host, compile the isolation wrapper and launch on
an assigned, free hidden display. The session script takes its display
number as an argument. Send stop to the control file from another
shell before leaving the session.

~~~sh
cc -Wall -Wextra -O2 -o tools/isolate tools/isolate.c
tools/session.sh 672
~~~

~~~sh
printf 'stop\n' > run/control
~~~

Set DISPLAY to the chosen display and XAUTHORITY to its run/Xauthority
file with the display number appended after a hyphen before invoking
the mouse helpers. With EMPTY already open, the drawing drawer empty
and HP 7475A selected, batch-export.sh can replay native fixture opens
and save raster and plot output. It records one picture for each reopen.

## In the shared box, without Workbench (used for testdata/fine)

Work in `~/work/aegis-draw-plus`, with two folders under `amiga/`:

- `sys/`, the boot drive `SYS:`: a copy of the whole extracted disk, with
  `s/Startup-Sequence` replaced by `stack 40000`, `cd Results:`, `DrawPlus`.
- `results/`, the drive `Results:`: `DrawPlus`, `DrawPlus.info`, `Draw.Defaults`,
  `drawing.icon`, `part.icon`, `stroke.fnt`, `hires.hcol`, `medres.hcol`,
  `Plotters/` and an empty `Drawings/`. In `Draw.Defaults` the three drawer
  strings were changed to `"""""Plotters"`. Keep a copy as `amiga/defaults.orig`.

Take `start.sh` and `stop.sh` from `programs/x-cad-designer/new/try/`, change the
Xvfb screen to 960x720x24, use `tools/fine/box.fs-uae` as `amiga.fs-uae`, and
start on your own display (`tools/fine/restart.sh` and `dp.py` say 473).

    tools/box timeout 900 python3 -B -I .../run.py b1 line-green line-yellow
    tools/box timeout 900 python3 -B -I .../reopen.py line-green line-yellow

- `dp.py`: menus, requesters, mouse positions (`x = 110 + 4.3 X`,
  `y = 421.6 - 3.89 Y` in host pixels with Grid Snap 5), save and plot.
- `run.py` draws the names defined in `b1.py` to `b5.py`, saves, plots and kills
  the drawing. `reopen.py` opens and pictures them after a restart; it needs one
  picture of the Kill requester (`pics/rect-40.png` here) to compare with.
- Kill Drawing keeps the Format settings for the next drawing.
- The requester can take many seconds to appear while the program redraws.
- A saved drawing name starts as `Drawings/Untitled`: empty the drawer field and
  press Return before typing the name. The Group name field keeps the last name;
  Right Amiga+X clears a string field.
- Left Alt is an FS-UAE key here (Alt+K toggles keyboard emulation): don't send it.
- Tab numeric entry did not open in this setup.

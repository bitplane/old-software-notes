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

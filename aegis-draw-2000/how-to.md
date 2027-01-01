# Running DRAW 2000 V1.00

Both 880 KiB ADFs are in the archive. Boot the program disk in DF0
and put the data disk in DF1. The program disk showed a startup
message and then Workbench. The data disk contains twelve drawings
and a library of parts.

The tested machine was an emulated A500 with Kickstart 3.1, 1 MiB
chip RAM and 512 KiB slow RAM for the first boot. The delivered
configuration uses 2 MiB chip RAM and faster CPU timing. It was
used to cold-open drawings and export bitmaps. The program floppy showed a Draw2000
icon, but the first launch from that icon returned to Workbench.
The same executable launched from a writable directory volume. Use
that volume as the working disk. In Workbench, open Data and
double-click Draw2000. Wait until the empty canvas and tool status appear.
The requester title shows DRAW 2000 V1.00.

## Private emulator workspace

Copy the supplied scripts from notes/tools to tools in the private
workspace. Copy the workshop's shared/tools/hidden-display.sh into
tools, shared/amiga/root/usr into tools/usr, and shared/amiga/KICK31.ROM
to disk/kick.rom. Copy the program and data ADFs as disk/program.adf
and disk/data.adf and make them read-only.

Copy Draw2000, Draw2000.info, Draw.Defaults, drawing.icon, part.icon,
stroke.fnt, hires.hcol, medres.hcol and the Plotters drawer from the
extracted program disk into guest. Create Drawings and Parts under
guest, plus run, host and shots at the workspace root. The emulator
mounts guest as Data, below DF0 in boot priority. The host emulator
has a filesystem allowlist and blocks Internet sockets. Both
floppies are write-protected in the emulator.

Compile the isolation wrapper on Linux x86-64, then start the session
on a free assigned hidden display. Use a second shell for input.

~~~sh
cc -Wall -Wextra -O2 -o tools/isolate tools/isolate.c
tools/session.sh 670
~~~

The control file accepts restart, pause, resume and stop. The session
script stops its own processes when it exits. Set DRAW_DISPLAY to
the assigned display number if it differs from 670. Source
tools/draw-ui.sh from the workspace if replaying the test coordinates.
They assume the standard screen and drawing window at launch.

~~~sh
printf 'stop\n' > run/control
~~~

The saved geometry files do not need Workbench icons or the
emulator's .uaem sidecars. The first cold boot may spend several
seconds on a blue AmigaDOS screen before the disk message and desktop.

For batch export, turn off the drawing grid, open a native drawing
from Data:Drawings and select the HP 7475A plotter. Then run
tools/batch-export.sh with the names of the drawings to reopen.
It writes a plot and IFF image to the volume root and captures each
reopen in shots. It uses ilbmtoppm to check that bitmap writes finish.

## Scripts for testdata/fine (1 January 2027)

`tools/fine/` drives the program in the box on display 474 with FS-UAE started straight from the Shell (no Workbench):
boot drive = the program files, `s/startup-sequence` = `stack 40000`, `cd SYS:`, `Draw2000`, drawers `Drawings` and
`Parts` made on it, `Draw.Defaults` pointing at them, and `modifier_key = rctrl` in the emulator config so Alt reaches
the Amiga. `boot.sh` (re)starts, `run.py b1 NAME...` draws, saves and plots, `reopen.py NAME...` takes the pictures.
The start/stop scripts are those of `programs/x-cad-designer/new/try/`. Tool keys must go by keycode (F1 = 67).

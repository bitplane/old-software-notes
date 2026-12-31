# Running AutoSketch 2.0 (Acorn) in the box

- RPCEmu 0.9.5 (from `programs/3d-editor/setup`) with a **RISC OS 4.02** machine folder `rpc4/` (as in `programs/vector-riscos/new/notes/how-to.md`). The disc is from 1989: we did not try the program on RISC OS 5.
- Work folder `W`: `rpc4/` (machine), `root/` (libraries, from 3d-editor/setup), `tools/` (these scripts). `rpc4/hostfs/mdf,004` = a monitor file; `rpc4/hostfs/!Boot,feb`:
  `LoadModeFile HostFS::HostFS.$.mdf` / `WimpMode X800 Y600 C256`
- Get the program off `AutoSketch2_0_Prog.adf`: Disc menu > Floppy > Load Drive :0, F12, `Copy adfs::0.$.* HostFS::HostFS.$.Prog.* R`, answer `Q`.
- `rpc4/hostfs/GO,feb`:

      Set Sketch$Dir HostFS::HostFS.$.Prog.!SKETCH
      Dir HostFS::HostFS.$.Prog
      Lib HostFS::HostFS.$.Prog.LIBRARY
      WimpSlot -min 3072K -max 3072K
      Run HostFS::HostFS.$.Prog.!SKETCH.sketch

- Run: `SHOP=... tools/box timeout 100 bash $W/tools/run.sh` (set SHOP inside the box), then `go.sh` (starts and answers the set-up questions), and `stop.sh all`. `env.sh` has the display number (263) and work folder name; change both.
- `run.sh` leaves the emulator paused; every script must `resume` first and `pause` last. Keep each script under about 170 s.

## Driving
- `a.py` (see its header): `c:X,Y` click, pixels of the X display. AutoSketch is 640x480 starting 20 lines down.
- Menu entry N (from 0, dividing lines count) is at y = 31+8N. Menu x: Draw 40, Change 100, View 165, Assist 230, Settings 300, Measure 385, File 465 (headings 24, 88, 152, 215, 296, 380, 447).
- With the default limits (12 x 9) a unit is 360/7 pixels, origin at screen (0,491).
- Dialog buttons: file name box (360,255), OK (256,271), Cancel (376,271). Open dialog: checkbox x 192, first row y 215, 8 apart, 12 rows, Page down (392,295), OK (256,335).
- **Typing loses letters now and then**, at any speed we tried. Check the file name on disc; open by the checkbox, not by typing.
- A file dialog ignores a click on a name; click the box to the left of it.
- **New** turns Grid, Snap and Coords off again.
- Save as: File entry 4, click the name box, type, Return, OK. Make DXF (entry 6) offers the drawing's name; with no name it says `Unable to open DXF file.`

## Second session
- A folder `rpc4/hostfs/Resources` makes the program save its set-up (`SketchCfg`) and not ask again. Delete `SketchCfg` to be asked.
- On a loaded machine typing at the `*` prompt fails. Instead: click the HostFS icon (70,590), double-click `GO` or a copy named `g` (158,88). Answer with `tools/q.sh 1 3 1 4 3 4` (in the work folder).

## Fourth session (quiet machine)
- F12 + `Obey HostFS::HostFS.$.GO` types reliably. Scripts `tools/g.sh` (helpers, pauses on exit), `tools/bad.py` (detects the bad-point box).
- `GO2,feb` = GO with `Dir HostFS::HostFS.$.Work` (short Open list; `Work/SKD`, `DXF`, `BAK`, `SLD`, `SHX`). Open list: row 0 is `<^>`, then names sorted, row y = 215+8n.
- A script cut off by `timeout` can leave a dialog with a value box open: the next keys go into it. Keep scripts under 100 s; look before going on.

## Fine test drawings (quiet use of typed points)
- Everything can be typed, also at `Select object:` and window corners: `tools/sk.py` (on top of `au.py`, `acorn.py`) draws, sets, saves and writes the DXF, and prints what the reader finds. Typed text arrived without a lost letter with 0.055 s down and up. File dialogs take a typed name in the File box.
- The disc unpacks without the emulator: `tools/adfs.py IMAGE OUTDIR` (old-map ADFS). The box needs `libqt5widgets5t64` and `libqt5network5t64` (now in the Containerfile).
- `tools/boot2.sh` restarts the emulator and AutoSketch. `tools/reopen.py` opens every drawing after a restart and makes picture, slide and plot; `tools/plotters.py` answers the set-up questions for each plotter.
- **Group** is only made when the next drawing or editing command is chosen. Saving straight after the window gives a file with a half-made group.
- In Settings > Text wait after each click: tick the font, 1 s, Load Font, up to 6 s, tick it under Pick Active Font, 1 s, OK. Too fast gives `You have not selected a loaded font`.
- An array of 300 needs 10 s to draw, and again after Accept; a plot of it takes half a minute. Before the emulator is stopped or frozen the file must have grown to its end (HP-GL ends with `SP;`).
- Plot puts its OK 16 lines lower when the plotter has many paper sizes (DMP-56). LaserJet also asks for the resolution, Epson and Plotmate for model or paper.
- A box of paper bigger than the drawing doesn't move it: what lies left of or below 0,0, or far outside, is not plotted.

# Running Home Design 3D (evaluation 2.0) in the workshop

Windows 3.1 in DOSBox-X, 800x600, 16 colours, in the box. Scripts in `tools/` here. Copy them to
`~/work/home-design-3d/scripts5` (or set `HD3D_WORK`, `HD3D_DISPLAY`, `OLDCAD`; see `env.sh`).

    B=~/oldcad-data/tools/box; S=$HOME/work/home-design-3d/scripts5
    $B timeout 300 bash $S/setup.sh      # once: Windows 3.1 folder + A:\SETUP.EXE, installs to C:\HDW3D-EV
    $B timeout 90  bash $S/start.sh      # Xvfb, DOSBox-X, waits, captures the mouse; the program is open
    $B timeout 90  bash $S/drive.sh click 38 27 shot a1
    $B timeout 60  bash $S/stop.sh all

- The mouse is captured (autolock): `drive.sh` moves it relatively from the top-left corner. Windows needs
  `MouseSpeed=0` in WIN.INI, or positions come out wrong.
- Screenshots land in `$W/shots`.
- Help text: `tools/hlp.py HDW3D.HLP` (own WinHelp 3.1 reader); menus, dialogs and strings: `tools/neres.py HDW3D.EXE`;
  designs: `tools/hd3.py FILE.HD3` (see `format.md`). README.WRI is plain text from byte 128. Run all with `python3 -I`.
- Menus answer to Alt+letter through `drive.sh key alt+o key a key w`, except while Rotate, Zoom or Measure Area is on.
  Don't press Alt+F4 to close a help window: if the program has the focus it quits without asking.
- Busy machine: `drive.sh` now waits 0.12 s between the 100-pixel mouse steps (at 0.04 one step was lost and clicks landed
  100 px off). Pause a second after each action and look before the next one.
- The program writes `c/WINDOWS/HDW3D.INI` on exit. Move it away (program closed) to start with a new installation's settings.
- While Measure Area is on, menus do not open; press Escape first.
- `d.sh ARGS` (copy to the work folder) runs drive.sh step by step with a pause after each.

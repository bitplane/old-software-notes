# Running and driving CAD 64
Work folder `~/work/cad-64-orpheus` with `roms/` (see VICE notes) and `disk.d64` (copy of original/166.d64). Display 142.
Scripts (tools/, copy to `<work>/scripts/`): start.sh (boot), restart.sh, drive.sh (joystick/keys/screenshots), lib.sh
(`tri`, `prism`, `tomain`, `save`, `att`), monc.sh (VICE monitor, Alt+H: `attach "file" 8`, `bsave`, `r`). Run with
`tools/box timeout 170 bash <script>`. Stop: Alt+Q, or kill the pids in vice.pid, openbox.pid, xvfb.pid.
- Each menu remembers or resets the hand unpredictably: step `up 8` first (it stops at the top), then down N, and look.
- lib.sh `save` and `tomain` drifted in one long run; check a screenshot between menus.
- Letters t and r are often lost when typing names.
- The view takes 10-25 s to draw.
## Snapshots (29 Dec, second session) - by far the best way to explore
- tools/l.sh: `snap NAME`, `back NAME` (monitor dump / undump), `savef`/`loadb`, `mt` contact sheets.
- **After undump the keyset joystick is dead** until `resourceset "JoyPort2Device" "1"`, `"JoyDevice2" "2"`,
  `"KeySetEnable" "1"` (back() does it). A deterministic state also means no more counting menu positions.
- A figure variant that differs in one thing: snapshot before that step, then redo only that step.
- Printer for the P/Q keys: `-userportdevice 1 -pruserdrv raw -prusertxtdev 0 -prtxtdev1 $W/print.bin`.
- In a loop, keep loop variables away from `up`/`dn` (they once overwrote `i`).

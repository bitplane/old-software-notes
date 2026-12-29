# Running and driving TigerCad 1.004

Display :259, work folder `$HOME/work/tigercad` inside `tools/box`. Copy `notes/tools/*` to its `tools/`, make `cmd/ shots/ pics/`, export `SHOP` (the workshop folder) for `up.sh`.

Install (fresh prefix `wp/`, via the sandbox): `wineboot -i`; set `HKCU\Software\Wine\X11 Driver` `UseEGL`=`N`, `GrabPointer`=`N`; `TigerCadInstaller.exe /S`; copy `mfc42.dll` into `drive_c/windows/syswow64` (we took it from another workshop prefix).

- `tools/up.sh`: Xvfb **with `-extension MIT-SHM`** (without it wine died with an X_ShmPutImage error once the program window opened) and the sandbox with a command server (`server.sh`).
- `tools/ready.sh`: start, press Continue (690,516), close the help window (click its title at 800,316, Alt+F4). The example drawing stays open.
- `tools/d "c X Y" "k key" "t text" "w s" "s name"`: drive; resumes the processes first and pauses them after. `lib.sh` has `xy "dx dy"`, `org`, `ln`, `new`, `style`, `saveas`, `dxf`, `paste_at`, `txt`, `rdrag`.
- `tools/down.sh`: stop everything by the saved process ids.

Driving notes: draw by keyboard (`x`, coordinates, command letter), which is exact. In a new drawing the origin is at screen (517,415) and one unit is about 0.648 px, until zoomed. In file boxes Ctrl+A does not select: use End, Shift+Home. An open error box swallows later keys, so check screenshots. A restart plus 10 drawings takes over 3 minutes: give `timeout` 450.

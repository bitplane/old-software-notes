# Start and drive Madori Windows 1.42

Work folder `~/tmp/oldcad-box/oc-learn-madori` (`app/` = unpacked files; `wp/` = Wine 11 prefix, `wp/drive_c/madori` = program). Display 198. All with `tools/box timeout N bash SCRIPT`; scripts in `tools/` (they expect to be in `$HOME/tmp/oc-learn-madori/scripts`).

1. Once: `grab.sh` sets `GrabPointer=N` and `Managed=N` in the prefix.
2. `Xvfb :198 -screen 0 1024x768x24` **without any window manager**, then `restart.sh`. `start11.sh` starts openbox when the display does not exist yet: stop that openbox (by its id) before starting the program.
3. Drive with `ui.sh SHOT "c X Y;s 2"`, or source `lib.sh`: `fresh`, `part "CATX CATY" INDEX X Y`, `sav NAME "comment"`, `opn NAME ROW` (file in `C:\`, list row from 0).

With openbox, dialogs often stayed unmapped and the program seemed dead; with Wine's virtual desktop the selector never showed. With `Managed=N` and no window manager everything used here worked. Open at most 2-3 files per start.

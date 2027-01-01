# Start and drive Madori Windows 1.42

Work folder `~/work/madori` (`app/` = unpacked files; `wp/` = Wine 11 prefix, `wp/drive_c/madori` = program). Display 198. All with `tools/box timeout N bash SCRIPT`; scripts in `tools/` (they expect to be in `~/work/madori/scripts`).

1. Once: `grab.sh` sets `GrabPointer=N` and `Managed=N` in the prefix.
2. `Xvfb :198 -screen 0 1024x768x24` **without any window manager**, then `restart.sh`. `start11.sh` starts openbox when the display does not exist yet: stop that openbox (by its id) before starting the program.
3. Drive with `ui.sh SHOT "c X Y;s 2"`, or source `lib.sh`: `fresh`, `part "CATX CATY" INDEX X Y`, `sav NAME "comment"`, `opn NAME ROW` (file in `C:\`, list row from 0).

With openbox, dialogs often stayed unmapped and the program seemed dead; with Wine's virtual desktop the selector never showed. With `Managed=N` and no window manager everything used here worked. Open at most 2-3 files per start.

## The fine test drawings (display 497)
`tools/data-lib.sh` (source it in the box, `WORKSHOP` set) drives a copy of the work folder, `oc-data-madori`: `run NAME "comment" function` makes a drawing, `reopen NAME` opens it again. Without a window manager a dialog now and then never appears: `run` then restarts and makes the drawing again. Click only after about 3 s from start. Keep parts' click points a few pixels clear of other parts and of the area box (top left), or the part stays held. `tools/data-reopen.sh` opens every file and takes its picture.

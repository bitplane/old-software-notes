# Elite Drawing Board 6.01.195 (2011 demo): how to start, drive and stop it here

Wine 11 in the box (`tools/box`), display 115, work folder `~/work/elite-drawing-board` (inside the box also `~/work/elite-drawing-board`). Scripts in `new/notes/tools/` (they find the workshop from their own place; `EDB_WORK`, `EDB_DISPLAY`, `EDB_SHOP` override).

    T=$HOME/tmp/oldcad-data/programs/elite-drawing-board/new/notes/tools      # use the workshop's full path inside the box
    W=$HOME/work/elite-drawing-board                                    # inside the box
    D="$W/wineprefix/drive_c/Program Files (x86)/Elite Software/Drawing Board 6"
    tools/box env EDB_DESK=0 EDB_DIR="$D" $T/run.sh 'C:\Program Files (x86)\Elite Software\Drawing Board 6\DrawBrd.exe'
    tools/box $T/x "w 14" "s start"        # screenshot lands in $W/shots/start.png
    tools/box $T/stop.sh all

`x` commands: `c X Y` click, `d X Y` double, `r X Y` right, `m X Y` move, `drag X1 Y1 X2 Y2`, `k ctrl+s`, `kd shift`/`ku shift` hold a key, `t text`, `w SECONDS`, `s NAME [WxH+X+Y]`.

`dnd X1 Y1 X2 Y2` is a slower drag. Menu titles are at y=41: File 49, Edit 89, Draw 127, Format 172, View 217, Drawing Board Tools 294, Tools 385, Window 433, Help 479. At whole-page zoom (click 174,94) the page runs from x=475,y=153 at about 12.2 px per foot.

Screen is 1024x768, openbox, no Wine virtual desktop. Drive C: is `$W/wineprefix/drive_c`; save drawings to `C:\name.dbp`.

## Traps

- **A printer is needed.** Without one, New from a template leaves an empty window and the program spins for ever. `printer.sh` adds a pretend one.
- The installer crashes Wine (`free(): invalid size`) after about 400 files, silent or not. The program runs anyway, but **its own help file `Drawbrd2.chm` is not on the disk**. The same Drawing Board help topics are inside Ductsize's `Ductw.chm` (in `Elite Software\Ductsize 6`), which was installed.
- Use `EDB_DESK=0`.
- The Tip of the Day box says TIPOFDAY.TXT was not found (even when started in the program's folder). Untick "Show Tips at Startup" once.
- File > Exit moves down once there is a recent-files entry.

## Rebuild from nothing (not tried as a whole)

`wineinit.sh`; copy the files that 7-Zip takes out of `original/ducsetup.exe` to `drive_c/inst`; `EDB_DESK=0 run.sh 'C:\inst\SETUP.EXE' /S`; `printer.sh`.

## Second explore session

- The prefix now has `HKCU\Software\Wine\X11 Driver` `GrabPointer`=`N` set. It did not help catalog drag.
- Windows 98 trial (no working result, see `explored.md`): overlay `vm/disk.qcow2` in the work folder on the ready 98 disk; scripts `n/start-vm.sh` (now `-cpu pentium3`), `n/do` and `n/mon.py` there, adapted from `programs/sierra-landdesigner/new/notes/tools/`. The guest holds the 2005 version.

## Windows 98 retry (latest)

`q/q34.sh` in the work folder boots the guest (ends any VM on its monitor socket, runs `n/start-vm.sh`) and runs `D:\DB6\RUN.BAT` (`xfer/DB6/`: program folder, OCX, catalogs, `.wef`). `n/do "click X Y" "shot NAME"` drives it, shots in `shots98/`. Shut down: close windows with Alt+F4, then `keys ctrl-esc`, `keys u`, `keys ret`; QEMU exits by itself.

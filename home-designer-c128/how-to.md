# Starting and driving Home Designer (x128)

- Work folder: `disks/master.d64` (gunzip of `original/homede.d64.gz`), `disks/work.d64` (copy, configured), `vicedata/` (the `data` folder of the VICE 3.9 source, for ROMs), `scripts/` (copy of `notes/tools`). Set `W` and `SHOP` if the folders differ.
- `tools/box timeout 60 bash scripts/start.sh disks/work.d64 disks/data.d64` (display 225). In a script: `. scripts/lib.sh; boot disks/work.d64 data.d64` goes from nothing to the editor's `#` prompt (about 90 s).
- **Use the early C128 ROMs** (318018-02, 318019-02, 318020-03, from zimmers.net `pub/cbm/firmware/computers/c128/`, in `oldrom/`): put `-basiclo … -basichi … -kernal …` in `vice.extra`; `inner.sh` passes them after `-config` (before it, the keyset joystick is lost and keypad keys are typed). With VICE's -04/-05 ROMs every command after `LOA` answers `??`.
- Empty RETURN after every `LOA`/`FIL`. One `FIL` per boot; a `LOA` before the draw and save is fine (`drawings.sh`).
- Keys go through VICE's monitor `keybuf` (`v 'ins lin'`), disks too (`attach`, `detach 9`; detach before listing with c1541, or a new file shows as unclosed).
- Joystick in port 2 is the pointer: `pt X Y` steers the crosshair (sprite 0, read back through the monitor) to pixel X,Y of the 320x200 picture and presses fire. Drawing area about x 0-247, y 9-160. Menu words at x 250-319, rows every 8 pixels from INSERT at y 4.
- North is KP_Equal (keycode 125): KP_Divide never arrived and F9 by name came through as Alt+F9, a reset.
- Stop with `stop` (kills the pid in vice.pid), then the pids in openbox.pid and xvfb.pid.
- Configuration used: drawing and library device 9, printer VIC-1525/MPS-801, plotter CBM-1520, ratio 1.25, joystick.
- A boot takes about a minute; run multi-boot scripts in the background with a long box timeout.
- Editing commands: `;` ends `ENT`. ESC leaves a command (at `#` follow it with RETURN). `goto` now has 24 steps of at most 0.9 s; extra VICE options go in `vice.extra` in the work folder. VICE snapshots (`dump`/`undump`) stop the keyboard joystick working.
- Keep each foreground script under 180 s.
- `;` at `ENT` is sent alone (`kb ';'`), never with RETURN. `-drive9type 1571` (in `vice.extra`, after the drive options) works too. Detach a disk before listing it.

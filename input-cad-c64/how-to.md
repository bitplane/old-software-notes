# Start and drive INPUT-CAD V4/1 (29 Dec 2026)

Work folder in the box `~/work/input-cad-c64`, display 160. Scripts in `tools/` expect to be in its
`scripts/` folder; they need `roms/` and `work.d64` (copy of `patch.d64`: cad patch, cad v4, cad v4/1).
Run all with `tools/box timeout N bash ...`.

- `boot.sh`: (re)start VICE, load `cad v4/*`, warp for the load, warp off at the end. `EXTRA=...` adds VICE options.
- `drive.sh`: `k:` held key, `q:` short tap (one cursor step), `p:`, `t:` text, `s:` screenshot, `nowarp`, `quit`.
- `s.sh`: drive.sh plus a montage of its shots in `out.png`. `m.sh`: shell functions for saving. `final.sh`: the
  guide walkthrough, restart, reopening and print test.
- `mag.sh ISSUE SPACES`: open INPUT-CAD's title in a magazine issue. `attach.sh X.d64`: swap disk.
- `pages.py`: text of booklet pages (booklets from pagetable.com/docs/input64/, `input64-YYMM.pdf`).

C64 keys: ← is the PC's End, STOP is Esc. **Check that warp is off** (green lamp in the status bar): with warp
on, every tap moves the cursor dozens of pixels, which is what the save test saw. Quit with Alt+Q; a new file
shows as `*prg`, 0 blocks, until the emulator has written it out.
Patch build: 5/87, ID-Werkstatt, CAD.Patch, CTRL+S, D, name `cad patch`; run with `-basicload` (load ,8).

## Exact keys (use this)

Under host load xdotool presses are repeated or lost. `tools/cad.py` sends keys into the C64 keyboard buffer
through VICE's remote monitor (`relay.py`, `inner.sh`, `startm.sh`, all in `scripts/`), one at a time, exactly:
`cad.py boot:work.d64 w:5 "m:warp on" w:100 "m:warp off" Z RET F1 RIGHT*5 SH1 s:name`. STOP works this way too.
Keep each call under 175 s (about 1.7 s a key). Stop with `tools/stop.sh`.

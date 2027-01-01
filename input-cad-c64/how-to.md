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

## Scripted test drawings (`tools/data/`, 31 Dec 2026)

Work folder `~/work/input-cad-c64` in the box with `scripts/` (these files), `roms/`, `prog.d64` (a copy of
`patch.d64`), a blank `data.d64` and `shots/`, `out/`. Display 452. Set `WORKSHOP` to the workshop folder.
`restart.py 6` boots; `batch.sh NAME...` draws from a memory snapshot (`base.vsf`, made with the monitor's `dump`
at the main menu), saves and copies out; `reopen.py` restarts nothing but loads every file into cleared memory and
pictures it; `compare.py` checks the files against the typed numbers. A drawing takes about 20-60 s.

- Cursor variables: x `$1AC3`, last x `$1AC5`, y `$1AC7`, last y `$1AC9` (u16 LE). Poke the live pair inside a mode,
  all four before entering one. The circle and the F7 frame keep positions of their own.
- Screen text is at `$CC00` (menus). Screenshots: the monitor's `screenshot "file" 2`; after `undump`, window
  captures with `import` show black patches.
- `undump` before `detach 8` loses what was last written to the disk.

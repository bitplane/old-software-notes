# Starting and driving DR Draw (29 Dec 2026)

Work folder used: `~/work/cpc-dr-draw/w2` (kit/ copied from the job folder, scripts/, run/, dl/). Display 169. Everything runs under `tools/box`.

1. Emulator: patched Caprice32 (`tools/caprice32-autosave.patch`, build notes in `~/tmp/sonnet-batch/cpc.md`).
2. CP/M Plus: `CP-M Plus.dsk` (address in `../try.md`). Keep a copy as `run/sys.dsk`; DR Draw sides as `run/a.dsk`, `run/b.dsk`.
3. Work disks, made with `tools/put.py BASE OUT FILES...` (files extracted with `tools/cpcdsk.py IMG get DIR`):
   - `run/boot.dsk` (from sys.dsk): C10CPM3.EMS PROFILE.ENG LANGUAGE.COM SETKEYS.COM KEYS.CCP DIR.COM PUT.COM, ASSIGN.SYS, DRAW.COM GSX.SYS DDMODE1.PRL DDMODE2.PRL KEYS.DRW PIP.COM SUBMIT.COM, DDFXLR7.PRL (from system disk side 3).
   - `run/draw2.dsk` (from b.dsk): DRAW.001-009, DRMSG40/80.TXT, FONTA/B/C.BIN, ASSIGN.SYS, GSX.SYS. About 30K free.
   - ASSIGN.SYS used: `21 A:DDFXLR7`, `11 A:DDFXLR7`, `01 A:DDMODE1`, `02 A:DDMODE2`.
4. `tools/boot.sh`: starts it, `|cpm`, `put printer file a:plot.prn`, `b:`, `a:draw` (about 1 minute).
5. `tools/step.sh FILE` runs drive commands against the running emulator. `tools/pos.sh`: `at X Y` (closed loop with `where.py`; X Y are pixels of the 768x540 window), `sel` (SPACE = PICK), `dn` (RETURN = DONE), `m1 I` / `m2 I` (item 0-6 of the upper / lower menu row).
   - Keys must be held about 0.14 s, or steps get lost. Redraws take up to a minute: wait long.
6. Stop: `cpc_quit` (F10), then kill the pids in `openbox.pid` and `xvfb.pid` in the box.

## Second session (29 Dec, evening)
- `tools/helpers.sh` (copy as `s/h.sh`): `m1 I`, `m2 I`, `pk X Y WAIT`, `dn WAIT`, `s NAME`, `sheet`. `tools/boot.sh DATA.dsk "-O system.printer=1"` boots and starts DRAW; printer bytes go to `printer.dat`.
- The machine was busy: boot to menu 100 s, grid 30 s, save 25 s. Keep a script under 175 s or run it in the background.
- `at` types arrow keys: never call it while a text prompt is open. After `Save` the picture is closed: `Rec` it again.

## MAME instead (31 Dec, the `testdata/fine/` set)
`notes/tools/mame/`: MAME `cpc6128` headless (`-video none -nothrottle`, about 20x real speed), driven frame by frame by `drive.lua`. No lost keys, the pointer is exact, so nothing needs a screenshot to steer.
- Work folder `~/work/cpc-dr-draw`: these scripts in `tools/` (with `put.py`, `readpix.py` from `notes/tools/`, `cpcdsk.py`, `unhfe.py` from the film job), `roms/cpc6128/`, `boot.dsk`, `draw.dsk` as above. Run inside the box.
- `python3 -B -I tools/b1.py` makes a batch (`draw.py` has the commands); `reopen.py re.list` opens every file in a fresh machine; `scr.py` takes `Outp Scr1` pictures; `prt.py` prints with `-centronics printer -prin FILE`.
- Screen pixels of the 768x272 snapshot: page x = (px-74)/72.8, y = 9.25-(py-100)/34.2. Cursor step 20x10 px, with Shift 2x1. `Cre` and `Rec` put the pointer back in the middle: the scripts run it into the top left corner before each menu pick.
- Give a save at least 35 emulated seconds, much more for a big picture: ending MAME earlier leaves a short file.

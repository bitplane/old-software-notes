# Running AI-CAD 1.13 (PC-98 MS-DOS) in the workshop

Scripts in `notes/tools/`. Everything runs in `tools/box`.

## Set up (once)
1. `W=~/tmp/oldcad-box/oc-learn-ai-cad`; `lha x original/aicad.lzh` into `$W/c`; add `mouse.com` from `programs/pc-cad/original/pccad/x/`.
2. `nasm -f bin -o $W/c/setkeys.com notes/tools/setkeys.asm`
3. `drive.dat` is shipped as `D:`. Put `C:` + CR LF into it, or the file screen says ディスク異常.
4. Copy `notes/tools/{start.sh,drive.sh,stop.sh,pc98.conf,f.map}` to `$W/scripts`.

## Start, drive, stop
    tools/box timeout 100 bash $W/scripts/start.sh            # display 183, restarts if running
    tools/box timeout 90 bash $W/scripts/drive.sh go:540,103 click s1 @Return P1 100 200 10 shot:a
    tools/box timeout 60 bash $W/scripts/stop.sh all

`drive.sh` items: `@Keysym`, `text` (typed + Return), `t:text` (no Return), `go:X,Y` (mouse to screen position), `click`, `sN`, `shot:NAME` (into `$W/shots`).
`sheet.py OUT a b c` puts shots on one sheet.

## Function keys (solved; the save test's "F1-F10 do nothing" had two causes)
1. **The host F keys never reached the guest.** In this DOSBox-X (2026.01.02) with xdotool on Xvfb, F1..F10 gave nothing, not even a BIOS key code (tested with a small key-printing program), also with `usescancodes=true`, with the JIS layout, or with a mapper line `key_f1 "key 58"`. Fix: `f.map`, a whole mapper file that puts PC-98 f.1..f.10 on the keypad. **So drive f.1..f.9 as `@KP_1`..`@KP_9` and f.10 as `@KP_0`.** (A person at a real keyboard may find F1 works; not tested.)
2. **AI-CAD expects its own key strings.** It writes them into PC-98 MS-DOS's internal key table (pointer at 0060:16C0), which DOSBox-X doesn't have, so F keys send the default `ESC S`.. and are ignored. From its code: f.1..f.10 and Shift+f.1..f.10 = `1Fh` `'1'`..`':'`; ROLL UP, ROLL DOWN, INS, DEL, ↑ ← → ↓, HOME CLR, HELP, Shift+HOME = `1Eh` `'1'`..`';'`. `setkeys.com` sets them with INT DCh CL=0Dh, which DOSBox-X does support. (The earlier note's "1Eh+digit for F keys" and `fkeys.asm` were wrong; don't use them.)

On a real PC-98 neither step should be needed.

## Keys and mouse
- Mouse: PC-98 `mouse.com`, `autolock=true`, one click captures it; only relative motion counts (`go:` handles that).
- Letters, digits, Return, Esc, BackSpace, arrows work. Hold keys about 0.15 s (`drive.sh` does).
- Mouse clicks on the on-screen buttons work.

## Leaving point entry
After Z the program goes straight to the **name** of the next point, where the f-key labels are blank and f.10 does nothing. Press **↑** there to go back to 点番号, then **f.10** (MENU).

## Submenus in DOSBox-X
Traverse, coordinate calc and auxiliary are separate EXEs; the program types their name into the keyboard buffer and exits. From `ai.bat` the first hop worked (座標計算 → `ai3`); later hops stopped at `C:\>` with the old picture left and the clock stopped. Then drive the name yourself: e.g. click 補助機能, `s3`, `ai4`; click PE-CAD変換, `s3`, `ai43`; click MENU, `s3`, `aicad`. The list is in `explored.md`. Loaded points survive this.

`start.sh` restarts by killing the emulator, and restores `xyz.dat` from `$W/unpack` (a second copy of the unpacked archive, make it at set-up): a leftover one once left the screen black but for the menu.

Screen positions for `go:`: MENU items x=540, y = 103, 135, 167, 200, 232, 264, 296; 中止 563,338; 実行 606,345.

## Changes in the finish stage
- `drive.sh go:X,Y` now takes screenshot (image) coordinates and runs `goto.py` (needs `cursor.npy`), which finds the pointer on screen and nudges it: the old fixed scaling failed at times because mouse.com accelerates. Copy both into `$W/scripts`.
- One drive.sh script per call should stay under about 150 s; give each start.sh its own `timeout 70` or more.
- After returning from a calculation to the ai3 menu, clicks did nothing: restart, or f.10 and type `ai3`. At `C:\>` the keypad keys leave junk on the line.
- `prnhook.asm`/`prndump.asm`: unfinished attempt to catch printer output (see explored.md).

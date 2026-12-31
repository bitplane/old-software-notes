# Micro CADAM demo: how to start and drive it (for the next agent)

QEMU 10, no KVM, headless (no X display needed). C: is a raw copy of the Windows 98 disk, used only as MS-DOS 7.1; D: is a 32 MB FAT16 disk with the program. Work folder `$HOME/work/micro-cadam` (inside the box), or set `MCW`.

```
tools/box timeout 500 bash <workshop>/programs/micro-cadam/new/notes/tools/setup.sh     # once
tools/box timeout 300 bash .../notes/tools/draw1.sh                                     # boot, draw, file
tools/box timeout 300 bash .../notes/tools/reopen.sh SAVETEST,1 NAME                     # restart, call, screenshot
tools/box timeout 100 python3 -I .../notes/tools/q.py ACTION...
tools/box python3 -I .../notes/tools/q.py quit                                           # stop QEMU
```
`setup.sh` is the set-up commands of this run put into one script; it was **not** run as a whole.

## q.py actions
`start`, `t:TEXT` (+Enter), `y:TEXT`, `k:ret` / `k:f1` / `k:f2`, `at:X,Y` (screen pixel, exact), `mv:DX,DY` (mickeys, 1.25 px each), `c` left (select), `mid` (indicate), `r` right (YN), `s:SEC`, `shot:NAME` (to `shots/`), `quit`. The VM is paused between calls.
`at` keeps its own position (starts bottom left, `0 384`). After `mv` or a program restart without `start`, it is wrong. `mid` has not been tried.

## In the program
- `MCADAM` at the DOS prompt (or `MENU`). Wait 30 s. Type `CAD,DEMO`, Enter.
- New drawing: click `/START/` (33,438), type `name,ext`, Enter. Keys X,Y in inches; at window 1.0 the origin is pixel (320,242) and 1 inch = 75 px.
- F1: pop-up menu at the cursor. With the cursor at (320,240): FL (295,215), LN (344,119), CR (367,119).
- LN: `/PT-PT/` (340,435), then `x,y` Enter twice per line. CR: `x,y,r` Enter.
- File: FL, `/FILE/` (151,435), Enter at `Key filename / YN same name`.
- Call: on the FILES screen `/CALL/` is already underlined: just type `name,ext`, Enter.
- F2 = YN button (from the manual).

## Traps
- Typing sent too fast, or right after a click, sometimes stops registering (the program looks hung; seen about five times, cause unknown, including at the logon and after clicking CALL). Restart, leave 1-3 s between entries, and prefer the keyboard.
- Killing QEMU leaves `JRNL.TMP`; the next logon offers `/RECOVER/`. `reopen.sh` deletes it first.
- `SET MCADAM= /dMOUSE /c03F8 /s050` is the setting as supplied; use only that. Checked 31 Dec 2026: the program starts and works with it.

## Added 31 Dec 2026
`q.py` also has `f:CODE` (F1 pop-up, then the function square), `w:X` (SELECT the bottom-line word at screen x), `sel:x,y` / `ind:x,y` / `p:x,y` (inches, window 1.0). `mid` (indicate) works. A script that runs over its `timeout` leaves the VM running: send any `q.py shot:x` to pause it again.

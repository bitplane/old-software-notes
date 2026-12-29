# For the writer (and the next agent)

Open, most useful first:
1. A pair of files differing in one coordinate. Easiest: restart, `loadfirst` (box), EDIT > POINTS, `+ +`,
   Return, joystick right, button, RUN/STOP, back to main menu, save as `boxx` (name inside stays BOX).
   For Z: CREATE "box" again typing point 3 with Z=30, save as `boxz`.
2. How to leave the VIEW menu (button on empty screen and RUN/STOP did nothing once).
3. Exporter and printing to a VICE printer file: not run.
4. SCALE, DISTORT, MOVE, EDIT > LINES / LIST / ADD / DELETE, DISK > SCRATCH / FILES / MASTER.
5. Picture of two.seq reopened; what "save as one figure? Y" writes; the -11 in two.seq.

## Checklist
- [x] CREATE: name, USE KEYBOARD? Y, typed points, RUN/STOP, join with + and Return, RUN/STOP. shots j0-j5, f1-f5
- [x] CREATE a second figure (both stay in memory)
- [ ] CREATE with USE KEYBOARD? N (joystick)
- [x] Limits: 160 X ok, 161 rejected; Y 100 ok, 159 rejected; field takes 3 characters; no decimal point;
      point (160,100,99) stopped the program with ?ILLEGAL QUANTITY ERROR IN 22003 (once)
- [x] EDIT: figure chooser; POINTS: + - g(GOTO WHICH POINT:) Return (pick up) joystick button. shots m1-m6, n1-n4
- [ ] EDIT > LINES, LIST (SCREEN/PRINTER), ADD, DELETE (from program text)
- [x] VIEW: figure, button, menu; ROTATE DOWN and RIGHT 45; SHIFT DOWN 10 (result not saved). shots q2-q3, z9-z10, t1
- [ ] VIEW > SCALE, DISTORT, MOVE
- [x] DISK > SAVE (one figure, two figures with N), LOAD (list, GIVE NEW NAME FOR BOX)
- [ ] DISK > SCRATCH, MASTER, FILES
- [x] RESTART: ARE YOU SURE? YES NO (NO tried)
- [ ] configure, exporter (listings read only; petcat -2 lists both)
- No text tool and no circle tool in any menu. The disk has ready figures such as `.circle.` (not loaded).

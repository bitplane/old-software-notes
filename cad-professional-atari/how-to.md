# CAD project 1.3 demo (Atari ST): how to start and drive it

## Start, drive, stop (all in the box)
```
tools/box timeout 90 bash programs/cad-professional-atari/new/notes/tools/start.sh   # makes $HOME/tmp/oc-learn-cad-professional-atari/c from the zip; display :149
tools/box timeout 60 bash .../new/notes/tools/d.sh home w:1 m:99,9 w:1 k:Help w:6 s:x   # drive; shots in run/shots
tools/box timeout 30 bash .../new/notes/tools/stop.sh all
```
Hatari 2.6.1, mono ST (640x400), 4 MB, EmuTOS 1.3 (`shared/emutos`, 1024k image), C: is a host folder, autostart `C:\PROJECT.PRG`.
`drive.py` lists its commands at the top; positions are Atari screen pixels. `c:X,Y,3` is a right click. Start with `home` once
after each start (start.sh forgets the old pointer position). Keys: `k:Help`, `k:Return`, `k:BackSpace`, `k:Escape` (empties a field).

## The two changes needed on EmuTOS (start.sh makes them)
1. `REPLAY.ACC` (player of the self-running demo) is moved out of C:. With it EmuTOS panics at boot (Line F).
2. `C:\AUTO\FONTFIX.PRG`, ours. `PROJECT.PRG` links its fonts to the system 8x8 font by writing into that font's header. EmuTOS
   keeps the header in ROM, so the program dies at start with "Panic: Bus Error" (tried: 1 MB and 4 MB, EmuTOS 1.3 and 1.4).
   FONTFIX copies the header to resident RAM and points the Line-A font table at the copy.

Source `tools/fontfix.s`; build (binutils for m68k):
```
m68k-linux-gnu-as -m68000 fontfix.s -o f.o && m68k-linux-gnu-objcopy -O binary f.o f.bin && python3 -I mkprg.py f.bin FONTFIX.PRG
```
**Another TOS?** No. The workshop has only EmuTOS (`shared/emutos`, and 512k EmuTOS 1.4 in some `programs/*/setup`); no Atari TOS
ROM in `shared/` or any `setup/`. So it has not been run without the fix on anything.

## First screens
1. `CAD project INFO` box: `OK` (307,335).
2. `ZEICHENFORMAT`: sheet `DIN A 0`..`A 5` (default A 4), `Hoch`/`Quer` (464,185 = Quer), unit `m m`/`M`/`Inch`, scale, `O.K.` (168,335).
3. The file manager opens by itself. Click drive `C` (185,113) to list. Then **click into the name field** `________.CAD` (415,320),
   type a name (8 characters), `ÖFFNEN:` (285,292), then `O.K. ENDE` (85,355). Without clicking there, typing goes into the path line.

## Where the icons are (centres)
- Top row, y=9, x = 8 31 57 78 100 123 145 167 189 211 233 255 277 299 321 342 364 386 408 430 452 474 496 518 540 562 584 606 628
- Bottom row, y=391, x = 11 33 55 77 98 120 143 166 188 210 232 254 276 298 321 342 364 386 408 431 453 475 497 519 541 563 585 607 629
- Left (x=11) and right (x=629) columns, y = 27 45 63 81 99 118 136 154 172 190 208 226 244 263 281 299 317 335 353 371
`explored.md` names each by edge and number (T0..T28, L0..L19, R0..R19, B0..B28). The same numbers name the files of `helpsweep.py`.

## Traps when driving
- `HELP` works about 29 times per run, then "Datei PROJECT.HLP nicht gefunden!" (`Abbruch`): the program leaves the help file open
  (hatari.log: "no free GEMDOS HD file handles for Fopen()"). Restart. The text is in `PROJECT.HLP` anyway.
- `tools/make.py` draws and saves the test files, `tools/check.py` (refuse, limit, open) is untested as a whole: its run left the
  refusals and limit half done, and `open` never got past the sheet dialog. Look at a screenshot between steps.
- One drawing takes about 25 s with make.py; a call over 180 s goes to the background.
- A help window for a late entry takes several seconds to fill (the file is read from the start); wait 6 s or more.
- Clicking drive `B` in the file manager with no disk left the dialog deaf to the mouse; restart (seen once).

## Added by the second explorer
- The machine is often slow: after a fresh start wait for each screen (start.sh, then 20 s, `OK`, 10 s, `Quer`, 5 s, `O.K.`, 14 s).
- Empty area 1 and get a new file: file manager, `ENTFERNEN:` (285,334), `löschen` (280,232), name field, Escape, name, `ÖFFNEN:`,
  Return, `O.K. ENDE`. Open an existing file the same way without the Return (about 30 s a file).
- A dialog-drawn object is selected with `ALLES SELEKTIEREN` (364,9); then click the attribute. In a window of choices one click applies.
- A screenshot with blank icon rows is normal after a dialog or an attribute click.

## Added by the finisher
- Helper functions in `$HOME/tmp/oc-learn-cad-professional-atari/fin/lib.sh` (work folder, not kept): boot, newfile, openfile, saveas,
  swap (empty area, open another file), text, contact sheets with `montage`.
- The INFO box does not close on a click from drive.py; send `k:Return`.
- The sheet window presets `Hoch`; one click on `Quer` often does not take: click twice (464,185 then 465,187) and look.
- A library window cannot be closed without ending the program; restart afterwards. Parts are placed by drag (m, down, m, up).
- Keep each script under 3 minutes (a reboot takes about 60 s).

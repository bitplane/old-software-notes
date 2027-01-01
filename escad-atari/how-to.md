# Running ESCAD A.63 (Atari ST)

Everything runs in the box. Display :133 (or set ESCAD_DISPLAY). Work folder: ~/work/escad-atari inside the box.

    tools/box bash programs/escad-atari/new/notes/tools/start.sh        # ESCAD; "desk" = GEM desktop, "dxf" = converter
    tools/box bash programs/escad-atari/new/notes/tools/d.sh home c:480,280 w:5 s:main   # click away "Alles klar"
    tools/box bash programs/escad-atari/new/notes/tools/stop.sh all

Positions are Atari screen pixels (640x400); shots go to run/shots. HATARI_OPTS='--trace gemdos' shows file access.

Helpers (need WORKSHOP=path of the workshop):
- e.sh SHEET CMD...  drive and tile the s: shots into run/shots/_SHEET.png
- mk.sh NAME...      F8, run batch ESCAD.BAT\NAME.BAT, save as NAME.MOD (F8 did not always clear: check the element count)
- fresh.sh NAME...   restart per drawing, run the batch, save (reliable; TXT=... for text asked by the batch)
- reopen.sh NAME...  restart and load each NAME.MOD, one picture each

## Driving it exactly
The key ; opens "Befehl eingeben": type any command there. Batch files (C:\ESCAD\ESCAD.BAT\X.BAT, run with \X) are
the way to draw exact figures:

    escad-batch
    SETA-STY-01
    SETA-LINECO-01
    _xy,0,0          (set a point; y grows downwards)
    _xy,40,0
    LINE
    ~

Wait about 11 s after a batch: the unregistered version shows "Nicht registrierte Version ! 5 Sekunden
Warteschleife." and drops keys meanwhile.

## Traps
- Load: LADEN hangs for ever on a drawing with no width or no height; open another first and use HINZULADEN
  (ESCAD menu 67,8 then 103,43). Type the name with .MOD; press Esc first, the selector keeps the last name.
  tools/reopen.sh NAME... (LADEN) and tools/reopen-add.sh NAME... (flat drawings) restart for each and take a picture.
- CHANGE menu title is at 267,8; ELEMENTE 213,8; SCR/TEXT 363,8. Typed commands are the easier way.
- If lines are invisible, the current style/colour is 0: run SETA-STY-01 and SETA-LINECO-01.

## On a busy machine (29 Dec, third pass)
- start.sh returns before ESCAD is ready: wait 22 s more before clicking "Alles klar" (c:480,280), then 15 s.
- The MOVE/ROTA/MIRR choice list: 1 PIC is at about 320,170; click it without moving the pointer elsewhere first.
- A menu stays dropped down until a click; keys are ignored meanwhile.
- Put a space, not a hyphen, before a number in typed commands (wink 90).

## The fine test set (testdata/fine, 31 Dec 2026 - 1 Jan 2027)
Scripts in tools/: mk.py SPEC NAME... (draw, save; s3.py is the spec, it loads s2.py and s1.py), reopen.py (frame drawing,
HINZULADEN, save back and compare), dxall.py (converter), esu.py and apt.py (exports), check.py (numbers). They expect
the work folder in ESCAD_WORK (mk.py at its top, drive.py and start/stop.sh in its tools/ folder) and ESCAD_DISPLAY.
- SADB answers "KEINE ELEMENTE !" when a delete has left one element. Mirror needs two picks. Names in capitals.
- Do not type ; commands while a dialog is open: the keys go astray. Wait for the start screen before clicking it.

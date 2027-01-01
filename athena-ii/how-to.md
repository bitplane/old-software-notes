# Athena II 1.80 (Atari ST): how to run and drive it

All through `tools/box` (from the workshop root). Work folder `~/work/athena-ii` inside the box.

```
tools/box bash programs/athena-ii/new/notes/tools/start.sh      # unpacks the zip once into .../c, hidden display :171 (ATHENA_DISPLAY)
tools/box python3 -I programs/athena-ii/new/notes/tools/drive.py k:Return w:5     # splash away, wait about 40 s after start
tools/box bash programs/athena-ii/new/notes/tools/stop.sh all
```
Hatari, mono ST, 4 MB, EmuTOS 1.4, `--cpuclock 32`, C: a host folder with GDOS in `AUTO`.

## The mouse: set it directly (needs the command fifo, which start.sh now passes)
- `drive.py` `g:X,Y` (put and click), `p:X,Y`, `l:`, `r:`; positions are pixels of the 640x400 screen. It writes X,Y into EmuTOS's
  mouse variable (address 0x21f0 in etos512us 1.4) through Hatari's `--cmd-fifo` debugger, nudges 1 px there and back, and reads the
  position back. Exact and fast, over any background. Keys and clicks also go through the fifo, so none are lost.
- After each click it waits until the picture stops changing (the program lags badly on a busy host).
- **Poke nothing else in memory**: writing to other places that held the same numbers crashed the program (`Panic: Illegal Instruction`).
- One picture per step, and a script of up to about 20 clicks fits in `tools/box timeout 175`; a click takes 3 to 10 s.
- First thing in a session (wait about a minute after start; the splash screen can stay, the icons work): GRID (608,225):
  SIZE (462,197) `0.5` Return `0.5` Return; SNAP ON (320,197); DISPLAY ON (181,197). INFO (608,125) > SET SCREEN DISPLAY (315,233) >
  ABSOLUTE CARTESIAN (315,210) for the X:/Y: readout.
- On a fresh start: **X = (px-318)/32, Y = (210-py)/28** inches (checked against saved coordinates). The first agent measured 36 and 30
  px per inch with origin at the same place, so check against the readout.
- Alerts: OK of the two-button alerts is at (279,247). File selector: keyboard (Esc clears the name, type name **with .AII**, Return).
  LOAD shows the alert after the selector. Erase all: erase icon 32,325, ALL 437,295, OK 279,247.

## Icons (left, top to bottom) and (right)
Left x=32: line 25, circle 80, point 130, dimension 180, fill 230, layer 275, erase 325, TEXT 375.
Right x=608: transformation 25, magnify 75, info 125, part 175, grid 225, B-spline 275, isometric 325, file 375.

## File selector: watch its folder (third agent)
The selector keeps the folder it was left in. The program starts in `C:\`; our held click (about 0.4 s) on LOAD at (320,178) fell
through into the list and opened the first folder, so later LOADs gave `ERROR: CAN'T OPEN FILE name.AII!`. LOAD at (372,178) did not
do that in 8 loads. Even so, some later saves landed in `C:\ARCHLIB.001\` (cause not found; SAVE was clicked at (175,178)): after
saving, check that the file is in `$W/c/`. To get back to C:\, click the list's close box (193,146) once per level, then Cancel (326,359).

Other habits: after clicking an icon wait 5 s or more before the panel button (an early click is lost); a right click with the
pointer over an open panel does nothing (`p:100,40 r:`); choosing a fill pattern starts digitizing at once; after `a` (area
selection) press `e` before the next command that picks single objects. A `TEXT:` prompt swallows clicks until Return.

## Fourth agent
On a busy host a click took up to 10 s: keep a script to about 10 clicks inside `timeout 175`, look after each tool choice, and
wait 4 s or more between points. Screen scale seen this time: X = (px-318)/36, Y = (210-py)/30; px below 70 is the icon column.
Pause with `kill -STOP -- -$(cat $W/run/hatari.pid)`, and `-CONT` before the next script.

## Data job (1 January 2027): driving through the film's rig
`film/tools/rig.py` (pointer set in memory, screen read from memory, Hatari `--fast-forward on`) draws and saves one drawing in
about 7 s. What it needs on top:
- Hold a click longer (12 ticks Alternate, 24 Insert) or GEM dialogs miss it. Check that the pointer arrived and retry.
- Start: about 20 s, then Return; the title screen goes.
- SAVE at (156,178) and LOAD at (372,178): left and right of the file list, or the held click opens a folder. PART menu buttons at x=370.
- In the selector move over OK (219,360) first, then Escape, type the name, click. Now and then it still saves under a name
  from the list (rename the newest file). Names are 8.3.
- LOAD only asks "erases the drawing?" when there is a drawing. Magnify > REPAINT gives the drawing without a panel.
- Fresh pixel scale: x = 318 + 32 X, y = 210 - 28 Y (magnification 0.9333).

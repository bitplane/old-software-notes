# Running 3D Home Architect 1.1 here

Windows 3.1 in DOSBox-X (800x600 SVGA), on a hidden display. Program in `C:\3DHOME`.
(`OC_WORKSHOP` = the workshop folder; only needed if the scripts are copied elsewhere.)
Readers: `tools/readplan.py FILE.PL1`. Files and exports: `format.md`, `../testdata/README.md`.

## Set up and start
    export OC_WORK=~/work/3d-home-architect-11   # default
    export OC_DISPLAY=2732                                  # default
    # first time only: OC_PROG=<.../programs/3d-home-architect-11> OC_WIN31=<C: of a clean Win 3.1> tools/setup.sh
    tools/x.sh            # Xvfb; pid in $OC_WORK/xvfb.pid
    tools/start.sh 20     # DOSBox-X; pid in $OC_WORK/dosbox.pid
    tools/g.py dclick 219 230 : sleep 8 : shot a1     # start the program from Program Manager
First install (once per disk): `alt+f r`, type `c:\inst\setup.exe`, Enter through, folder `C:\3DHOME`.
The first run asks "Please enter your Name:" (we gave `Test`).

## Drive
`tools/g.py cmd args : cmd args` in guest pixels: click, rclick, dclick, drag x1 y1 x2 y2, to/tc (move, move+click),
key, type, sleep, shot NAME (into $OC_WORK/shots). `tools/sheet.sh OUT a b c d` puts shots on one sheet.
Menu bar (plan maximised), y=31: File 42, Edit 83, Build 128, Options 186, 3D 236, Window 287, Help 344.
Toolbar, y=54: modes at x=16,40,64,88,112,136,160,184,208,232,256,280,304; the mode's own tools from x=480, step 24.

## Stop
Quit with Alt+F4 (program), then `tools/stop.sh`, then `kill $(cat $OC_WORK/xvfb.pid)`.

## Get files out
Guest C:\ is `$OC_WORK/hd/C/` on the host. DOSBox-X writes files through, so copy them while it runs or after.

## Read the program's own texts
`python3 -I tools/neres.py 3DHOME.EXE` (menus, dialogs, strings), `python3 -I tools/winhlp.py 3DHOME.HLP help.txt`
(398 help topics).

## Manual
No public scan of the 1993 printed manual was found (4 searches, 29 Dec 2026). archive.org item
`3dhomearchitect0000unse` (1993, 246 pages) looks like it, but is lending-only, so it was not used.
`new/downloads/` is empty.

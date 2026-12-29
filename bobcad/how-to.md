# Running the BobCAD-CAM V16.0 demo in the workshop

Windows 3.1 in DOSBox-X (800x600, 16 colours), in the box, display 180. Wine crashed in an earlier screening. Scripts in `tools/`.
Work folder `~/tmp/oldcad-box/oc-learn-bobcad` (inside the box `~/tmp/oc-learn-bobcad`; override with BOBCAD_WORK, BOBCAD_DISPLAY).

    B=~/oldcad-data/tools/box; S=~/oldcad-data/programs/bobcad/new/notes/tools
    $B timeout 200 bash $S/setup.sh          # once: copies a Windows 3.1 folder and the demo files (A:), starts Windows
    $B timeout 120 bash $S/drive.sh key alt+f key r type 'A:\SETUP.EXE' key Return sleep 10   # then Install, Continue, a neutral
                                             # name, OK, OK; wait about 3 minutes; OK the program group
    # copy a 16-bit CTL3D.DLL into c/WINDOWS/SYSTEM (we used the one another job had unpacked), then:
    $B timeout 90  bash $S/start.sh          # once installed this opens BobCAD directly
    $B timeout 200 bash $S/d.sh A key alt+o key r sleep 2 shot a1     # drive + screenshots joined into shots/A.png
    $B timeout 100 bash $S/o.sh 'c:\t\basic.dxf' 2                    # File > Open (0 CAD, 1 DGN, 2 DXF, 3 IGES), View All
    $B timeout 60  bash $S/stop.sh all

- CTL3D.DLL has since been moved from c/WINDOWS/SYSTEM to c/BOBCAD16 in the work copy; it works there.
- `drive.sh`: go/click/rclick/dbl/drag X Y, key, type, sleep, shot NAME; points are on the 800x600 screen (mouse moved relatively).
- Put values in a dialog field with `dbl X Y type 1.5`. Pause after each action; an Open of a big file takes 8 s or more.
- With the NC window open, dialogs appear higher up than without it: look before clicking.
- The files in `original/bobcad` whose names end in `_` are gzip streams (`gzip -dc` reads them); SETUP.EXE unpacks them itself.
- Help text: `python3 -I tools/hlp.py BOBCAD.HLP`; menus and dialogs: `python3 -I tools/neres.py BOBCAD.EXE`;
  test DXF files: `tools/mkdxf.py DIR`.

## Added by the second explore pass

- **Where CTL3D.DLL comes from.** The one used here: 16-bit, 14,416 bytes, version 1.10, "Ctl3D 3D Windows Controls", Microsoft
  1992-93, MD5 52af2c640942c0f5e14591cc851c0505. It is Microsoft's library that many Windows 3.1 programs installed. A byte-identical
  copy is on the Sierra LandDesigner disc another job here has unpacked (folder VIEWER\SYSTEM). The CAdvance install disks carry a
  compressed CTL3D.DL_ and the TurboCAD 4 disc a 26,000-byte CTL3D.DLL (versions not checked). No Windows update or Microsoft
  download that brings it was found (one web search). For a reader: install any Windows 3.x program that brings CTL3D.DLL, or
  copy that file into C:\WINDOWS\SYSTEM.
- `tools/keys.sh` (source it): `L x1 y1 x2 y2` and `C x y r [a0 a1]` give drive.sh arguments that draw a line or arc by typing.
  `tools/sheet.sh SHEET args` is like d.sh with smaller, labelled pictures.
- In dialogs use `key Tab ... key space` or a click: Enter only moves to the next field. **Never send Alt+F4**: if no dialog is
  open it closes BobCAD without asking; then `key Return` in Program Manager starts it again.
- Dialogs open near the pointer, so their position changes: look at a picture before clicking a button.
- Don't pass a value starting with `-` to `drive.sh type`.
- The work copy was last left in **mm** (File > Environment); set inch again if BOBCAD.INI has kept it.

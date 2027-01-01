# Running Stereo CAD-3D 2.02 (Cyber Studio, Atari ST) here

Everything runs in the box. Display :120, work folder `~/work/cyber-studio-atari` (inside: `~/work/...`).
Scripts are in `notes/tools/`.

    tools/box bash programs/cyber-studio-atari/new/notes/tools/start.sh      # [desk] boots the GEM desktop
    tools/box bash programs/cyber-studio-atari/new/notes/tools/d.sh home c:271,240 w:4 s:main   # Continue at the CyberMate warning
    tools/box bash programs/cyber-studio-atari/new/notes/tools/stop.sh all

- `start.sh` unpacks the original zip into `$CAD3D_WORK/c` (the ST's drive C:) on the first run. Hatari, mono ST, 4 MB, EmuTOS 1.4 US.
- `d.sh` (drive.py) takes `c:X,Y` click, `m:` move, `g:` drag, `k:` key, `t:` text, `w:` wait, `s:name` screenshot; positions are ST pixels
  (640 x 400). Shots go to `$CAD3D_WORK/run/shots`.
- Menus drop when the pointer is over the title: `m:87,9 w:1 c:...`; close one with `c:600,9`.
- Right button: `DISPLAY=:120 xdotool mousedown 3; sleep 0.8; xdotool mouseup 3` (short clicks are missed).
- Modifier keys with a drag: `xdotool keydown Control_L`, then `down`, `m:`, `up`.

Colour: `tools/box env CAD3D_MON=rgb CAD3D_RES=med bash .../start.sh` (added to start.sh). After a Super view the colour
screen draws garbled: restart. After a slow redraw or a dialog, send `home` again: the pointer drifts and clicks miss.
Drags need `down`, a wait, `m:`, a wait, `up` (`g:` is too quick).

## Panel positions (mono, ST pixels)

| x,y | Button |
|---|---|
| 42,33 / 42,57 | Z/P or SCALE mode; ROTATE mode |
| 28,125 | drag direction: free, horizontal, vertical |
| 78,125 | dotted/solid squares (drag one object or the group) |
| 128,125 | centre for turning and scaling |
| 168,112 to 168,188 | groups A B C D |
| 28,175 | move to the middle (Home) |
| 78,175 | Object Group Size |
| 128,175 | Object Group Rotation |
| 30,230 | ready-made solids |
| 85,230 | Spin |
| 137,230 | Extrude |
| 185,230 | object information (#) |
| 55,280 | SUPERVIEW |
| 133,280 | eye |
| 183,280 | box: edges only |
| 27,328 | lights |
| 74,328 | establish scale |
| 128,328 | object measurement |
| 180,328 | tape measure (right button ends it) |
| 33,373 | film (animation recording) |
| 92,373 | RECORD counter |
| 165,373 | join |
| 515,30 / 300,220 / 520,220 | make Top / Right / Front window active (Camera 300,30) |

`lib.sh` (source it in a step script): `new`, `prim X,Y SHADEROW_Y NAME` (ready-made solid; dialog places: Sphere 1 272,160,
Torus 368,160, Sphere 2 272,192, Cube 368,192, Sphere 3 272,224, Wedge 368,224), `save NAME`.
Load: File > Load (115,43). File > New warning: OK is at 355,247. Slow jobs (torus, join) need 10 to 40 s; clicks and keys
sent meanwhile are queued and do strange things.

For exact geometry in a script, don't click outline points: write a template (format.md), load it with File > Load Template
(84,9 then 100,27) and Do Extrude / Do spin. At `--cpuclock 32` redraws are quick enough to script. Wait until the screen
stops changing before a menu command, or the keys meant for the file box act as commands. The GEM selector takes 8.3 names
without `-`. Size and rotation sliders: arrows step 1, the bar beside the thumb steps 10; read the number, as the rotation
box keeps its last value. A drag needs the button held about 3 s (hand pointer) before moving.

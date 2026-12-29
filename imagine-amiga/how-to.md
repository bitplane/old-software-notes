# Running Imagine 4.0 (Amiga) in the box

FS-UAE: A1200, 68882, NTSC, 8 MiB fast, Kickstart 3.1, no Workbench. Scripts are in `tools/`. All from the workshop folder.

    J=$HOME/work/imagine-amiga
    tools/box timeout 200 bash programs/imagine-amiga/new/notes/tools/setup.sh $J     # once; builds $J/amiga
    tools/box timeout 60 bash $J/amiga/start.sh N --uae_fpu_model=68882 --ntsc_mode=1  # N = your display
    tools/box timeout 150 python3 $J/amiga/drive.py N sleep:8 500,300,1 sleep:6 amiga:2 sleep:8 shot:detail
    tools/box timeout 30 bash $J/amiga/stop.sh

Keep one drive.py call under about 150 s. `Results:` is `$J/amiga/results`; pictures go to `$J/amiga/shots` (1024x768, Amiga picture 960x720 at +32+24).

## Driving (screen coordinates to ASK for; the pointer lands about 4 px left of them)
- `amiga:s` = Right Amiga+S. `keydown:Shift_L ... keyup:Shift_L` holds Shift over clicks. amiga:n and amiga:m did not seem to work.
- Menu titles at y=103: Project 127, Display 214, Object 297, Mode 364, Functions 447, Pick/Select 567, States 675. Choose: `drag:3:297,104:320,222` (Object > Transformation).
  Object menu item y: Load 119, Save 129, Transformation 222, Load DXF 324, Save DXF 335.
- Look at a menu: `127,103 down:3 127,104 shot:m up:3`. Submenu: `297,103 down:3 310,209 460,209 shot:m up:3` (parent, then right). Releasing on an item runs it.
- Project menu of an editor (`drag:3:127,104:137,Y`): Project Editor 119, then every other editor in order 129, 140, 150, 161, 171. Project Editor's Editor menu is at 107,103; its Project menu at 162,104 (New: 177,120).
- File requester: Drawer `535,274,1 amiga:x @Results: Return`, File `500,385,1 amiga:x @name Return`, OK `367,406,1`.
  Save: `amiga:1 amiga:a amiga:s` then those. Load: `amiga:l`. Always set the Drawer after a restart.
- Axis of an object at the origin, TOP view: `305,218,1`. Transformation: Translate box `373,302,1`, X field `597,279,1 amiga:x @100 Return`, Perform `437,371,1`.
- Primitive: `297,103 down:3 310,209 460,209 460,241 up:3`, Tube `438,320,1`; Circle Sections `395,321,1 amiga:x @4 Return`, Stagger `369,356,1`, Close Bottom `369,370,1`, Top `547,370,1`, OK `437,386,1`.
- DXF Load Options: Ignore 2D `368,360,1`, OK `438,390,1`; the "rescaled/repositioned" note's OK `398,160,1`. DXF Save Options: 3D Face `383,380,1`, OK `437,403,1`.

## Added by the second explore agent
`tools/macros.sh`: `J=<work folder> N=<display>; . tools/macros.sh; d $(load box.iob) amiga:a $(save copy.iob)`. Set the variables
before sourcing; run from the workshop folder. A load-and-save round trip takes about a minute of drive time; give `drive.py`
`T=330` or more for long step lists and run it in the background (the shell tool moves commands to the background after 3 min).
All menu entries and requester positions are in `explored.md`, "For the writer".

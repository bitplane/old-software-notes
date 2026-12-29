# Easymodel 2.1: start, drive, stop

32-bit Windows program (Delphi), no installer. Runs in Wine 11 in the box. Work folder `~/work/easymodel`.

## Set up
`mkdir -p $W/{unpack/app,scripts}`; copy `original/easymodel/x/*` to `$W/unpack/app/`, and `new/notes/tools/*.sh` to `$W/scripts/`.

## Scripts (run each as `tools/box bash ~/work/easymodel/scripts/NAME.sh`)
- `boot.sh`: start (`start.sh`), click OK on About, move the toolbox to the right. All positions below assume this. SHOP, D (display, 118), W can be set.
- `x.sh 'click X Y [button]' 'dbl X Y' 'key alt+f' 'type text' 'move X Y' 'drag ...' 'sleep N' 'shot NAME' 'wins'`
- `save.sh NAME emd dxf wrl1 wrl2 3ds bmp jpg`: saves into C:\em (= `$W/wp/drive_c/em`). Use a name that is new: for an existing file an overwrite question takes the keys and nothing is saved.
- `load.sh FILE`: File > Load..., type taken from the extension.
- `kill.sh`: stops only our Wine by process id (for a stuck window; used once after the modeller would not close).
- Quit: `x.sh 'key alt+f' 'key Up' 'key Return'`; if "Scene is modified" asks "Do you want to save ?" send `key n`. Then `stop.sh`.

## Things that matter
- It runs as `wine explorer /desktop=em,1024x768`. In a plain X window, mouse clicks stopped working after the first file dialog.
- File > New: `key alt+f` `key n`. Don't send Escape just before it: twice New then did nothing and shapes piled up.
- Check saved files with `emd.py`: it shows the number of objects and faces.

## Screen positions (1024x768)
Front view x 0-494, y 39-384. Top view below it (y 401-747), Side view right of Top (x 511-1006). Survey view x 513-805, y 40-298.
Toolbox: Sphere 791,255. Array 820,255. Ring 791,282. Box 820,282. Cylinder ("Circle") 791,311. Multi-surface 820,311. Drag along 791,339. Multi-tube 820,339. Triangle 820,367. Polygon 850,327 (Open radio 884,323). Point (cone) 849,358. Tube 877,358. Punch 853,272. Select 942,464. Delete 971,464. Move 1002,474. Copy 942,491. Resize rectangle 971,491. Degree box 895,385 (to set: `click 895 385` `key End shift+Home` `type 45` `key Tab`). Array "lin" check 926,243. Colours: two rows at y 524 and 540, x 866 to 1006 step 20 (black 866,524; grey 866,540; blue 946,540).
Edit menu (after `key alt+e`), x 70: Undo 53, Select area 70, Select all 87, Delete 104, Turn 130, Smart turn 147, Collect 164, Mirror 181, Face smoothing 198 (submenu Smooth 366,194, Unsmooth 366,210), Copy around 224, Center 241, Drag along 258, Extend faces 275, Material 292 (Apply... 330,292), Modeling 318, Glue 335.
Material window: double-click folder `em` 44,70; wood16t[1].jpg 43,235; Flat 508,37; Wrap around 173,37; Cancel 594,37.

## Drawing (click, move, click; not a drag)
See `explored.md`, "Objects".

Menus by keyboard: `key alt+f`, then Down x3 Import emd, x4 Save selection as object, x5 Import object, x7 Print, Return.

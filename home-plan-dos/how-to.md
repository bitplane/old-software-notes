# Running HOME PLAN 3.1

Work folder `W` = ~/work/home-plan-dos, display 261. Unzip original/homep31.zip into W/unz, copy HOME31.EXE to W/hd/home31.
Scripts (notes/tools, copy to W/scr): `drv.sh ACTION...`, run with `tools/box timeout 90 bash W/scr/drv.sh ...`; it pauses DOSBox-X when it ends.
First time: `start:home31 s:1 t:home31 s:4 t:y s:6`. Then `t:homepln s:4 k:space s:1 k:Escape` = main menu.
New plan + save: see notes/tools/mk.sh (`new`, `save NAME`).
Traps:
- Number pad: send by keycode (drv.sh does): KP_6 = 85, KP_2 = 88, KP_4 = 83, KP_8 = 80, * = 63. F1 = 67, F5 = 71, F9 = 75.
- m:X,Y homes the pointer in small steps and doubles Y; menu clicks land about 38 px off the drawn position in Y (add 38).
- Ctrl+F10 is taken by DOSBox-X; use the on-screen Alter Plan Menu.
- Esc with nothing running asks to quit; then `a` leaves to DOS.
- The save box keeps the last name, cursor in front: 20 x Delete before typing (`del:x`).

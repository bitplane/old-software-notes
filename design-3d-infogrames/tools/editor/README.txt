Driving the Design 3D editor in the box (display 512). Copy these into ~/work/design-3d-infogrames/d18 with
sys/s/startup-sequence and C, Libs, Fonts as in ../../how-to.md, and the two part 18 disks unpacked to 3d/3D and tools/TOOLS.
start.sh is run from the workshop folder; drive.py is the small xdotool driver. d3d.py has the menus, file
requester, zoom, view and drawing steps; pass.py and pass2.py reopen files; ed.py, ed2.py and re2.py draw and reopen.
- The right-button menu opens only after the pointer moves along the title bar; if it does not, click DRS.
- A file field takes typing while the left button is held inside it. The text tool's field ends left of the file fields.
- Save or Load VSO first asks for DF0:; Cancel, then on "Can't find directory !" click OK and press Return in Drawer.
- The click that turns the fourth pane is sometimes missed: pass2.py checks the axis marker.

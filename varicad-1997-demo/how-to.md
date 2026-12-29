# VariCAD demo 5.1 (1997): running it here
Scripts in notes/tools (J=~/tmp/oc-learn-varicad-9798, display 220, V=97; wine prefix J/p97). Run one in the box with a timeout: `V=97 notes/tools/x start.sh` (x has the work folder's paths built in).
unzipall.py installer -> J/inst97; display.sh; setup.sh; raise.sh (dialogs hide behind the installer background); start.sh; stop.sh [all].
Do NOT resize the window (contents do not follow); start.sh only moves it. Quit with kon. xdotool key F4 arrived as Alt+F4.
Dialogs open centred on the mouse: move it to 450,350 first. Click helpers: lib.sh. Sheet-to-screen on A3 after zfo: 1998 x=2+2.033X, y=687-2.033Y; 1997 x=2+2.053X, y=671-2.053Y.
Xvfb needs `-extension MIT-SHM`: with it on, opening a menu killed the program (X BadValue). Dialogs: get their place with
`xdotool search --name TITLE` + getwindowgeometry (titles Soubory, Dialog, Menu, Ano-Ne) and click relative to it.

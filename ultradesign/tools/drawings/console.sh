# after start.sh draw: open the Dialog console on the Workbench screen and make it large
J=~/work/ultradesign; export DISPLAY=:479
python3 -B -I $J/amiga/drive.py 479 500,400 sleep:1 w sleep:3 930,51,1 sleep:2 drag:1:615,188:900,640 sleep:1 300,300,1 sleep:1 shot:con

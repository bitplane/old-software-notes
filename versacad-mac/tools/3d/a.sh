# a.sh SHOT ACTION...: resume emulator, act, shot, pause
source ~/work/versacad-mac-3d/scripts/lib.sh
emu_cont; bash scripts/act.sh "$@"; emu_stop

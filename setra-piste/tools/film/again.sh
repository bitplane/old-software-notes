#!/bin/bash
# again.sh FILES... : stop Piste, remove the named project files, start again
J=~/work/setra-piste; R=~/work/setra-piste/wine/drive_c/routes; B=~/oldcad-data/tools/box
timeout 60 $B bash $J/tools/stop.sh; for f in "$@"; do rm -f "$R/$f"; done; timeout 200 $B bash $J/tools/start.sh; ls $R

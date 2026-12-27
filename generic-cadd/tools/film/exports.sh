#!/bin/bash
# Run after reopening the filmed GCD in a fresh retail session; see README.md.
set -euo pipefail
if [[ $# -lt 2 || $# -gt 3 || ! $1 =~ ^[0-9]+$ || $1 -lt 2 ]]; then
    echo 'Usage: exports.sh HIDDEN_DISPLAY PRIVATE_GUEST [vectors|outputs]' >&2
    exit 2
fi
scripts=$(cd -- "$(dirname -- "$0")" && pwd)
guest=$(realpath -e -- "$2")
drive="$guest/c/WORK"
output="$guest/c/CADD6"
display="$1"
cd -- "$scripts"

press() {
    ./guest-input.sh "$display" "$@"
}

test -s "$drive/PULLJIG.GCD"
stage="${3:-all}"
case "$stage" in
    all|vectors|outputs) ;;
    *) exit 2 ;;
esac

if [[ $stage != outputs ]]; then
    printf '%s\n' 'Level 3 drawing, DXF, batch'
    press sal '+C:\WORK\PULLJIG' @2
    test -s "$drive/PULLJIG.DWG"
    press sax '+C:\WORK\PULLJIG' @5
    test -s "$drive/PULLJIG.DXF"
    press sb '+C:\WORK\PULLJIG' @1.5
    test -s "$drive/PULLJIG.MCR"
fi
if [[ $stage == vectors ]]; then
    exit 0
fi

# A fresh install starts at 16 colors for PCX, BMP and GEM IMG. The PCX
# setting carries forward. The other three formats always write one bit.
printf '%s\n' 'PCX, TIFF, BMP, GEM IMG and both Microsoft Paint variants'
press saip n :Return '+C:\WORK\PULLJIG' @8
test -s "$drive/PULLJIG.PCX"
press sait :Return '+C:\WORK\PULLJIG' @9
test -s "$drive/PULLJIG.TIF"
press saib :Return '+C:\WORK\PULLJIG' @9
test -s "$drive/PULLJIG.BMP"
press saii :Return '+C:\WORK\PULLJIG' @8
test -s "$drive/PULLJIG.IMG"
press saim :Return '+C:\WORK\JIGMSP2' @8
test -s "$drive/JIGMSP2.MSP"
press sai1 :Return '+C:\WORK\JIGMSP1' @9
test -s "$drive/JIGMSP1.MSP"

# Port selection asks for the filename. Output name stays bare in the
# PostScript title. Set Current view and accept Page Setup for each driver.
printf '%s\n' 'HP 7475A plot, Epson print, PostScript device file and EPS'
press dp @.6 1 1 2 6 +PULLJIG 5 1 :Return @.5 7 @2
test -s "$output/PULLJIG.DPF"
press 1 2 2 6 +PULLJIG 5 1 :Return @.5 7 @9
test -s "$output/PULLJIG.PRF"
press 1 3 @.65 2 6 :Return @.5 5 1 :Return @1 7 @3
test -s "$output/PULLJIG.DEV"
press 2 7 :Return @.5 5 1 :Return @1 7 @3
test -s "$output/PULLJIG.EPS"
press :Escape @.6

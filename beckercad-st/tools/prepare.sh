#!/usr/bin/env bash
set -euo pipefail

repo=$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)
work=${BECKERCAD_WORK:-$HOME/tmp/oc-try-beckercad-st}
original=$repo/programs/beckercad-st/original
hmsa=$repo/programs/cad-3d/setup/root/usr/bin/hmsa
mtools=$repo/shared/screening/cad-screen-3/root/usr/bin/mtools
mkdir -p "$work/disks"
cd "$work"
unzip -n "$original/beckercad_us_1_29_abacus_software.zip" -d disks
unzip -n "$original/beckercad_1_2_abacus_software.zip" -d disks
for letter in a b c; do
    image=disks/beckercad_1_2_abacus_software_$letter
    if [[ ! -f $image.st ]]; then "$hmsa" "$image.msa"; fi
done

extract() {
    local source=$1
    local extracted=extracted/$source
    if [[ ! -d $extracted ]]; then
        mkdir -p "$extracted"
        MTOOLS_SKIP_CHECK=1 "$mtools" -c mcopy -i "disks/$source.st" -s '::*' "$extracted/"
    fi
}

prepare_drive() {
    local run=$1
    shift
    for source in "$@"; do extract "$source"; done
    if [[ -f $run/c/BCAD.PRG ]]; then return; fi
    mkdir -p "$run/c"
    for source in "$@"; do cp -r "extracted/$source/." "$run/c/"; done
    mv "$run/c/AUTO" "$run/gdos-auto"
}

prepare_drive v129 beckercad_us_1_29_abacus_software_library_disk \
    beckercad_us_1_29_abacus_software_auxillary_disk beckercad_us_1_29_abacus_software_system_disk
prepare_drive v12 beckercad_1_2_abacus_software_b beckercad_1_2_abacus_software_c \
    beckercad_1_2_abacus_software_a

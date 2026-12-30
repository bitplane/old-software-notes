#!/usr/bin/env bash
# Extract the new measurement set and Windows PostScript jobs after guest shutdown.
set -euo pipefail
source_image=$(realpath -e -- "$1")/vm/film.raw
output=$2
mkdir -p "$output"
mcopy -i "$source_image@@32256" '::/WINDOWS/Desktop/MyMeasurements/Greenhouse Fit.mea' "$output/Greenhouse Fit.mea"
mcopy -i "$source_image@@32256" '::/OUT/FRONT.PS' "$output/FRONT.PS"
mcopy -i "$source_image@@32256" '::/OUT/BACK.PS' "$output/BACK.PS"

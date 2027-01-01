#!/bin/bash
# setup.sh : boot drive from the extracted disk, files unchanged; only our own s/startup-sequence
W=$(cd "$(dirname "$0")" && pwd)
D="$PWD/programs/x-cad-designer/original/x/X-CAD Designer v1.0 (1989)(Cadvision)-files"   # run from the workshop folder
mkdir -p "$W/sys"; cp -r "$D/." "$W/sys/"; chmod -R u+w "$W/sys"
S="$W/sys/s/startup-sequence"
# the disk's own startup-sequence (stack, assigns), then start the program as the MedRes icon does
tr -d '\r' <"$D/s/startup-sequence" | sed '/^;/d;/^LoadWb/Id;/^EndCli/Id' >"$S"
printf 'cd XCadDesigner:\nstack 10000\nXCadDesigner\n' >>"$S"

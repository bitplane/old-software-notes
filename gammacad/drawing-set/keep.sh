#!/bin/bash
# keep.sh - copy finished drawings to the workshop
S=~/work/gammacad/box/pfx/drive_c/work/d; F=${F:?set F to the testdata folder}
for f in "$S"/*; do b=$(basename "$f"); case ${b,,} in *.gc1|*.dxf|*.sym) cp "$f" "$F/${b,,}";; esac; done; ls $F | wc -l

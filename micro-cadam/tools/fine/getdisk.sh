#!/bin/bash
# getdisk.sh OUT: copy \MCADAM (from W/hd/c.qcow2, machine off) to OUT, only what is newer or named
export MTOOLS_SKIP_CHECK=1; mkdir -p $1; qemu-img convert -O raw $W/hd/c.qcow2 $W/c.raw; shift 0; O=$1; shift
for g in "$@"; do mkdir -p $O/$g; mcopy -s -n -m -i $W/c.raw@@32256 "::/MCADAM/$g/*" $O/$g/ ; done; rm $W/c.raw
